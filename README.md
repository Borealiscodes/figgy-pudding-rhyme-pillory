# 🎅🍮 figgy-pudding-rhyme-pillory

> **⚠ UI / Visualizer Notice:** The HTML canvas animation in `index.html` is currently broken 💔, **but the audio player works ▶️**—you can still hit play in the browser (or open `./enneract_santa_gb_alan.wav` directly) to hear GB Alan solemnly narrate the *"F-I-G-E pudding"* artifact in full.

### 🔗 Why Chaining Everything in One CI Run Matters Beyond Holiday Parodies

Running the LLM, deterministic gates, and neural TTS in a single unedited CI job (`pillory_ci.yml`) exposed a classic **"hand-off bug"**: our own uppercase stress rule (`"FIG-ee"`) tricked the downstream British voice into spelling out **"F-I-G-E pudding."** In high-stakes pipelines, that exact same pattern causes real harm:

* **Healthcare & Screen Readers:** Capitalizing medical terms or dosages for visual clarity can trick downstream text-to-speech engines into spelling out acronyms or misreading critical instructions aloud to blind patients and clinicians.
* **Legal & Witness Records:** Passing LLM summaries through rule-based redaction or formatting scripts can silently corrupt dates, citations, or actor attribution without throwing a code error.
* **Multi-Stage AI Agents:** Testing an LLM and its safety filters separately hides what happens when one layer's "fixed" output breaks the hidden assumptions of the next tool in the chain.
* **Air-Gapped Accountability:** Capturing the full chain—from raw model collapse to deterministic fallback to final audio—under one offline SHA-256 receipt proves the system fails safely with zero cloud leaks.


**Can a tiny 0.5B language model survive the *Poinsettia-and-Frankincense Phonetic Gate* to write an *Enneract Santa* Christmas parody—and let GB Alan narrate it without tripping over jargon?**

**⚠ Status:** Under Construction — Exploratory Pedagogical & Falsification Prototype (ARM64 / Termux & CPU CI Ready)

An offline, zero-dependency Python experiment that puts a quantized **Qwen2.5-0.5B-Instruct** model into a strict deterministic rhyme, meter, and pronunciation pillory before passing its output to **Piper `en_GB-alan-medium` (`GB Alan`)** for spoken-word narration over a `<= 680 Hz` pentatonic stillness bed.

---

## 🧸 Explain It Like I'm 5

Imagine gluing a fluffy white Santa beard onto a pocket calculator and asking it to write a brand-new *"’Twas the Night Before Christmas"* story about **9D Enneract Santa** and **Jain sevenfold reflection**.

Because a small language model only sees compressed byte chunks instead of hearing sounds, two funny—and revealing—things happen when you leave it unguarded:
1. **Rhyme & Meter Collapse:** It proudly rhymes **"stage"** with **"prose"** or stumbles over tricky holiday words like **poinsettia** (`poyn-SET-ee-uh`), **frankincense** (`FRANG-kin-sens`), and **myrrh** (`MUR`), while marching straight on like nothing went wrong.
2. **TTS Jargon Stumbles:** When you hand the raw text to a speech synthesizer (**GB Alan**), it mangles philosophical and technical terms (`Flyxion`, `Syādvāda`, `Enneract`) into robotic noise.

So we built the **Figgy-Pudding Rhyme Pillory**:
* **Arm A (Unguarded Robot Santa):** `Qwen2.5-0.5B-Instruct` writes the poem with zero phonetic rules.
* **Arm B (The Poinsettia-and-Frankincense Phonetic Gate):** A deterministic Python CPU gate audits every stanza's terminal vowel-coda rhyme keys, syllable bounds, and tricky holiday/technical vocabulary—rejecting broken couplets on the spot before **GB Alan** reads the surviving poem aloud.

---

## 🧭 Why the Serious Parts Matter (Pedagogical Witness Literature & Edge Safety)

Behind the holiday satire, this repository tests **four serious engineering and human-rights questions** drawn directly from our companion archives (`enneract-santa-counter`, `witness-sanitization-gate`, `NonDual-Audio-Preprint-Studio`, and `ndh-mimeograph-engine`):

1. **Exposing Subword Tokenization Blindness (`BPE ≠ Phonology or Meaning`):**  
   Frontier and small LLMs operate over Byte-Pair Encoding (BPE) subword integers rather than acoustic phonemes or formal logic. Just as BPE subword splitting causes models to drop statutory citations, fuse dates, and invert actor agency in legal records (`witness-sanitization-gate`), it blinds Transformers to terminal vowel nuclei and consonant codas in metered verse. Testing phonetic gates on holiday poetry provides a safe, zero-PII laboratory for studying **how deterministic CPU rules can bound probabilistic drift**.
2. **Treating LLMs Strictly as Untrusted Scaffolding (`Search Proposes, Verifier Disposes`):**  
   Alignment-tuned models use softmax probability smoothing to wrap factual or structural failures in confident, fluent prose. By pitting an unguarded 0.5B model against a deterministic validator, this project demonstrates concretely why small open-weight models must be treated as **untrusted candidate generators** governed by hard external invariants—never as self-verifying oracles.
