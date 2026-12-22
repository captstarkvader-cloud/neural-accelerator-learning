"""Build an answer-free Pages snapshot and local copies of existing study guides."""
import json
import shutil
from pathlib import Path
from learning_state import validate_state

root = Path.cwd()
site = root / "site"
state = json.loads((root / "LEARNING_STATE.json").read_text())
validate_state(state)
# Explicit allowlist: no transcripts, submissions, notes, answers or exam questions.
public = {
    "current_day": state["current_day"], "current_stage": state["current_stage"],
    "completed_days": state["completed_days"],
    "completed_projects": state.get("completed_projects", []),
    "days": {k: {"status": v.get("status")} for k, v in state["days"].items()},
    "examination_attempts": [{key: a[key] for key in ("day", "type", "grade", "overall", "scores", "date") if key in a}
                             for a in state.get("examination_attempts", [])],
    "retention_queue": [{key: q[key] for key in ("concept", "due_date", "score") if key in q}
                        for q in state.get("retention_queue", [])],
    "cumulative_exams": state["cumulative_exams"],
}
(site / "data.json").write_text(json.dumps(public, indent=2) + "\n")
content = site / "content"
if content.exists():
    shutil.rmtree(content)
content.mkdir()
for name in ("MASTER.md", "PROGRESS.md", "READING_LIST.md", "VIDEOS.md", "GLOSSARY.md", "AGENTS.md"):
    shutil.copy2(root / name, content / name)
for folder in ("topics", "projects", "architectures", "library"):
    shutil.copytree(root / folder, content / folder, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
