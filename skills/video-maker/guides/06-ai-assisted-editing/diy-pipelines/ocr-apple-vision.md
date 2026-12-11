# Apple Vision text recognition (VNRecognizeTextRequest / RecognizeTextRequest)

- **Author:** Apple
- **Sources:** https://developer.apple.com/documentation/vision/recognizing-text-in-images ; https://developer.apple.com/documentation/vision/vnrecognizetextrequest (content read via Apple's documentation JSON endpoint)
- **Type:** Official platform documentation
- **Why it is well regarded:** It is free, **on-device** (the docs stress that all processing happens on the user's device), fast on Apple Silicon, handles multiple languages, and is very good on scene text and phone footage. That makes it a strong private alternative to cloud OCR when your pipeline runs on a Mac.

## Key facts from the docs
- `VNRecognizeTextRequest` is available on iOS/iPadOS 13+, macOS 10.15+, Mac Catalyst 13.1+, tvOS 13+ and visionOS 1+.
- There are two paths: **accurate** (default) and **fast** (set `recognitionLevel = .fast`). An optional NLP **language-correction** phase reduces misreadings.
- Configuration: `minimumTextHeight`, `recognitionLevel`, `recognitionLanguages`, `automaticallyDetectsLanguage`, `usesLanguageCorrection`, `customWords`, `supportedRecognitionLanguages(for:revision:)`. Revisions 1-3 exist.
- Results are `VNRecognizedTextObservation`s. `topCandidates(1)` gives the string plus a confidence. Bounding boxes are **normalised**; convert them with `VNImageRectForNormalizedRect`. You can get per-substring boxes via `candidate.boundingBox(for: range)`.
- The fast path computes boxes per character. The accurate path tokenises on whitespace, so Chinese text yields line-level boxes.
- Without language settings, Vision biases toward English.

## Minimal Swift (pattern from the docs)
```swift
let request = VNRecognizeTextRequest { req, _ in
    let obs = req.results as? [VNRecognizedTextObservation] ?? []
    for o in obs { if let c = o.topCandidates(1).first { print(c.string, c.confidence, o.boundingBox) } }
}
request.recognitionLevel = .accurate
request.recognitionLanguages = ["en-US", "it-IT"]
request.usesLanguageCorrection = true        // set false for timestamps/codes
try VNImageRequestHandler(cgImage: cgImage).perform([request])
```

## Pipeline integration tips
- Wrap it in a tiny Swift CLI (frame path in, JSON lines out) and call it from Python. Or call Vision through PyObjC.
- Turn **off** language correction for date stamps, plate-like strings and codes. Turn it **on** for signs and menus.
- Set `minimumTextHeight` to skip tiny text. It speeds things up and reduces noise.
