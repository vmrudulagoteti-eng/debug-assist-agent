import os, json, tempfile, time
from app.config import FEEDBACK_PATH, LOG

def load_feedback():
    if not os.path.exists(FEEDBACK_PATH):
        return []
    try:
        with open(FEEDBACK_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        LOG.warning("Error reading feedback.json: %s", e)
        return []

def write_feedback_atomic(feedback):
    dirpath = os.path.dirname(FEEDBACK_PATH) or "."
    fd, tmp = tempfile.mkstemp(dir=dirpath, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(feedback, f, indent=2)
    os.replace(tmp, FEEDBACK_PATH)

def upsert_feedback_entry(fp, original, corrected):
    feedback = load_feedback()
    now = time.time()
    for f in feedback:
        if f.get("fingerprint") == fp:
            f.update({"original_log": original, "corrected_solution": corrected, "timestamp": now})
            write_feedback_atomic(feedback)
            return
    feedback.append({
        "fingerprint": fp,
        "original_log": original,
        "corrected_solution": corrected,
        "timestamp": now
    })
    write_feedback_atomic(feedback)
