"""
src/poinsettia_frankincense_gate.py
Deterministic AABB rhyme-key, anapestic syllable-envelope, and tricky holiday-word
falsification gate (Gates F1–F2) for figgy-pudding-rhyme-pillory.
Zero external dependencies (Python 3.11+ stdlib only).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Dict, List

# Explicit phonetic tail overrides for tricky holiday words, Enneract Santa lore,
# and non-phonemic English spelling traps (e.g., stage vs. prose, myrrh vs. star).
PHONETIC_RHYME_TAILS: Dict[str, str] = {
    # Holiday vocabulary traps
    "poinsettia": "ET-EE-UH",
    "frankincense": "ENS",
    "sense": "ENS",
    "dense": "ENS",
    "commence": "ENS",
    "immense": "ENS",
    "myrrh": "UR",
    "fir": "UR",
    "stir": "UR",
    "purr": "UR",
    "her": "UR",
    "star": "AR",
    "far": "AR",
    "car": "AR",
    "wassail": "AYL",
    "ail": "AYL",
    "sale": "AYL",
    "sleigh": "AY",
    "day": "AY",
    "way": "AY",
    "say": "AY",
    "play": "AY",
    "mistletoe": "OW",
    "snow": "OW",
    "glow": "OW",
    "below": "OW",
    "know": "OW",
    "show": "OW",
    "go": "OW",
    "prose": "OWZ",
    "goes": "OWZ",
    "toes": "OWZ",
    "snows": "OWZ",
    "nose": "OWZ",
    "rose": "OWZ",
    "froze": "OWZ",
    "stage": "EIJ",
    "page": "EIJ",
    "gauge": "EIJ",
    "cage": "EIJ",
    "age": "EIJ",
    "chimed": "AYMD",
    "rhymed": "AYMD",
    "timed": "AYMD",
    "night": "AYT",
    "light": "AYT",
    "bright": "AYT",
    "sight": "AYT",
    "flight": "AYT",
    "white": "AYT",
    "claus": "AWZ",
    "laws": "AWZ",
    "paws": "AWZ",
    "clause": "AWZ",
    "beard": "EERD",
    "cheered": "EERD",
    "steered": "EERD",
    "appeared": "EERD",
    "chute": "OOT",
    "boot": "OOT",
    "suit": "OOT",
    "root": "OOT",
    "calculator": "AY-TER",
    "later": "AY-TER",
    "rotator": "AY-TER",
    "enneract": "AKT",
    "fact": "AKT",
    "exact": "AKT",
    "packed": "AKT",
    "stacked": "AKT",
    "santa": "AN-TUH",
    "mantle": "AN-TUL",
    "pudding": "UD-ING",
    "gooding": "UD-ING",
    "tree": "EE",
    "three": "EE",
    "see": "EE",
    "free": "EE",
    "glee": "EE",
    "bells": "ELZ",
    "tells": "ELZ",
    "spells": "ELZ",
    "dwells": "ELZ",
}

# Explicit syllable counts for tricky holiday & Enneract Santa words
SYLLABLE_OVERRIDES: Dict[str, int] = {
    "poinsettia": 4,
    "frankincense": 3,
    "myrrh": 1,
    "wassail": 2,
    "mistletoe": 3,
    "enneract": 3,
    "syadvada": 3,
    "syādvāda": 3,
    "qualia": 3,
    "calculator": 4,
    "santa": 2,
    "claus": 1,
    "sleigh": 1,
    "reindeer": 2,
    "chimney": 2,
    "stockings": 2,
    "gumball": 2,
    "hypercube": 3,
    "naughty": 2,
    "nice": 1,
    "christmas": 2,
    "pudding": 2,
    "figgy": 2,
    "holonomy": 4,
    "softmax": 2,
}


@dataclass
class StanzaAuditResult:
    passed: bool
    rhyme_keys: List[str] = field(default_factory=list)
    syllable_counts: List[int] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)


def normalize_word(word: str) -> str:
    return re.sub(r"[^a-zā]", "", word.lower())


def extract_rhyme_key(word: str) -> str:
    """Return a deterministic phonetic tail key for end-rhyme matching."""
    clean = normalize_word(word)
    if not clean:
        return ""
    if clean in PHONETIC_RHYME_TAILS:
        return PHONETIC_RHYME_TAILS[clean]
    # Silent-e normalization for common CVCe patterns
    stem = clean[:-1] if len(clean) > 3 and clean.endswith("e") and not clean.endswith(("ee", "le")) else clean
    match = re.search(r"([aeiouy]+[^aeiouy]*)$", stem)
    return match.group(1).upper() if match else stem.upper()


def estimate_line_syllables(line: str) -> int:
    """Estimate total syllables in a poetic line using overrides + vowel nuclei."""
    tokens = re.findall(r"[a-zA-ZāĀ']+", line.lower())
    total = 0
    for tok in tokens:
        clean = normalize_word(tok)
        if not clean:
            continue
        if clean in SYLLABLE_OVERRIDES:
            total += SYLLABLE_OVERRIDES[clean]
            continue
        w = re.sub(r"e$", "", clean) if len(clean) > 2 and not clean.endswith("le") else clean
        groups = re.findall(r"[aeiouy]+", w)
        total += max(1, len(groups))
    return total


def audit_aabb_stanza(
    lines: List[str],
    min_syllables: int = 9,
    max_syllables: int = 14,
) -> StanzaAuditResult:
    """
    Validate a 4-line AABB holiday stanza against Gates F1 (rhyme) & F2 (meter).
    """
    cleaned = [ln.strip() for ln in lines if ln.strip()]
    if len(cleaned) != 4:
        return StanzaAuditResult(
            passed=False,
            errors=[f"F1:ERR_STANZA_LINE_COUNT(expected=4,got={len(cleaned)})"],
        )

    rhyme_keys: List[str] = []
    syllables: List[int] = []
    errors: List[str] = []

    for idx, line in enumerate(cleaned):
        words = [w.strip("'") for w in re.findall(r"[a-zA-ZāĀ']+", line) if w.strip("'")]
        last_word = words[-1] if words else ""
        r_key = extract_rhyme_key(last_word)
        rhyme_keys.append(r_key)

        syl = estimate_line_syllables(line)
        syllables.append(syl)
        if not (min_syllables <= syl <= max_syllables):
            errors.append(
                f"F2:ERR_METER_BOUNDS(line={idx+1},syllables={syl},allowed={min_syllables}..{max_syllables})"
            )

    if not rhyme_keys[0] or rhyme_keys[0] != rhyme_keys[1]:
        errors.append(f"F1:ERR_RHYME_MISMATCH_PAIR_1({rhyme_keys[0]}!={rhyme_keys[1]})")
    if not rhyme_keys[2] or rhyme_keys[2] != rhyme_keys[3]:
        errors.append(f"F1:ERR_RHYME_MISMATCH_PAIR_2({rhyme_keys[2]}!={rhyme_keys[3]})")
    if rhyme_keys[0] and rhyme_keys[0] == rhyme_keys[2]:
        errors.append(f"F1:WARN_MONORHYME_AAAA({rhyme_keys[0]})")

    return StanzaAuditResult(
        passed=len(errors) == 0,
        rhyme_keys=rhyme_keys,
        syllable_counts=syllables,
        errors=errors,
    )
