---
name: japanese-vocab-accent-cards
description: "Use when making Japanese pitch cards."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [japanese, jlpt, vocabulary, pitch-accent, mazii, mojimori, notion]
---

# Japanese vocabulary accent cards

## When to Use

Use this skill when creating or updating a Japanese vocabulary card, Notion child page, or PNG card that must show reading, JLPT, and mora-aligned pitch annotation.

## Purpose

Create dark-mode Japanese vocabulary cards with the user's reference layout:

- dark background
- large blue headword
- gray reading
- red pitch contour aligned to mora boundaries
- gray romaji and Korean pronunciation from the Mazii reading
- a pronunciation source/link indicator from Mazii; do not copy Mazii audio files without permission
- JLPT badge
- gold reading with an inline marker such as `あ↘う` or `あ↗め`
- Korean meaning

Never copy Mazii screenshots, assets, or page design. Create the card independently and cite sources.

## Procedure

1. Search the existing Notion wordbook by both headword and reading; use the matching child page when it exists.
2. If the user requests only a count without naming words, follow the configured day/category rotation, choose unused words, and preserve any category split (for example, one い-adjective and one な-adjective when producing a small Tuesday sample).
3. Query Mazii for lexical facts and pronunciation/readings, then query MojiMori for the text pitch pattern. Save the per-word results before rendering.
4. Split the reading into morae, measure the centered glyph cells with the card font, and calculate every line boundary from those cells.
5. Render one preview and inspect the red contour, gold marker, small kana, long marks, and glyph overlap. Do this for five varied words before any bulk run.
6. Generate the PNG and, if requested, Japanese audio. Upload the replacement before deleting an older image block.
7. Append the image with `position: {"type": "start"}`, then read the child blocks back and verify the image is the first child.
8. Persist the processed ID after each page. On interruption, resume from the manifest; on repeated errors, stop, fix the worker, and resume rather than continuing a no-op loop.

## Sources

1. Use Mazii for headword, reading, alternate readings, JLPT, part of speech, meanings, and examples.
2. Use MojiMori for text-form Tokyo pitch data: `[0]` heiban, `[1]` atamadaka, `[N]` drop after mora N.
3. If MojiMori has no entry, do not invent pitch. Omit the red contour and inline arrow and show `고저 악센트 정보 없음`; do not bulk-apply a generic placeholder card while claiming the source-backed update is complete.
4. Do not use Wiktionary or OJAD unless the user explicitly requests them.
5. If sources disagree, preserve literal source values and show the discrepancy.

## Mora and contour rules

- Split readings into morae before positioning lines.
- Attach small `ゃゅょぁぃぅぇぉゎ`, katakana equivalents, `ッ`, and `ー` to the preceding mora.
- Preserve long mark `ー`, sokuon `ッ`, and small kana exactly; never shorten `コーヒー` to `コヒ`.
- Center the reading using the actual rendering font and calculate every mora boundary from measured cells. Never reuse fixed coordinates for all words.
- Keep lines outside glyph bounds: low horizontal segments below their mora, high horizontal segments above their mora, and vertical segments in the whitespace between morae.
- Use the source's mora-level H/L contour when it is shown; an accent number alone is not enough for mixed patterns. For example, an initial-low word may rise after mora 1 and drop again before the final mora.
- Accent 0 normally means first mora low and later morae high; gold notation uses a rise marker after the first mora, e.g. `あ↗め`.
- Accent N>0 normally marks the downstep after mora N; gold notation inserts `↘` at that boundary, e.g. `あ↘う` for accent 1. If a source screenshot shows a fuller contour, transcribe that contour rather than forcing this shorthand.
- Validate the vertical line against the intended mora boundary, not the visual center of the word. Render a preview and inspect the actual glyphs before attaching it.

## Reference layout and alignment

- Match the supplied reference card: headword in blue, reading in gray, red contour around the reading, gray pronunciation line, JLPT badge, gold annotated reading, pitch label, divider, and Korean meaning.
- Keep the red contour separate from glyphs: low horizontal strokes go below low-pitch morae, high strokes go above high-pitch morae, and each vertical stroke sits in the measured whitespace between adjacent morae.
- Center the reading first, then calculate every boundary from the rendered mora cells. Do not move a line by eye after the fact or reuse coordinates from another word; different mora counts and small kana change the boundary.
- Put the same pitch information in the gold line as an inline `↗`/`↘` marker; do not leave the gold line unannotated when a verified contour exists.