3. **Accessible, Embodied Spoken-Word Delivery (`Piper GB Alan` + Unicode Phonetic Locks):**  
   For blind, low-vision, and neurodivergent researchers experiencing screen fatigue or trauma hypervigilance, dense text walls create real cognitive barriers. Adapting the Unicode phonetic normalizer (`Flyxion` → `FLIK-shun`, `Syādvāda` → `shyahd-VAH-dah`) and `<= 680 Hz` WebAudio/chime low-pass constraints from `NonDual-Audio-Preprint-Studio` ensures that spoken-word synthesis via **Piper `en_GB-alan-medium`** is warm, intelligible, and sensory-safe.
4. **Zero-Egress Edge Sovereignty on Constrained Hardware (`0 B` Cloud Telemetry):**  
   Displaced human rights defenders and independent researchers often work on storage-constrained ARM64 Android/Termux tablets or damaged laptops without cloud API budgets or banking access. Every script in this repository runs **100% offline** with zero third-party Python dependencies and `0 B` external network egress.

---

## 🧪 Pre-Registered Falsification Protocol (`Gates F1–F4`)

Rather than relying on subjective impressions of whether a poem "sounds good," CI evaluates **Arm A (Unguarded)** vs. **Arm B (Poinsettia-and-Frankincense Gated)** across four deterministic falsification gates (`tests/test_poinsettia_gate.py`):

| Gate ID | Invariant Tested | Failure Condition (`ERR_*`) | What It Falsifies |
| :--- | :--- | :--- | :--- |
| **F1** | **AABB Terminal Phonetic Rhyme** | `rhyme_key(line_1) != rhyme_key(line_2)` or `rhyme_key(line_3) != rhyme_key(line_4)` | Catches orthographic-phonetic traps (*stage* `/EIJ/` vs. *prose* `/OWZ/`, *myrrh* `/UR/` vs. *star* `/AR/`). |
| **F2** | **Anapestic Syllable Envelope** | Syllable count outside `[9, 14]` per line or severe stress collision on holiday/math nouns (*poinsettia*, *frankincense*, *holonomy*) | Catches prose-register drift where technical tokens flatten poetic meter. |
| **F3** | **Unicode TTS Pronunciation Lock** | Raw un-normalized jargon (`Flyxion`, `Syādvāda`, `Enneract`, `poinsettia`) passed directly to Piper TTS | Prevents robotic mispronunciation in `en_GB-alan-medium` audio synthesis. |
| **F4** | **Zero-Egress & Sensible Limits** | Any external network call during audit/TTS or audio energy above `680 Hz` chime ceiling | Enforces offline privacy and sensory-safe audio bounds. |

### Honest Limitations (Zero-Flattery Notice)
* **Heuristic Syllable & Rhyme Coverage:** A zero-dependency Python stdlib gate uses vowel-cluster rules plus an explicit pronunciation override dictionary (`poinsettia`, `frankincense`, `myrrh`, `wassail`, `mistletoe`, `stage`, `prose`). It is an **educational falsification harness**, not a full CMU Pronouncing Dictionary or neural prosody model.
* **Small-Model Rejection Overhead:** Under strict `F1–F2` rejection sampling, `Qwen2.5-0.5B-Instruct` may require multiple retries per couplet or fall back to deterministic fixture templates when CPU budgets expire.

---

## 📂 Repository Structure

```text
figgy-pudding-rhyme-pillory/
├── .github/
│   └── workflows/
│       └── pillory_ci.yml                   # Runs unit gates F1–F4, dual-arm Qwen2.5-0.5B & Piper GB Alan WAV
├── src/
│   ├── poinsettia_frankincense_gate.py      # Deterministic AABB rhyme-key, syllable & holiday-word gate (F1–F2)
│   ├── unicode_phonetic_lock.py             # Pronunciation normalizer for GB Alan TTS (Gate F3)
│   └── generate_enneract_christmas.py       # Arm A (unguarded) vs. Arm B (pillory-gated) Qwen2.5-0.5B runner
├── scripts/
│   └── narrate_gb_alan.sh                   # Offline Piper (en_GB-alan-medium) + <= 680 Hz chime synthesizer
├── tests/
│   └── test_poinsettia_gate.py              # Zero-dependency unittest suite verifying F1–F4
├── docs/
│   └── PREPRINT_PILLORY_AUDIT.md            # Empirical comparison of Arm A vs. Arm B & mechanistic notes
└── README.md
```

---

## 🚀 Quickstart (Offline / Termux / Linux)

```bash
# 1. Clone repository
git clone git@github.com:Borealiscodes/figgy-pudding-rhyme-pillory.git
cd figgy-pudding-rhyme-pillory

# 2. Run zero-dependency falsification tests (Gates F1–F4)
python3 -m unittest discover -s tests -v

# 3. Synthesize spoken-word narration with Piper GB Alan (requires local piper + en_GB-alan-medium.onnx)
bash scripts/narrate_gb_alan.sh docs/sample_enneract_verse.txt output_gb_alan.wav
```

---

## 🔗 Companion Lineage & Licenses

* **Companion Repositories:** `enneract-santa-counter` (9D hypercube & Jain *Syādvāda* counter-architecture) · `NonDual-Audio-Preprint-Studio` (Unicode phonetic locks & `<= 680 Hz` audio bed) · `witness-sanitization-gate` (deterministic CPU falsification) · `ndh-mimeograph-engine` (air-gapped witness substrate).
* **Licenses:** Source code released under the **MIT License**; documentation, preprints, and verse telemetry logs released under **CC-BY-4.0**.
