#!/bin/bash
# From the benchmark root on Apple Silicon: bash tools/run_nagamochi_azkkc.sh OUTPUT_DIR
set -euo pipefail
mkdir -p "$1"
out=$(cd "$1" && pwd)
root=$(pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
git init -q converter
cd converter
git remote add origin https://github.com/azooKey/AzooKeyKanaKanjiConverter.git
git fetch --depth=1 origin 313ddcd6f820f0fb910f771d6d9b204325350a1a
git checkout --detach FETCH_HEAD
git submodule update --init --depth 1
git submodule status
dict=Sources/KanaKanjiConverterModuleWithDefaultDictionary/azooKey_dictionary_storage/Dictionary
find "$dict" -type f -exec stat -f %z {} + | awk '{s+=$1} END {print "Dictionary bytes:",s}'
mv Sources/CliTool "$work/original-cli"
mkdir Sources/CliTool
cp "$root/tools/run_nagamochi_azkkc.swift" Sources/CliTool/main.swift
swift build -c release --traits ZenzaiCPU --product CliTool
cp Package.resolved "$out/"
bash Native/NagamochiBackend/build.sh "$work/backend"
cli=.build/release/CliTool
questions="$root/data/questions.jsonl"
"$cli" "$questions" "$out/dictionary.jsonl"

run_stage() {
    local stage=$1 revision=$2 digest=$3
    local model="$work/stage$stage.gguf"
    curl -fsSL --retry 4 "https://huggingface.co/Miwa-Keita/nagamochi-v1-stage$stage-gguf/resolve/$revision/model-Q5_K_M.gguf" -o "$model"
    echo "$digest  $model" | shasum -a 256 -c -
    "$cli" "$questions" "$out/stage$stage.jsonl" "$model" "$work/backend/libazk-nagamochi.dylib"
}
run_stage 2 f8c94fb3efe4915b21dddf8bdeafd3a27682d8d4 bac5d6a0e9dd3a110c51b242eb9239f278e1bf8a5747a8611de8b0af9743c05c
run_stage 1 22c428a19cd1b8f7380a4ea7f7b876ae1c263047 e0fe34a7d8d3c3411d81834436d26745b4c61cbafab541bda9a8cc5728f0f952
