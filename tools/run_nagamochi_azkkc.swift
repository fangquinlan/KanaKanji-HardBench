import Foundation
import KanaKanjiConverterModuleWithDefaultDictionary
import SwiftUtils

struct Question: Decodable {
    let id, context_text, input, suffix_text: String
}

struct Prediction: Encodable {
    let id, prediction: String
}

// Run as the pinned converter package's CliTool, with its default dictionaries.
let args = CommandLine.arguments
precondition(args.count == 3 || args.count == 5, "questions output [gguf dylib]")
let model = args.count == 5 ? URL(fileURLWithPath: args[3]) : nil
let directory = FileManager.default.temporaryDirectory.appendingPathComponent(UUID().uuidString)
try FileManager.default.createDirectory(at: directory, withIntermediateDirectories: false)
let converter = KanaKanjiConverter.withDefaultDictionary()
defer {
    converter.releaseZenzaiResources()
    try? FileManager.default.removeItem(at: directory)
}
let questions = try String(contentsOfFile: args[1], encoding: .utf8).split(whereSeparator: \.isNewline)
let encoder = JSONEncoder()
encoder.outputFormatting = [.sortedKeys, .withoutEscapingSlashes]
var output = Data()
for line in questions {
    let item = try JSONDecoder().decode(Question.self, from: Data(line.utf8))
    precondition(item.suffix_text.isEmpty)
    converter.stopComposition()
    converter.purgeZenzaiMemoizationCache()
    var composing = ComposingText()
    composing.insertAtCursorPosition(item.input.toHiragana(), inputStyle: .direct)
    let mode: ConvertRequestOptions.ZenzaiMode = model.map {
        .nagamochi(weight: $0, backendLibrary: URL(fileURLWithPath: args[4]),
                   context: .init(leftSideContext: String(item.context_text.suffix(40))))
    } ?? .off
    let options = ConvertRequestOptions(
        requireJapanesePrediction: .disabled, requireEnglishPrediction: .disabled,
        keyboardLanguage: .ja_JP, learningType: .nothing, memoryDirectoryURL: directory,
        sharedContainerURL: directory, textReplacer: .empty, specialCandidateProviders: [],
        zenzaiMode: mode, metadata: nil
    )
    let result = converter.requestCandidates(composing, options: options)
    if let model {
        precondition(converter.zenzStatus == "load \(model.absoluteString)",
                     "\(item.id): Nagamochi unavailable: \(converter.zenzStatus)")
    }
    // Match upstream EvaluateCommand's full-reading filter before taking Top-1.
    let first = result.mainResults.first { $0.data.map(\.ruby).joined() == item.input }
    output.append(try encoder.encode(Prediction(id: item.id, prediction: first?.text ?? "")))
    output.append(0x0a)
}
try output.write(to: URL(fileURLWithPath: args[2]), options: .atomic)
print("Scored input rows: \(questions.count); model: \(model?.lastPathComponent ?? "dictionary only")")
