#!/bin/bash
# From the HardBench root on Apple Silicon with Swift 6.2 or newer.
set -euo pipefail
root=$PWD
mkdir -p "$1"
out=$(cd "$1" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
[ "$(uname -m)" = arm64 ]
{ sw_vers; uname -m; sysctl -n machdep.cpu.brand_string; xcodebuild -version; swift --version; } | tee "$out/runtime.txt"
git init -q ime
git -C ime fetch -q --depth 1 https://github.com/subdiox/genmai-ime.git b39302c9770290839a3dcfc77bb3237f4f62e4fa
git -C ime checkout -q --detach FETCH_HEAD
cd ime
Tools/fetch_dictionary.sh
mkdir -p "$work/release"
base=https://huggingface.co/subdiox/genmai-90M/resolve/490d866334bea9422f6f7947910d74e80985cdae
zip=genmai-2.1.2-coreml-int8.zip
for name in config.json "$zip"; do
    curl -fsSL --retry 3 "$base/$name" -o "$work/release/$name"
done
echo "f711e676b139f39048f8138c38ff30eb808b70fff533cd447e924becc676ee55  $work/release/$zip" | shasum -a 256 -c -
swift build -c release --product genmai-coreml --disable-automatic-resolution
cp Package.resolved "$out/"
.build/release/genmai-coreml install "$work/release" "$work/model"
find "$work/model" -type f -exec stat -f '%z %N' {} + > "$out/installed.txt"
# The upstream progress counter requires an entry per question. Give it no answers.
python3 - "$root/data/questions.jsonl" "$work" <<'PY'
import json, pathlib, sys
rows = [json.loads(line) for line in pathlib.Path(sys.argv[1]).read_bytes().splitlines()]
assert len(rows) == len({r['id'] for r in rows}) == 400
for order in ['forward', 'reverse']:
    folder = pathlib.Path(sys.argv[2]) / order
    folder.mkdir()
    with (folder/'questions.jsonl').open('w') as questions, (folder/'answer_key.jsonl').open('w') as keys:
        for r in rows if order == 'forward' else reversed(rows):
            print(json.dumps({k:r[k] for k in ('id', 'input', 'context_text')}), file=questions)
            print(json.dumps(dict(id=r['id'], accepted_outputs=[])), file=keys)
PY
for order in forward reverse; do
    .build/release/genmai-coreml eval "$work/model" Data/genmai_optimized.data "$work/$order/questions.jsonl" "$out/$order.jsonl"
done
python3 - "$out" <<'PY'
import json, pathlib, sys
folder = pathlib.Path(sys.argv[1])
def read(name):
    return [(r['id'],r['prediction']) for r in map(json.loads, (folder/name).read_bytes().splitlines())]
a, b = read('forward.jsonl'), read('reverse.jsonl')[::-1]
assert len(a) == len(b) == 400
print('Identical on reverse replay:',sum(x == y for x,y in zip(a,b)))
with (folder/'predictions.jsonl').open('w',encoding='utf-8') as f:
    for key, text in a:
        print(json.dumps(dict(id=key, prediction=text),ensure_ascii=False,separators=(',',':')),file=f)
PY
python3 "$root/tools/evaluate.py" "$out/predictions.jsonl" --result "$out/score.json"
