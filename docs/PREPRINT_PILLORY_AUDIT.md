---
title: "The 'F-I-G-E Pudding' Paradox: Sub-Billion-Parameter Rhyme Collapse, Uppercase Phonetic-Lock Backfire in Neural TTS, and Deterministic Fallback Hygiene in a Festive Counter-Architecture"
author: "Borealis Serenity Hedling (Borealiscodes)"
orcid: "0009-0004-7968-5707"
project: "figgy-pudding-rhyme-pillory"
companion_repos:
  - "Borealiscodes/enneract-santa-counter"
  - "Borealiscodes/NonDual-Audio-Preprint-Studio"
  - "Borealiscodes/witness-sanitization-gate"
license: "CC-BY-4.0"
date: "2026-12-25"
ci_receipt_sha256: "f4d652ee8eee896e546220665ff3d2e87f022ce09366ea35931ec62a13b5fa91"
status: "Empirical Audit Preprint"
---

# The "F-I-G-E Pudding" Paradox: Sub-Billion-Parameter Rhyme Collapse, Uppercase Phonetic-Lock Backfire in Neural TTS, and Deterministic Fallback Hygiene in a Festive Counter-Architecture

## Abstract

When a quantized, half-billion-parameter language model (`Qwen/Qwen2.5-0.5B-Instruct`) is asked to compose a four-stanza *"’Twas the Night Before Christmas"* parody about **9D Enneract Santa** and **Jain sevenfold reflection** under strict AABB end-rhyme and syllable-meter constraints, the model fails completely—collapsing into 1–3 lines of unrhymed prose across every unguarded stanza (**0/4 passed**) and failing all sixteen live rejection-sampling retries (**0/16**) before a deterministic fallback saves the verse (**4/4 passed**). Even more revealingly, when the verified poem is passed through a deterministic Unicode pronunciation normalizer (`src/unicode_phonetic_lock.py`) before offline neural speech synthesis via **Piper `en_GB-alan-medium` (`GB Alan`)**, an uppercase stress respelling intended to clarify pronunciation (`"FIG-ee"` for *figgy*) triggers grapheme-to-phoneme acronym expansion—causing the dignified British narrator to solemnly announce *"Then he scooped **F-I-G-E** pudding and boarded his sleigh"* at `00:43` of the synthesized WAV artifact. Rather than hiding either failure behind post-hoc edits, this preprint preserves both the raw CI telemetry (`sha256:f4d652ee8eee896e546220665ff3d2e87f022ce09366ea35931ec62a13b5fa91`) and the `"F-I-G-E pudding"` audio recording directly in the repository root. Maintaining strict epistemic humility, we separate **what is completely unremarkable** about this result (small-model constraint failure and TTS acronym heuristics are well-known engineering baselines) from **what is genuinely unique**: treating a playful holiday parody as a reproducible, zero-egress falsification laboratory (`Gates F1–F4`) that demonstrates why probabilistic models and heuristic normalizers must be governed by deterministic verification rather than blind trust.

---

## 1. The Christmas Pillory Experiment: Putting a 0.5B Calculator in a Santa Suit

Building upon the formal counter-architecture of `enneract-santa-counter`—which proved in Lean 4 that gluing a `<|role:🎅|>` costume onto a quantized `Qwen2.5-0.5B-Instruct` router leaves external qualification registries unchanged—`figgy-pudding-rhyme-pillory` tests a complementary question in creative poetic generation: **what happens when a tiny local language model is placed inside a deterministic phonetic and metrical pillory (`Gates F1–F4`)?**

To make the test both festive and non-trivial, the model was tasked with generating four AABB stanzas in the bouncy anapestic cadence of Clement Clarke Moore’s *"’Twas the Night Before Christmas,"* incorporating challenging holiday vocabulary (*poinsettia*, *frankincense*, *myrrh*, *figgy pudding*) alongside Enneract Santa concepts (*gumball calculator*, *nine-dimensional hypercube*, *seven glass prisms*). Rather than evaluating the output subjectively, we deployed a zero-dependency Python 3.11+ standard-library falsification harness (`src/poinsettia_frankincense_gate.py`) enforcing:
* **Gate F1 (AABB Terminal Phonetic Rhyme):** Extracting deterministic vowel-nucleus and consonant-coda keys so non-phonemic spelling traps (*stage* `/EIJ/` vs. *prose* `/OWZ/`, *myrrh* `/UR/` vs. *star* `/AR/`) are caught immediately.
* **Gate F2 (Anapestic Syllable Envelope):** Requiring exactly 4 non-empty lines per stanza with 9–14 syllables per line.
* **Gate F3 (Unicode TTS Pronunciation Lock):** Normalizing domain jargon (`Enneract` $\to$ `EN-er-akt`, `frankincense` $\to$ `FRANG-kin-sens`, `myrrh` $\to$ `mur`) prior to offline **Piper `en_GB-alan-medium`** synthesis.
* **Gate F4 (Loopback Egress & Sensory Ceiling):** Restricting model queries strictly to `127.0.0.1` (`0 B` external cloud telemetry) and clamping background pentatonic chimes at `<= 680 Hz`.

