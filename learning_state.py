"""Validated, lightweight learning-state and assessment helpers."""
from __future__ import annotations

from datetime import date, timedelta
from typing import Any

CATEGORIES = {
    "conceptual": 20,
    "mathematical": 20,
    "implementation": 25,
    "hardware": 20,
    "viva": 10,
    "documentation": 5,
}
STAGES = [
    "daily_guide", "retention_quiz", "prerequisite_diagnostic", "guided_study",
    "mathematical_practice", "implementation_lab", "hardware_challenge",
    "awaiting_exam", "closed_book_exam", "technical_viva", "final_evaluation",
    "remediation", "completion",
]


def retention_dates(assessed_on: str) -> list[str]:
    start = date.fromisoformat(assessed_on)
    return [(start + timedelta(days=n)).isoformat() for n in (1, 3, 7, 15, 30)]


def calculate_grade(scores: dict[str, int], applicable: list[str] | None = None) -> dict[str, Any]:
    """Scale applicable categories to 100; unlisted categories are inapplicable."""
    applicable = list(CATEGORIES) if applicable is None else applicable
    if not applicable or set(applicable) - CATEGORIES.keys():
        raise ValueError("Applicable categories must be a non-empty subset of rubric categories")
    if set(scores) != set(applicable):
        raise ValueError("Provide exactly one score for every applicable category")
    if any(type(v) is not int or not 0 <= v <= CATEGORIES[k] for k, v in scores.items()):
        raise ValueError("Category scores must be integers within their category maximum")
    raw = sum(scores.values())
    max_points = sum(CATEGORIES[k] for k in applicable)
    exact_percent = raw * 100 / max_points
    overall = round(exact_percent, 1)
    grade = "S" if exact_percent >= 95 else "A+" if exact_percent >= 90 else "A" if exact_percent >= 85 else "B" if exact_percent >= 80 else "C" if exact_percent >= 70 else "D" if exact_percent >= 60 else "F"
    category_pass = all(scores[k] * 100 >= 70 * CATEGORIES[k] for k in applicable)
    return {"raw_points": raw, "max_points": max_points, "overall": overall, "grade": grade, "category_pass": category_pass}


def day_passes(assessment: dict[str, Any]) -> bool:
    result = calculate_grade(assessment["scores"], assessment.get("applicable", list(CATEGORIES)))
    raw = sum(assessment["scores"].values())
    maximum = sum(CATEGORIES[k] for k in assessment.get("applicable", list(CATEGORIES)))
    exam = assessment.get("closed_book_exam", {})
    exam_passes = False
    if exam.get("completed") is True and exam.get("closed_book") is True:
        exam_result = calculate_grade(exam.get("scores", {}), ["conceptual", "mathematical"])
        exam_passes = exam_result["overall"] >= 70 and exam_result["category_pass"]
    return (raw * 100 >= 80 * maximum and result["category_pass"] and exam_passes
            and assessment.get("mandatory_tests_passed") is True
            and assessment.get("viva_completed") is True
            and assessment.get("critical_misconceptions", []) == [])



def start_day(state: dict[str, Any], day: int) -> None:
    if type(day) is not int or day != state.get("current_day"):
        raise ValueError("Only the next current curriculum day can be started")
    if state.get("current_stage") not in ("not_started", "completion"):
        raise ValueError("An active learning day is already in progress")
    if day in state.get("completed_days", []):
        raise ValueError("This day is already complete")
    state["current_stage"] = "daily_guide"
    state["current_activity"] = f"Day {day}: present the complete study checklist first"



def resume_stage(state: dict[str, Any]) -> dict[str, Any]:
    """Return persisted activity without resetting stage or evidence."""
    stage = state.get("current_stage")
    if stage != "not_started" and stage not in STAGES:
        raise ValueError("Cannot resume unknown workflow stage")
    return {"current_day": state["current_day"], "current_stage": stage,
            "current_activity": state.get("current_activity", "")}



def start_exam(state: dict[str, Any], readiness_confirmed: bool) -> None:
    """Open the closed-book exam only after explicit learner readiness."""
    if state.get("current_stage") != "awaiting_exam":
        raise ValueError("Study and practice stages are not complete")
    if readiness_confirmed is not True:
        raise ValueError("Learner must explicitly confirm study and practice are finished")
    state["current_stage"] = "closed_book_exam"
    state["current_activity"] = f"Day {state['current_day']}: closed-book examination"


