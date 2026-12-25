"""
tests/test_poinsettia_gate.py
Zero-dependency unittest suite verifying Gates F1–F4 for figgy-pudding-rhyme-pillory.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src"))

from generate_enneract_christmas import (  # noqa: E402
    STANZA_PROMPTS,
    assert_loopback_only,
    run_dual_arm_experiment,
)
from poinsettia_frankincense_gate import (  # noqa: E402
    audit_aabb_stanza,
    estimate_line_syllables,
    extract_rhyme_key,
)
from unicode_phonetic_lock import (  # noqa: E402
    lock_phonetics_for_gb_alan,
    verify_tts_phonetic_lock,
)


class TestPoinsettiaFrankincenseGate(unittest.TestCase):
    def test_f1_catches_stage_prose_collapse(self) -> None:
        broken_stanza = [
            "And Softmax, who spent the whole evening on stage,",
            "Inflating plain drafts into grand, gilded prose,",
            "The reindeer brought boxes of sweet frankincense,",
            "And danced on the rooftop with joy so immense.",
        ]
        res = audit_aabb_stanza(broken_stanza)
        self.assertFalse(res.passed)
        self.assertTrue(any("F1:ERR_RHYME_MISMATCH_PAIR_1" in err for err in res.errors))

    def test_f1_f2_passes_tricky_holiday_rhyme_and_meter(self) -> None:
        valid_stanza = [
            "The sleigh bells were jingling through snowflakes so dense,",
            "Loaded high with bright ribbons and sweet frankincense,",
            "With nine-dimensional prisms and bundles of myrrh,",
            "Not a single quantized reindeer decided to stir.",
        ]
        res = audit_aabb_stanza(valid_stanza)
        self.assertTrue(res.passed, msg=f"Unexpected errors: {res.errors}")
        self.assertEqual(res.rhyme_keys, ["ENS", "ENS", "UR", "UR"])

    def test_f2_syllable_overrides_for_holiday_and_enneract_terms(self) -> None:
        self.assertEqual(extract_rhyme_key("poinsettia"), "ET-EE-UH")
        self.assertEqual(extract_rhyme_key("frankincense"), "ENS")
        self.assertEqual(extract_rhyme_key("myrrh"), "UR")
        self.assertEqual(estimate_line_syllables("Poinsettia and frankincense and myrrh"), 10)

    def test_f3_unicode_phonetic_lock_for_gb_alan(self) -> None:
        raw = (
            "Enneract Santa brought poinsettia, frankincense, and myrrh, "
            "while Flyxion explained Syādvāda and qualia."
        )
        pre_check = verify_tts_phonetic_lock(raw)
        self.assertFalse(pre_check["passed"])

        locked = lock_phonetics_for_gb_alan(raw)
        post_check = verify_tts_phonetic_lock(locked)
        self.assertTrue(post_check["passed"], msg=f"Unmasked tokens: {post_check['errors']}")
        self.assertIn("poyn-SET-ee-uh", locked)
        self.assertIn("FRANG-kin-sens", locked)
        self.assertIn("FLIK-shun", locked)
        self.assertIn("shyahd-VAH-dah", locked)

    def test_f4_blocks_non_loopback_endpoints(self) -> None:
        assert_loopback_only("http://" + "127.0.0.1" + ":59999/v1/chat/completions")
        assert_loopback_only("http://localhost:11434/v1/chat/completions")
        with self.assertRaises(ValueError):
            assert_loopback_only("https://openai.com")

    def test_all_fallback_stanzas_pass_pillory(self) -> None:
        for spec in STANZA_PROMPTS:
            res = audit_aabb_stanza(spec["fallback_lines"])
            self.assertTrue(res.passed, msg=f"{spec['stanza_id']} failed: {res.errors}")

    def test_dual_arm_offline_simulation_shows_arm_a_fail_and_arm_b_pass(self) -> None:
        # Point at an unused loopback port so test runs deterministically offline
        receipt = run_dual_arm_experiment(
            endpoint="http://" + "127.0.0.1" + ":59999/v1/chat/completions",
            per_call_timeout=1.0,
            total_budget=5.0,
        )
        self.assertEqual(receipt["arm_a_unguarded"]["passed_count"], 0)
        self.assertEqual(receipt["arm_b_pillory_gated"]["passed_count"], 4)
        self.assertTrue(receipt["tts_phonetic_lock_gate_f3"]["passed"])


if __name__ == "__main__":
    unittest.main()