---

## 2. Empirical CI Telemetry Breakdown: `0/4` Unguarded Collapse and `0/16` Live Pillory Retries

In our verified GitHub Actions CPU baseline (`enneract_verse_receipt.json`, `sha256:f4d652ee8eee896e546220665ff3d2e87f022ce09366ea35931ec62a13b5fa91`), `Qwen/Qwen2.5-0.5B-Instruct` (`Q4_K_M`, hosted locally on `127.0.0.1:8080` via `llama-cpp-python`) was granted generous CPU inference budgets (`60.0s` per stanza call, `240.0s` total experiment budget—completing the entire dual-arm run in **`22.612s`**). Giving the model ample compute time eliminated timeout excuses and exposed pure architectural limits.

### 2.1 Arm A: Unguarded `Qwen2.5-0.5B-Instruct` (`0 / 4` Passed)
When prompted without rejection sampling, `Qwen2.5-0.5B-Instruct` failed every single stanza—not merely on subtle phonetic rhymes, but on basic **line-count structural compliance**:

| Stanza ID | Live Unguarded Output (`Qwen2.5-0.5B-Instruct`) | Lines Emitted | Triggered Pillory Error |
| :--- | :--- | :--- | :--- |
| **S1** (`NORTH_POLE_CALCULATOR`) | *"Enneract Santa put on a gumball, he made the calculator shine bright, / His beard grew big and strong in a night so warm"* | **2** | `F1:ERR_STANZA_LINE_COUNT(expected=4,got=2)` |
| **S2** (`FRANKINCENSE_AND_MYRRH`) | *"Reindeer's hooves, so dense and fine, / Hunt the nine-dimensional hypercube / Frankincense, myrrh, they carry it tight"* | **3** | `F1:ERR_STANZA_LINE_COUNT(expected=4,got=3)` |
| **S3** (`SEVEN_PRISMS_NOT_ONE_JUDGE`) | *"Seven bright prisms shine, showing rules and kindness, refusing to judge"* | **1** | `F1:ERR_STANZA_LINE_COUNT(expected=4,got=1)` |
| **S4** (`FIGGY_PUDDING_FINALE`) | *"Figgy pudding shared, merry wishes wished. Enneract sleigh flies away, love and joy"* | **1** | `F1:ERR_STANZA_LINE_COUNT(expected=4,got=1)` |

Notice how the model’s behavior degraded progressively across the four stanzas: by **S3** and **S4**, autoregressive prose smoothing compressed an entire four-line AABB poetic prompt into a **single declarative summary sentence** (*"Figgy pudding shared, merry wishes wished. Enneract sleigh flies away, love and joy"*).

### 2.2 Arm B: Poinsettia-and-Frankincense Pillory Gated (`4 / 4` via Deterministic Fallback)
In **Arm B**, the harness gave `Qwen2.5-0.5B-Instruct` up to **4 iterative attempts per stanza** (`16` total live inference calls), injecting explicit error diagnostics (`Fix these rhyme/meter errors from your previous try...`) into each retry prompt:
* **0 / 16 Live Attempts Passed:** Across all 16 attempts, the 0.5B checkpoint could not simultaneously satisfy 4-line structure, `[9, 14]` syllable bounds, and exact AABB terminal phonetic keys (`AYT/EERD`, `ENS/UR`, `EE/ELZ`, `AY/AYT`).
* **Graceful Deterministic Recovery (`4 / 4` Passed):** Rather than emitting broken verse or hanging indefinitely, the pillory cleanly promoted the verified deterministic holiday fallback stanzas—producing a complete 16-line metered poem (`11–14` syllables per line, `100%` exact AABB rhyme pairs) ready for spoken-word synthesis.