def advance(state: dict[str, Any], evidence: dict[str, Any]) -> str:
    """Advance exactly one stage after evidence for the current activity is supplied."""
    current = state.get("current_stage")
    if current not in STAGES[:-1]:
        raise ValueError("No active stage to advance")
    if current == "awaiting_exam":
        raise ValueError("Wait for explicit study/practice completion, then use start_exam")
    requirements = {
        "daily_guide": lambda e: e.get("guide_presented") is True,
        "retention_quiz": lambda e: e.get("not_applicable") is True or (type(e.get("score")) is int and 0 <= e["score"] <= 100),
        "prerequisite_diagnostic": lambda e: e.get("skipped") is True or e.get("diagnostic_completed") is True,
        "guided_study": lambda e: bool(e.get("resources_completed")),
        "mathematical_practice": lambda e: bool(e.get("work_summary") or e.get("work_path")),
        "implementation_lab": lambda e: bool(e.get("submission_path")) and e.get("tests_passed") is True,
        "hardware_challenge": lambda e: bool(e.get("work_summary") or e.get("work_path")),
        "closed_book_exam": lambda e: e.get("exam_complete") is True and bool(e.get("scores")),
        "technical_viva": lambda e: e.get("viva_completed") is True and type(e.get("score")) is int,
        "final_evaluation": lambda e: "assessment" in e,
        "remediation": lambda e: bool(e.get("corrective_work")) and "assessment" in e,
    }
    if not requirements[current](evidence):
        raise ValueError(f"Insufficient evidence to complete stage: {current}")
    if current == "hardware_challenge":
        state["current_stage"] = "awaiting_exam"
        return state["current_stage"]
    if current == "final_evaluation" and not day_passes(evidence["assessment"]):
        state["current_stage"] = "remediation"
        return state["current_stage"]
    if current == "remediation":
        if not day_passes(evidence["assessment"]):
            raise ValueError("Reassessment did not meet completion gates")
        state["current_stage"] = "completion"
        return state["current_stage"]
    state["current_stage"] = STAGES[STAGES.index(current) + 1]
    return state["current_stage"]


def progress(state: dict[str, Any]) -> dict[str, int]:
    completed = len(set(state.get("completed_days", [])))
    return {"completed_days": completed, "total_days": 15, "percent": round(completed * 100 / 15)}


def validate_state(state: dict[str, Any]) -> None:
    required = {"current_day", "current_stage", "completed_days", "days", "retention_queue", "cumulative_exams"}
    missing = required - state.keys()
    if missing:
        raise ValueError(f"Missing state fields: {sorted(missing)}")
    if type(state["current_day"]) is not int or not 1 <= state["current_day"] <= 15:
        raise ValueError("current_day must be an integer from 1 to 15")
    if state["current_stage"] != "not_started" and state["current_stage"] not in STAGES:
        raise ValueError("Unknown workflow stage")
    if any(type(d) is not int or not 1 <= d <= 15 for d in state["completed_days"]):
        raise ValueError("completed_days contains an invalid day")
    if len(state["completed_days"]) != len(set(state["completed_days"])):
        raise ValueError("completed_days must not contain duplicates")
    for day, record in state["days"].items():
        if record.get("status") == "completed" and not day_passes(record["final_assessment"]):
            raise ValueError(f"Day {day} is marked completed without passing gates")
        if record.get("status") == "completed" and int(day) not in state["completed_days"]:
            raise ValueError(f"Day {day} status is missing from completed_days")


def record_attempt(state: dict[str, Any], day: int, assessment: dict[str, Any]) -> None:
    """Append immutable score evidence and maintain first/latest summaries."""
    result = calculate_grade(assessment["scores"], assessment.get("applicable", list(CATEGORIES)))
    attempt = {"day": day, "type": assessment.get("type", "daily assessment"),
               "date": assessment.get("date"), "scores": assessment["scores"],
               "overall": result["overall"], "grade": result["grade"],
               "mandatory_tests_passed": assessment.get("mandatory_tests_passed") is True,
               "viva_completed": assessment.get("viva_completed") is True,
               "critical_misconceptions": assessment.get("critical_misconceptions", [])}
    state.setdefault("examination_attempts", []).append(attempt)
    key = str(day)
    state.setdefault("first_attempt_scores", {}).setdefault(key, result)
    state.setdefault("latest_attempt_scores", {})[key] = result
    state.setdefault("attempt_counts", {})[key] = state.setdefault("attempt_counts", {}).get(key, 0) + 1


def complete_day(state: dict[str, Any], assessment: dict[str, Any]) -> None:
    """Mark a day complete only from completion stage and passing evidence."""
    if state.get("current_stage") != "completion":
        raise ValueError("Day cannot complete before the workflow reaches completion")
    if not day_passes(assessment):
        raise ValueError("Day has not met assessment, test, viva and misconception gates")
    day = state["current_day"]
    if day in state.get("completed_days", []):
        raise ValueError("Day is already recorded as completed")
    state.setdefault("completed_days", []).append(day)
    state.setdefault("days", {})[str(day)] = {"status": "completed", "final_assessment": assessment}
    if day < 15:
        state["current_day"] = day + 1
        state["current_stage"] = "not_started"
        state["current_activity"] = "Waiting for explicit start/resume"
    state["recommended_next_activity"] = "Start cumulative review or next day when ready"


def enqueue_retention(state: dict[str, Any], concept: str, assessed_on: str) -> None:
    for due in retention_dates(assessed_on):
        state.setdefault("retention_queue", []).append({"concept": concept, "due_date": due, "score": None})


def record_retention_result(state: dict[str, Any], concept: str, due_date: str, score: int) -> None:
    if type(score) is not int or not 0 <= score <= 100:
        raise ValueError("Retention score must be an integer from 0 to 100")
    matches = [r for r in state.get("retention_queue", []) if r.get("concept") == concept and r.get("due_date") == due_date]
    if not matches:
        raise ValueError("No matching scheduled retention review")
    matches[0]["score"] = score
    if score < 70:
        state.setdefault("topics_for_revision", []).append(concept)
