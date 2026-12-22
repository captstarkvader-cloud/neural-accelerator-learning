import unittest
from learning_state import advance, calculate_grade, complete_day, start_day, resume_stage, day_passes, enqueue_retention, progress, record_attempt, record_retention_result, retention_dates, start_exam, validate_state

BASE = {"scores": {"conceptual": 16, "mathematical": 16, "implementation": 20,
                    "hardware": 16, "viva": 8, "documentation": 4},
        "mandatory_tests_passed": True, "viva_completed": True,
        "closed_book_exam": {"completed": True, "closed_book": True,
                             "scores": {"conceptual": 16, "mathematical": 16}},
        "critical_misconceptions": []}

class LearningStateTests(unittest.TestCase):
    def test_grade_bands_and_full_weight(self):
        self.assertEqual(calculate_grade(BASE["scores"])["grade"], "B")
        self.assertEqual(calculate_grade({k: m for k, m in {"conceptual":20,"mathematical":20,"implementation":25,"hardware":20,"viva":10,"documentation":5}.items()})["grade"], "S")

    def test_every_grade_band(self):
        for points, expected in [(19, "S"), (18, "A+"), (17, "A"), (16, "B"), (14, "C"), (12, "D"), (11, "F")]:
            result = calculate_grade({"conceptual": points}, ["conceptual"])
            self.assertEqual(result["grade"], expected)

    def test_inapplicable_weight_is_redistributed(self):
        result = calculate_grade({"conceptual": 18, "mathematical": 18, "hardware": 18, "viva": 9, "documentation": 5},
                                 ["conceptual", "mathematical", "hardware", "viva", "documentation"])
        self.assertEqual(result["overall"], 90.7)

    def test_category_floor_and_mandatory_gates(self):
        self.assertTrue(day_passes(BASE))
        low = {**BASE, "scores": {**BASE["scores"], "viva": 6}}
        self.assertFalse(day_passes(low))
        self.assertFalse(day_passes({**BASE, "closed_book_exam": {"completed": False, "closed_book": True, "scores": {"conceptual": 20, "mathematical": 20}}}))
        self.assertFalse(day_passes({**BASE, "closed_book_exam": {"completed": True, "closed_book": True, "scores": {"conceptual": 10, "mathematical": 16}}}))
        self.assertFalse(day_passes({**BASE, "mandatory_tests_passed": False}))
        self.assertFalse(day_passes({**BASE, "viva_completed": False}))
        self.assertFalse(day_passes({**BASE, "critical_misconceptions": ["shape confusion"]}))

    def test_start_day_enforces_current_day(self):
        state = {"current_day": 1, "current_stage": "not_started", "completed_days": []}
        with self.assertRaises(ValueError): start_day(state, 2)
        start_day(state, 1)
        self.assertEqual(state["current_stage"], "daily_guide")
        self.assertEqual(advance(state, {"guide_presented": True}), "retention_quiz")
        self.assertEqual(advance(state, {"not_applicable": True}), "prerequisite_diagnostic")
        self.assertEqual(advance(state, {"skipped": True}), "guided_study")

    def test_resume_keeps_persisted_stage_and_activity(self):
        state = {"current_day": 3, "current_stage": "implementation_lab",
                 "current_activity": "debug accumulator corner cases"}
        before = dict(state)
        self.assertEqual(resume_stage(state), {"current_day": 3, "current_stage": "implementation_lab",
                                               "current_activity": "debug accumulator corner cases"})
        self.assertEqual(state, before)

    def test_stage_requires_stage_specific_evidence(self):
        state = {"current_stage": "implementation_lab"}
        with self.assertRaises(ValueError): advance(state, {"submission_path": "projects/x"})
        self.assertEqual(advance(state, {"submission_path": "projects/x", "tests_passed": True}), "hardware_challenge")

    def test_final_gate_routes_to_remediation_then_requires_retest(self):
        state = {"current_stage": "final_evaluation"}
        bad = {**BASE, "scores": {**BASE["scores"], "conceptual": 10}}
        self.assertEqual(advance(state, {"assessment": bad}), "remediation")
        with self.assertRaises(ValueError):
            advance(state, {"assessment": bad})
        self.assertEqual(advance(state, {"corrective_work": "rederived scalar update", "assessment": BASE}), "completion")

    def test_stage_requires_evidence_and_advances_one_step(self):
        state = {"current_stage": "retention_quiz"}
        with self.assertRaises(ValueError): advance(state, {})
        self.assertEqual(advance(state, {"score": 60}), "prerequisite_diagnostic")

    def test_prerequisite_diagnostic_is_ungraded_and_skippable(self):
        state = {"current_stage": "prerequisite_diagnostic", "assessment_scores": {}}
        with self.assertRaises(ValueError): advance(state, {})
        self.assertEqual(advance(state, {"skipped": True}), "guided_study")
        state["current_stage"] = "prerequisite_diagnostic"
        self.assertEqual(advance(state, {"diagnostic_completed": True, "score": 0, "knowledge_gaps": ["shape"]}), "guided_study")
        self.assertEqual(state["assessment_scores"], {})

    def test_exam_waits_for_explicit_readiness(self):
        state = {"current_day": 1, "current_stage": "guided_study"}
        with self.assertRaises(ValueError): start_exam(state, True)
        state["current_stage"] = "hardware_challenge"
        self.assertEqual(advance(state, {"work_summary": "completed architecture mapping"}), "awaiting_exam")
        with self.assertRaises(ValueError): start_exam(state, False)
        with self.assertRaises(ValueError): advance(state, {"exam_complete": True, "scores": {"conceptual": 20}})
        self.assertEqual(state["current_stage"], "awaiting_exam")
        start_exam(state, True)
        self.assertEqual(state["current_stage"], "closed_book_exam")

    def test_retention_schedule(self):
        self.assertEqual(retention_dates("2026-01-01"), ["2026-01-02", "2026-01-04", "2026-01-08", "2026-01-16", "2026-01-31"])

    def test_progress_calculation(self):
        self.assertEqual(progress({"completed_days": [1, 2, 2]})["percent"], 13)

    def test_completion_requires_completion_stage_and_passing_evidence(self):
        state = {"current_day": 1, "current_stage": "final_evaluation", "completed_days": [], "days": {}}
        with self.assertRaises(ValueError): complete_day(state, BASE)
        state["current_stage"] = "completion"
        complete_day(state, BASE)
        self.assertEqual(state["completed_days"], [1])
        self.assertEqual(state["current_day"], 2)
        self.assertEqual(state["current_stage"], "not_started")

    def test_attempt_history_preserves_first_and_latest(self):
        state = {}
        failed = {**BASE, "scores": {**BASE["scores"], "conceptual": 10},
                  "closed_book_exam": {"completed": True, "closed_book": True,
                                       "scores": {"conceptual": 10, "mathematical": 16}}}
        record_attempt(state, 1, failed)
        record_attempt(state, 1, BASE)
        self.assertEqual(state["attempt_counts"]["1"], 2)
        self.assertLess(state["first_attempt_scores"]["1"]["overall"], 80)
        self.assertEqual(state["latest_attempt_scores"]["1"]["overall"], 80)
        self.assertEqual(len(state["examination_attempts"]), 2)

    def test_retention_reviews_and_revision_flag(self):
        state = {"retention_queue": [], "topics_for_revision": []}
        enqueue_retention(state, "matrix shape", "2026-01-01")
        self.assertEqual(len(state["retention_queue"]), 5)
        record_retention_result(state, "matrix shape", "2026-01-02", 60)
        self.assertEqual(state["topics_for_revision"], ["matrix shape"])

    def test_completed_day_requires_pass_gates(self):
        state = {"current_day": 2, "current_stage": "guided_study", "completed_days": [1],
                 "days": {"1": {"status": "completed", "final_assessment": BASE}},
                 "retention_queue": [], "cumulative_exams": {}}
        validate_state(state)
        state["days"]["1"]["final_assessment"] = {**BASE, "mandatory_tests_passed": False}
        with self.assertRaises(ValueError): validate_state(state)

if __name__ == "__main__": unittest.main()
