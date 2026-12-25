"""Offline tests: no API key and no model download needed."""
import os
import unittest

import prompts
import rag


class OfflineTests(unittest.TestCase):
    def setUp(self):
        self.saved_key = os.environ.pop("OPENROUTER_API_KEY", None)

    def tearDown(self):
        if self.saved_key is not None:
            os.environ["OPENROUTER_API_KEY"] = self.saved_key

    def test_retrieve_returns_top_k_best_first(self):
        hits = rag.retrieve("What documents do I need for a theft claim?", top_k=4)
        scores = [hit["score"] for hit in hits]
        self.assertEqual(len(hits), 4)
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_answer_cites_a_real_clause(self):
        result, _ = rag.answer_question("What documents do I need for a theft claim?", "mock", min_score=0.0)
        tags = {clause["tag"] for clause in rag.CLAUSES}
        self.assertTrue(result["citations"])
        self.assertTrue(set(result["citations"]) <= tags)

    def test_abstains_below_min_score(self):
        result, trace = rag.answer_question("What is the premium for a new SUV?", "mock", min_score=1.01)
        self.assertEqual(result["citations"], [])
        self.assertTrue(result["needs_human"])
        self.assertIsNone(trace["prompt"])  # stopped before any model call

    def test_claims_always_go_to_a_human(self):
        for name, claim in prompts.DEMO_CLAIMS.items():
            with self.subTest(name):
                decision, _ = rag.check_claim(claim, "mock")
                self.assertTrue(decision["needs_human"])

    def test_flood_without_engine_protect(self):
        decision, _ = rag.check_claim(prompts.DEMO_CLAIMS["Flooded engine (no Engine Protect)"], "mock")
        self.assertEqual(decision["pre_assessment"], "likely_not_covered")

    def test_parse_json(self):
        self.assertEqual(rag.parse_json('```json\n{"a": 1}\n```'), {"a": 1})
        self.assertIn("error", rag.parse_json("no json here"))


if __name__ == "__main__":
    unittest.main()