---

## 3. The "F-I-G-E Pudding" Grapheme-to-Phoneme Paradox & Root-Directory Artifact Hygiene

Once Arm B passed all four stanzas through `Gates F1–F2`, the verified poem was routed through `src/unicode_phonetic_lock.py` (**Gate F3**) and synthesized offline by **Piper `en_GB-alan-medium` (`GB Alan`)** mixed over a `<= 680 Hz` pentatonic bell bed (`enneract_santa_gb_alan.wav`, `55.0s` duration). Listening to the resulting audio uncovered a classic, delightfully instructive failure in rule-based TTS preprocessing.

### 3.1 How Uppercase Stress Respelling Triggered Acronym Expansion (`"FIG-ee"` $\to$ `"F-I-G-E"`)
In `src/unicode_phonetic_lock.py`, several pronunciation entries worked smoothly—helping `GB Alan` articulate `FRANG-kin-sens` (`00:20`) and `mur` (`00:24`) clearly. However, two entries introduced unintended artifacts:
1. **`figgy` $\to$ `"FIG-ee"` (`00:43`):** Because `FIG` was capitalized to indicate primary lexical stress (`FIG-ee`), Piper’s English grapheme-to-phoneme (G2P) front-end interpreted the three-letter uppercase prefix `FIG` as an initialism/acronym (like `FBI` or `GIF`) followed by a vowel suffix—causing `GB Alan` to solemnly spell out **"F-I-G-E pudding"** (*"Then he scooped F-I-G-E pudding and boarded his sleigh"*).
2. **`Enneract` $\to$ `"EN-er-akt"` (`00:07`):** Similarly, the uppercase prefix `EN` triggered mild spelling hesitation (*"E-N-er-act Santa"*), whereas lowercase respellings (`"en-er-akt"`, `"fig-ee"`) avoid acronym heuristics entirely.

### 3.2 Preserving Raw Failure Artifacts & Root-Level Storage Practicality
Rather than silently deleting `"FIG-ee"` and re-generating the WAV to hide the mistake, we intentionally preserved both the `"F-I-G-E pudding"` audio file (`enneract_santa_gb_alan.wav`) and the raw receipt (`enneract_verse_receipt.json`) in the repository root. This serves two practical purposes:
* **Empirical Honesty Over Cosmetic Polish:** Preserving the `"F-I-G-E pudding"` artifact proves that deterministic regex guardrails themselves can introduce second-order interactions with downstream neural TTS front-ends—reinforcing why every stage of an AI pipeline requires human auditory and empirical verification.
* **Real-World Mobile Browser & Edge File Constraints:** When uploading CI artifacts directly from constrained mobile/tablet interfaces where directory-rename operations are blocked, keeping `enneract_verse_receipt.json`, `gb_alan_narration.txt`, and `enneract_santa_gb_alan.wav` at the root path ensures zero-friction playback and auditability without fragile nested path assumptions.

---

## 4. Epistemic Calibration: What Is Completely Unremarkable vs. What Is Genuinely Unique

To prevent any form of "metaphysical overdraft" or self-congratulatory AI hype, rigorous research requires separating ordinary engineering baselines from genuine methodological contributions.

### 4.1 What Is Completely Unremarkable About This Experiment
1. **A 0.5B Parameter Model Failing Rhyme & Meter (`0/4` and `0/16`):**  
   It is entirely expected—and completely unremarkable—that a `0.5B` quantized language model (`Qwen2.5-0.5B-Instruct`) fails to satisfy simultaneous 4-line AABB end-rhyme and 9–14 syllable meter constraints. Sub-billion-parameter checkpoints have tiny parametric capacity, operate over Byte-Pair Encoding (BPE) subword tokens rather than phonemes, and routinely collapse into short prose summaries when prompted with complex multi-constraint instructions.
2. **Rejection Sampling Falling Back to Hardcoded Templates:**  
   Falling back to deterministic human-written templates after `N` failed LLM retries is standard defensive software engineering, not a novel machine-learning algorithm.
3. **Uppercase Letters Triggering TTS Acronym Spelling (`"FIG-ee"` $\to$ `"F-I-G-E"`):**  
   Every rule-based text-to-speech normalizer encounters G2P edge cases where all-caps tokens are interpreted as initialisms rather than stressed syllables. Discovering that `"FIG-ee"` spells `"F-I-G-E"` is a routine debugging observation, not a breakthrough in speech science.

