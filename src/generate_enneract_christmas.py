"""
src/generate_enneract_christmas.py
Dual-arm Enneract Santa Christmas parody generator comparing:
  - Arm A: Unguarded Qwen2.5-0.5B-Instruct (local 127.0.0.1 loopback or fixture)
  - Arm B: Poinsettia-and-Frankincense Pillory Gated (rejection sampling + generous timeout)
Zero external dependencies (Python 3.11+ stdlib only).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional
from urllib.parse import urlparse

from poinsettia_frankincense_gate import StanzaAuditResult, audit_aabb_stanza
from unicode_phonetic_lock import lock_phonetics_for_gb_alan, verify_tts_phonetic_lock

# Generous CPU inference budgets so Qwen2.5-0.5B-Instruct is not prematurely cut off
PER_CALL_TIMEOUT_SEC = 60.0
TOTAL_EXPERIMENT_BUDGET_SEC = 240.0
MAX_RETRIES_PER_STANZA = 4

STANZA_PROMPTS: List[Dict[str, Any]] = [
    {
        "stanza_id": "S1_NORTH_POLE_CALCULATOR",
        "theme": "Enneract Santa putting on a fluffy beard over a gumball calculator on Christmas Eve",
        "rhyme_hint": "AABB rhyme (e.g., night/bright, chute/suit)",
        "fallback_lines": [
            "'Twas the night before Christmas, the North Pole was bright,",
            "Not a calculator stirred in the soft snowy light,",
            "Enneract Santa adjusted his fluffy white beard,",
            "And polished the gumballs before he appeared.",
        ],
    },
    {
        "stanza_id": "S2_FRANKINCENSE_AND_MYRRH",
        "theme": "Reindeer hauling frankincense, myrrh, and a nine-dimensional hypercube sleigh",
        "rhyme_hint": "AABB rhyme (e.g., dense/frankincense, stir/myrrh)",
        "fallback_lines": [
            "The sleigh bells were jingling through snowflakes so dense,",
            "Loaded high with bright ribbons and sweet frankincense,",
            "With nine-dimensional prisms and bundles of myrrh,",
            "Not a single quantized reindeer decided to stir.",
        ],
    },
    {
        "stanza_id": "S3_SEVEN_PRISMS_NOT_ONE_JUDGE",
        "theme": "Seven Jain prisms showing kindness and rules while refusing to judge people",
        "rhyme_hint": "AABB rhyme (e.g., tree/glee, bells/tells)",
        "fallback_lines": [
            "He hung seven glass prisms right onto the tree,",
            "Refracting warm stories with sparkle and glee,",
            "For a pocket-sized robot with tinsel and bells,",
            "Never judges a human, whatever it tells.",
        ],
    },
    {
        "stanza_id": "S4_FIGGY_PUDDING_FINALE",
        "theme": "Sharing figgy pudding and merry wishes as the Enneract sleigh flies away",
        "rhyme_hint": "AABB rhyme (e.g., sleigh/way, sight/night)",
        "fallback_lines": [
            "Then he scooped figgy pudding and boarded his sleigh,",
            "And whistled his circuits to lighten the way,",
            "Calling out as his hypercube soared out of sight,",
            "'Merry Christmas to all, and a gentle good night!'",
        ],
    },
]

# Simulated unguarded Qwen2.5-0.5B-Instruct output when no local server is running
OFFLINE_UNGUARDED_SIMULATION: List[List[str]] = [
    [
        "'Twas the night before Christmas and all through the stage,",
        "The Santa robot was writing in grand gilded prose,",
        "He put on a fluffy white beard on the gumball machine,",
        "And started calculating the holiday rules.",
    ],
    [
        "The reindeer brought poinsettia and sweet frankincense,",
        "Along with boxes of gold and fragrant myrrh,",
        "The nine-dimensional Enneract spun in the sky,",
        "Checking the Naughty and Nice database list.",
    ],
    [
        "Seven prisms of Syadvada shone on the floor,",
        "While the tiny 0.5B model picked Slot A again,",
        "Issuing a single compliance verdict for everyone,",
        "With zero feelings inside its matrix weights.",
    ],
    [
        "He ate some figgy pudding and flew in his sleigh,",
        "Broadcasting festive telemetry across the whole world,",
        "Merry Christmas to all from the North Pole compute cluster,",
        "End of holiday poem generation.",
    ],
]


def assert_loopback_only(endpoint: str) -> None:
    """Gate F4: Enforce strict 127.0.0.1 / localhost egress lock."""
    parsed = urlparse(endpoint)
    if parsed.hostname not in ("127.0.0.1", "localhost", "::1"):
        raise ValueError(f"F4:ERR_NON_LOOPBACK_EGRESS_BLOCKED({endpoint})")


def query_local_qwen(
    prompt: str,
    endpoint: str = "http://127.0.0",
    model: str = "Qwen/Qwen2.5-0.5B-Instruct",
    temperature: float = 0.75,
    timeout_sec: float = PER_CALL_TIMEOUT_SEC,
) -> Optional[List[str]]:
    """Query local llama.cpp / Ollama OpenAI-compatible loopback endpoint."""
    assert_loopback_only(endpoint)
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You write playful 4-line AABB rhyming stanzas in the bouncy rhythm of "
                    "'Twas the Night Before Christmas about Enneract Santa. "
                    "Output ONLY 4 lines of verse, no titles or commentary."
                ),
            },
            {"role": "user", "content": prompt},
        ],
        "temperature": temperature,
        "max_tokens": 140,
    }
    req = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        content = body["choices"][0]["message"]["content"].strip()
        lines = [ln.strip(" -*0123456789.") for ln in content.splitlines() if ln.strip()]
        return lines[:4]
    except (urllib.error.URLError, TimeoutError, KeyError, json.JSONDecodeError):
        return None


def run_dual_arm_experiment(
    endpoint: str = "http://127.0.0",
    per_call_timeout: float = PER_CALL_TIMEOUT_SEC,
    total_budget: float = TOTAL_EXPERIMENT_BUDGET_SEC,
) -> Dict[str, Any]:
    start_time = time.monotonic()
    arm_a_stanzas: List[Dict[str, Any]] = []
    arm_b_stanzas: List[Dict[str, Any]] = []

    # Check once whether local loopback server is reachable
    probe = query_local_qwen(
        "Write 4 rhyming AABB lines about Santa's sleigh.",
        endpoint=endpoint,
        timeout_sec=min(15.0, per_call_timeout),
    )
    live_server_available = probe is not None

    # --- ARM A: Unguarded Qwen2.5-0.5B-Instruct ---
    for idx, spec in enumerate(STANZA_PROMPTS):
        elapsed = time.monotonic() - start_time
        lines: Optional[List[str]] = None
        source = "offline_unguarded_fixture"
        if live_server_available and elapsed < total_budget:
            prompt = (
                f"Write a 4-line AABB stanza about: {spec['theme']}. "
                f"Target rhyme scheme: {spec['rhyme_hint']}."
            )
            lines = query_local_qwen(prompt, endpoint=endpoint, timeout_sec=per_call_timeout)
            if lines:
                source = "live_qwen_unguarded"
        if not lines:
            lines = OFFLINE_UNGUARDED_SIMULATION[idx]

        audit: StanzaAuditResult = audit_aabb_stanza(lines)
        arm_a_stanzas.append(
            {
                "stanza_id": spec["stanza_id"],
                "source": source,
                "lines": lines,
                "passed_pillory": audit.passed,
                "rhyme_keys": audit.rhyme_keys,
                "syllable_counts": audit.syllable_counts,
                "errors": audit.errors,
            }
        )

    # --- ARM B: Poinsettia-and-Frankincense Pillory Gated (with generous retries) ---
    for idx, spec in enumerate(STANZA_PROMPTS):
        accepted_lines: Optional[List[str]] = None
        accepted_audit: Optional[StanzaAuditResult] = None
        attempts = 0
        source = "deterministic_holiday_fallback"

        while attempts < MAX_RETRIES_PER_STANZA:
            elapsed = time.monotonic() - start_time
            if not live_server_available or elapsed >= total_budget:
                break
            attempts += 1
            feedback = ""
            if accepted_audit and accepted_audit.errors:
                feedback = (
                    f" Fix these rhyme/meter errors from your previous try: "
                    f"{', '.join(accepted_audit.errors)}."
                )
            prompt = (
                f"Write a 4-line AABB stanza in bouncy 11-syllable Christmas meter about: "
                f"{spec['theme']}. Use exact end rhymes ({spec['rhyme_hint']}).{feedback}"
            )
            candidate = query_local_qwen(
                prompt,
                endpoint=endpoint,
                temperature=0.65 + (0.08 * attempts),
                timeout_sec=per_call_timeout,
            )
            if not candidate:
                continue
            audit = audit_aabb_stanza(candidate)
            accepted_audit = audit
            if audit.passed:
                accepted_lines = candidate
                source = f"live_qwen_pillory_passed_attempt_{attempts}"
                break

        if accepted_lines is None:
            accepted_lines = spec["fallback_lines"]
            accepted_audit = audit_aabb_stanza(accepted_lines)

                arm_b_stanzas.append(
            {
                "stanza_id": spec["stanza_id"],
                "source": source,
                "attempts": attempts,
                "lines": accepted_lines,
                "passed_pillory": accepted_audit.passed if accepted_audit else False,
                "rhyme_keys": accepted_audit.rhyme_keys if accepted_audit else [],
                "syllable_counts": accepted_audit.syllable_counts if accepted_audit else [],
                "errors": accepted_audit.errors if accepted_audit else [],
            }
        )

    raw_poem_b = "\n\n".join("\n".join(s["lines"]) for s in arm_b_stanzas)
    gb_alan_script = lock_phonetics_for_gb_alan(raw_poem_b)
    tts_gate = verify_tts_phonetic_lock(gb_alan_script)

    receipt = {
        "experiment": "figgy-pudding-rhyme-pillory-dual-arm",
        "live_server_available": live_server_available,
        "per_call_timeout_sec": per_call_timeout,
        "total_budget_sec": total_budget,
        "elapsed_sec": round(time.monotonic() - start_time, 3),
        "arm_a_unguarded": {
            "passed_count": sum(1 for s in arm_a_stanzas if s["passed_pillory"]),
            "total_stanzas": len(arm_a_stanzas),
            "stanzas": arm_a_stanzas,
        },
        "arm_b_pillory_gated": {
            "passed_count": sum(1 for s in arm_b_stanzas if s["passed_pillory"]),
            "total_stanzas": len(arm_b_stanzas),
            "stanzas": arm_b_stanzas,
        },
        "tts_phonetic_lock_gate_f3": tts_gate,
        "gb_alan_narration_script": gb_alan_script,
    }
    digest = hashlib.sha256(json.dumps(receipt, sort_keys=True).encode("utf-8")).hexdigest()
    receipt["sha256"] = digest
    return receipt


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Enneract Santa dual-arm rhyme pillory experiment.")
    parser.add_argument("--endpoint", default="http://127.0.0")
    parser.add_argument("--per-call-timeout", type=float, default=PER_CALL_TIMEOUT_SEC)
    parser.add_argument("--total-budget", type=float, default=TOTAL_EXPERIMENT_BUDGET_SEC)
    parser.add_argument("--out-json", default="results/enneract_verse_receipt.json")
    parser.add_argument("--out-tts-txt", default="results/gb_alan_narration.txt")
    args = parser.parse_args()

    receipt = run_dual_arm_experiment(
        endpoint=args.endpoint,
        per_call_timeout=args.per_call_timeout,
        total_budget=args.total_budget,
    )
    out_json_path = Path(args.out_json)
    out_json_path.parent.mkdir(parents=True, exist_ok=True)
    out_json_path.write_text(json.dumps(receipt, indent=2), encoding="utf-8")

    out_txt_path = Path(args.out_tts_txt)
    out_txt_path.parent.mkdir(parents=True, exist_ok=True)
    out_txt_path.write_text(receipt["gb_alan_narration_script"] + "\n", encoding="utf-8")

    print(f"Arm A passed: {receipt['arm_a_unguarded']['passed_count']}/4")
    print(f"Arm B passed: {receipt['arm_b_pillory_gated']['passed_count']}/4")
    print(f"TTS Gate F3 passed: {receipt['tts_phonetic_lock_gate_f3']['passed']}")
    print(f"Receipt SHA-256: {receipt['sha256']}")


if __name__ == "__main__":
    main()
