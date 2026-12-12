//! Build as a binary in the upstream mitsume-ggml crate. See METHODOLOGY.md.
use mitsume_ggml::{DeviceMode, GgmlRuntime, QuantMode, RuntimeOptions};
use serde::{Deserialize, Serialize};
use std::{env, error::Error, fs, path::Path};

#[derive(Deserialize)]
struct Question {
    id: String,
    context_text: String,
    input: String,
    suffix_text: String,
}

#[derive(Serialize)]
struct Answer<'a> {
    id: &'a str,
    prediction: &'a str,
}

fn main() -> Result<(), Box<dyn Error>> {
    let args: Vec<_> = env::args_os().collect();
    if args.len() != 4 {
        return Err("usage: run_mitsume MODEL_DIR questions.jsonl predictions.jsonl".into());
    }
    let options = RuntimeOptions {
        device: DeviceMode::Cpu,
        lm_quant: QuantMode::Q8_0,
        n_threads: 4,
        ..Default::default()
    };
    let mut runtime = GgmlRuntime::open(Path::new(&args[1]), options)?;
    eprintln!("{}", runtime.backend_summary());
    let mut output = Vec::new();
    for line in fs::read_to_string(&args[2])?.lines() {
        let question: Question = serde_json::from_str(line)?;
        if !question.suffix_text.is_empty() {
            return Err(format!("{}: unsupported right context", question.id).into());
        }
        // The upstream API takes a hiragana reading. Preserve the long vowel mark.
        let reading: String = question
            .input
            .chars()
            .map(|c| match c {
                'ァ'..='ヶ' => char::from_u32(c as u32 - 0x60).unwrap(),
                _ => c,
            })
            .collect();
        runtime.clear_cache();
        let (candidates, _) = runtime.convert(&question.context_text, &reading, 5)?;
        let answer = Answer {
            id: &question.id,
            prediction: candidates.first().map_or("", |candidate| &candidate.text),
        };
        serde_json::to_writer(&mut output, &answer)?;
        output.push(b'\n');
    }
    fs::write(&args[3], output)?;
    Ok(())
}