## Card order

1. headword
2. reading
3. red contour only when verified
4. romaji · Korean pronunciation
5. Mazii pronunciation source/link (and audio only when legally supplied by the user or generated independently)
6. `JLPT N#` or `JLPT 정보 없음`
7. gold reading with pitch marker, or plain gold reading if pitch is unavailable
8. Korean meaning

Show alternate readings as `다른 읽기: ...`. Keep homophones separate, such as `雨` and `飴`.

## Detailed page content

The PNG card is only the visual summary. Preserve or create the full child-page lesson after it:

- headword, reading, pronunciation, part of speech, and meanings
- requested conjugation and usage sections; render Japanese forms in red, and for verbs include the full requested set, including passive, causative, and causative-passive forms
- natural Japanese examples with furigana in a contrasting text color and Korean translations
- alternate readings and usage notes when supplied
- source links only (a separate 출처 section with no explanatory prose)

For adjectives include basic, connective/grammar, and example sections. For verbs include only the user's requested 17 conjugations, including 수동형·사역형·사역수동형. Never replace the detailed lesson with the card alone.

- Before creating a child page, search the Japanese wordbook by headword and reading; update an existing matching page instead of creating a duplicate.
- If no matching page exists, use the next global sequence number and preserve the title format `N. 품사: 표제어 (읽기 / 한국어 발음) - 뜻`.

- Attach a single Japanese pronunciation audio block immediately below the PNG card when audio is requested or available; pronounce the target word once.
- Insert the image at the beginning with the Notion append-children body `position: {"type": "start"}`; do not omit `position`, because the default appends at the end.
- Verify the audio block is directly after the image block and contains one pronunciation only.
- Add source links only in the page's final `출처` section; do not put source text or links on the PNG card or its caption.
- Read the page back and verify the image block is the first child of the intended page.
- For bulk work, first render and inspect a small batch of five varied words, then process the remainder only after verifying mora boundaries, gold markers, and non-overlap.
- Build a source manifest for every word before bulk rendering; record Mazii lexical fields and MojiMori pitch status per page. Treat `JLPT 정보 없음`, `고저 악센트 정보 없음`, or `verification pending` as a per-word result, not as a shortcut for skipped lookup, and report unresolved rows separately.
- Run a five-word dry run across different mora counts and kana types, verify the first-child placement and rendered geometry, then start bulk work only after the dry run passes.
- Keep a manifest of page IDs, processed IDs, errors, and rollback IDs and verify counts. Persist progress after every page so a timeout or interruption resumes safely.
- Stop the worker when the same runtime error repeats; fix the script and resume from the manifest, because an error loop can mark work as running while producing no valid cards.
- If the user cancels a bulk card update, stop generation immediately and delete only generated image blocks, preserving the original page body, title, examples, and order.
- Never mark a bulk update complete with a generic fallback card: every rendered card must use that word's headword, reading, meaning, source status, and verified pitch status; unresolved source fields must be visibly labeled per word.
- When replacing a sample image, upload the replacement and verify it before deleting the old image block; this prevents leaving a page without its card.

## Failure handling

- Missing Mazii result: ask for the intended headword/reading; do not guess.
- Missing pitch source: create the card without a red contour and label pitch unavailable.
- Ambiguous reading: preserve the user's literal input and ask whether they mean a known standard reading.
- Never claim a source supplied pitch data unless its text or a user-provided screenshot visibly contains it.
- Treat a user-provided source screenshot as authoritative for that card's visible annotation, but reproduce the layout and line geometry yourself rather than copying the source asset.

## Audio

- Prefer a Mazii pronunciation link or a user-supplied audio source; do not copy Mazii audio files without permission.
- If the user requests an attached pronunciation file and configured TTS fails, use an available local Japanese voice only after verifying it exists, for example macOS `say -v Kyoko`, then convert AIFF to M4A with `afconvert` and attach the resulting audio block after verifying the upload.
- Speak the target word exactly once per audio file; do not say the kanji form and the reading as two separate repetitions.

## Verification

Before reporting success, verify headword/reading, small kana and long marks, Mazii JLPT/meaning, MojiMori pitch, gold marker, non-overlapping mora boundaries, valid PNG output, and the Notion page/image block readback.
