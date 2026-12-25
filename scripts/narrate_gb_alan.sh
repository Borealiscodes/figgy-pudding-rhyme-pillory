#!/usr/bin/env bash
# scripts/narrate_gb_alan.sh
# Synthesize Enneract Santa Christmas narration with Piper (en_GB-alan-medium)
# and mix a gentle <= 680 Hz pentatonic chime bed using zero-dependency Python stdlib.

set -euo pipefail

INPUT_TXT="${1:-results/gb_alan_narration.txt}"
OUTPUT_WAV="${2:-results/enneract_santa_gb_alan.wav}"
VOICE_MODEL="${PIPER_VOICE_MODEL:-models/en_GB-alan-medium.onnx}"
RAW_VOICE_WAV="results/raw_gb_alan_voice.wav"
CHIME_WAV="results/pentatonic_chime_680hz.wav"

mkdir -p "$(dirname "$OUTPUT_WAV")"

if [[ ! -f "$INPUT_TXT" ]]; then
  echo "ERROR: Input narration script not found at $INPUT_TXT" >&2
  exit 1
fi

# 1. Verify Gate F3 (Unicode Phonetic Lock) before synthesis
PYTHONPATH=src python3 -c "
import pathlib, sys
from unicode_phonetic_lock import verify_tts_phonetic_lock
txt = pathlib.Path('$INPUT_TXT').read_text(encoding='utf-8')
res = verify_tts_phonetic_lock(txt)
if not res['passed']:
    print('Gate F3 failed:', res['errors'], file=sys.stderr)
    sys.exit(1)
print('Gate F3 passed: all holiday/Enneract terms phonetically locked for GB Alan.')
"

# 2. Synthesize speech with Piper en_GB-alan-medium
if ! command -v piper >/dev/null 2>&1; then
  echo "ERROR: 'piper' binary not found in PATH." >&2
  exit 1
fi

if [[ ! -f "$VOICE_MODEL" ]]; then
  echo "ERROR: Piper voice model not found at $VOICE_MODEL" >&2
  exit 1
fi

piper --model "$VOICE_MODEL" --output_file "$RAW_VOICE_WAV" < "$INPUT_TXT"

# 3. Synthesize <= 680 Hz pentatonic chime bed & mix gently under GB Alan (stdlib only)
python3 - <<PY
import math, struct, wave

voice_path = "$RAW_VOICE_WAV"
out_path = "$OUTPUT_WAV"

with wave.open(voice_path, "rb") as vf:
    n_channels = vf.getnchannels()
    sampwidth = vf.getsampwidth()
    framerate = vf.getframerate()
    n_frames = vf.getnframes()
    raw_bytes = vf.readframes(n_frames)

assert sampwidth == 2, f"Expected 16-bit PCM WAV, got sampwidth={sampwidth}"
voice_samples = struct.unpack(f"<{n_frames * n_channels}h", raw_bytes)

# Pentatonic notes strictly <= 680 Hz (C4, D4, E4, G4, A4, C5)
notes_hz = [261.63, 293.66, 329.63, 392.00, 440.00, 523.25]
note_dur_sec = 1.25
frames_per_note = int(framerate * note_dur_sec)

mixed = []
for i in range(n_frames):
    t = i / framerate
    note_idx = (i // frames_per_note) % len(notes_hz)
    local_t = (i % frames_per_note) / framerate
    freq = notes_hz[note_idx]
    # Soft exponential bell envelope at low background gain (~0.045)
    env = math.exp(-3.2 * local_t) * min(1.0, local_t * 40.0)
    chime = int(32767 * 0.045 * env * math.sin(2.0 * math.pi * freq * t))

    for ch in range(n_channels):
        v = voice_samples[i * n_channels + ch]
        combined = max(-32768, min(32767, v + chime))
        mixed.append(combined)

with wave.open(out_path, "wb") as out_f:
    out_f.setnchannels(n_channels)
    out_f.setsampwidth(2)
    out_f.setframerate(framerate)
    out_f.writeframes(struct.pack(f"<{len(mixed)}h", *mixed))

print(f"Synthesized GB Alan + <= 680 Hz pentatonic chime WAV: {out_path} ({n_frames / framerate:.2f}s)")
PY