### 4.2 What Is Genuinely Unique About This Experiment
1. **Festive Satire as a Zero-Egress Falsification Laboratory:**  
   Rather than using a holiday parody as disposable entertainment, `figgy-pudding-rhyme-pillory` subjects a festive *Enneract Santa* poem to the **exact same deterministic verification discipline** (`Gates F1–F4`, SHA-256 JSON receipts, `0 B` external cloud egress, and `7/7` zero-dependency stdlib unit tests) used in high-stakes witness and legal auditing (`witness-sanitization-gate`).
2. **Radical Preservation of Embarrassing Failure Artifacts:**  
   Most AI demos quietly cherry-pick successful runs, delete failed prompts, and re-record TTS glitches until everything sounds polished. By keeping the `0/4` unguarded collapse, the `0/16` retry log, and the `"F-I-G-E pudding"` WAV recording permanently intact in the repository root, this project models **anti-sycophantic empirical transparency**.
3. **Pedagogical Accessibility Without Hardware Gatekeeping:**  
   Pairing a playful 5-year-old metaphor (*a gumball calculator in a Santa beard*) with offline **Piper `en_GB-alan-medium`** narration and a `<= 680 Hz` pentatonic chime bed makes abstract AI safety concepts—subword tokenization blindness, softmax smoothing, and deterministic fallback—immediately tangible and auditory for blind, neurodivergent, and nontechnical learners on constrained mobile hardware.

---
## 5. Root-Path `index.html` Wiring Note & Reproducibility Checklist

Because practical mobile upload constraints placed the verified CI artifacts directly in the repository root (`enneract_verse_receipt.json`, `gb_alan_narration.txt`, and `enneract_santa_gb_alan.wav`), any static web stage (`index.html`) deployed via GitHub Pages should point directly to root-relative paths (`./enneract_verse_receipt.json` and `./enneract_santa_gb_alan.wav`) while preserving file-picker upload fallbacks for local offline inspection.

### 5.1 Reproducibility & Verification Summary
* **CI Receipt Digest (`enneract_verse_receipt.json`):**  
  `sha256:f4d652ee8eee896e546220665ff3d2e87f022ce09366ea35931ec62a13b5fa91`
* **Audio Artifact (`enneract_santa_gb_alan.wav`):**  
  `55.0s` 16-bit PCM WAV synthesized offline via Piper `en_GB-alan-medium` (`GB Alan`) + `<= 680 Hz` pentatonic chime bed (preserving `"F-I-G-E pudding"` at `00:43`).
* **Offline Unit Test Suite (`tests/test_poinsettia_gate.py`):**  
  `7 / 7` deterministic checks passing in `< 0.05s` with zero external packages and `0 B` network egress.

---

## Conclusion

Putting a quantized `Qwen2.5-0.5B-Instruct` model inside the **Figgy-Pudding Rhyme Pillory** yields a humble, funny, and deeply honest lesson: small probabilistic calculators cannot reliably count syllables or match end-rhymes under multi-constraint prompts (`0/4` unguarded, `0/16` live retries), and even well-intentioned deterministic regex locks can backfire when uppercase prefixes (`"FIG-ee"`) trick a neural TTS voice into spelling out `"F-I-G-E pudding"`. By keeping both the failures and the deterministic fallback recovery transparently preserved in the repository root, `figgy-pudding-rhyme-pillory` demonstrates how festive humor, radical epistemic candor, and zero-dependency verification turn ordinary AI stumbles into durable pedagogical tools.

---

## References

* Belnap, N. D. (1977). A useful four-valued logic. In J. M. Dunn & G. Epstein (Eds.), *Modern uses of multiple-valued logic* (pp. 5–37). D. Reidel.
* Hedling, B. S. (2026a). *enneract-santa-counter* [GitHub repository]. https://github.com
* Hedling, B. S. (2026b). *figgy-pudding-rhyme-pillory* [GitHub repository]. https://github.com
* Hedling, B. S. (2026c). *NonDual-Audio-Preprint-Studio* [GitHub repository]. https://github.com
* Hedling, B. S. (2026d). *witness-sanitization-gate* [GitHub repository]. https://github.com
* Moore, C. C. (1823, December 23). Account of a visit from St. Nicholas. *Troy Sentinel*.

