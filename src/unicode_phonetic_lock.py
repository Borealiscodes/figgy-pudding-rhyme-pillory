"""
src/unicode_phonetic_lock.py
Deterministic Unicode phonetic pronunciation normalizer (Gate F3) for
Piper en_GB-alan-medium (GB Alan) TTS narration in figgy-pudding-rhyme-pillory.
Zero external dependencies (Python 3.11+ stdlib only).
"""

from __future__ import annotations

import re
from typing import Dict, List, Tuple

# Ordered pronunciation replacements so GB Alan speaks tricky Christmas words
# and Enneract Santa terms naturally without robotic spelling-out.
PHONETIC_TTS_MAP: List[Tuple[str, str]] = [
    (r"\bpoinsettias\b", "poyn-SET-ee-uhz"),
    (r"\bpoinsettia\b", "poyn-SET-ee-uh"),
    (r"\bfrankincense\b", "FRANG-kin-sens"),
    (r"\bmyrrh\b", "mur"),
    (r"\bwassail\b", "WAH-sul"),
    (r"\bmistletoe\b", "MIS-ul-toe"),
    (r"\bfiggy\b", "FIG-ee"),
    (r"\benneract\b", "EN-er-akt"),
    (r"\bsyādvāda\b", "shyahd-VAH-dah"),
    (r"\bsyadvada\b", "shyahd-VAH-dah"),
    (r"\bsaptabhaṅgī\b", "sup-tuh-BHUNG-gee"),
    (r"\bflyxion\b", "FLIK-shun"),
    (r"\bqualia\b", "KWAH-lee-uh"),
    (r"\bsoftmax\b", "SOFT-maks"),
    (r"\bholonomy\b", "huh-LON-uh-mee"),
    (r"\b9D\b", "nine-dimensional"),
    (r"\b0\.5B\b", "half-billion-parameter"),
    (r"\bQwen2\.5-0\.5B-Instruct\b", "Kwen two-point-five half-billion instruct"),
]

# Tokens that should never reach Piper TTS un-normalized
RAW_JARGON_TOKENS: List[str] = [
    "poinsettia",
    "frankincense",
    "enneract",
    "syādvāda",
    "syadvada",
    "flyxion",
    "qualia",
    "holonomy",
    "9d",
]


def lock_phonetics_for_gb_alan(text: str) -> str:
    """Apply case-insensitive phonetic respellings for Piper en_GB-alan-medium."""
    normalized = text
    for pattern, replacement in PHONETIC_TTS_MAP:
        normalized = re.sub(pattern, replacement, normalized, flags=re.IGNORECASE)
    return normalized


def verify_tts_phonetic_lock(spoken_text: str) -> Dict[str, object]:
    """
    Gate F3: Verify that no raw un-normalized holiday/Enneract jargon
    remains in the text passed to Piper TTS.
    """
    lowered = spoken_text.lower()
    unmasked: List[str] = []
    for token in RAW_JARGON_TOKENS:
        if re.search(rf"\b{re.escape(token)}\b", lowered):
            unmasked.append(token)
    return {
        "passed": len(unmasked) == 0,
        "errors": [f"F3:ERR_UNMASKED_TTS_TOKEN({tok})" for tok in unmasked],
    }
