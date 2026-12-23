"""PostToolUse hook: run verify.py after edits that can affect the checks.

Advisory only. Always exits 0, never blocks, never raises on bad input.
Stdlib only. Run `python .claude/hooks/verify_after_edit.py --selftest` to test.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CMD = ["uv", "run", "--no-project", "--python", "3.12",
       "--with-requirements", "requirements.txt", "python", "verify.py"]


def relevant(file_path):
    """True if the path is in a NN-*/ folder, root README.md, dashboard/ or portfolio/."""
    try:
        p = Path(file_path)
        rel = (p if not p.is_absolute() else p.resolve()).relative_to(ROOT) if p.is_absolute() else p
    except (ValueError, OSError, TypeError):
        return False
    parts = rel.parts
    if not parts:
        return False
    return bool(re.match(r"\d\d-", parts[0]) and len(parts) > 1) or parts == ("README.md",) \
        or (parts[0] in ("dashboard", "portfolio") and len(parts) > 1)


def run_verify():
    try:
        r = subprocess.run(CMD, cwd=ROOT, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return "verify.py: timed out after 120 s (advisory)"
    except Exception as e:  # uv missing, permission error, etc.
        return f"verify.py: could not run ({type(e).__name__}) (advisory)"
    lines = [l for l in (r.stdout + "\n" + r.stderr).splitlines() if l.strip()]
    if r.returncode == 0:
        return "verify.py: PASS - " + (lines[-1] if lines else "ok")
    return "verify.py: FAIL - " + (lines[-1] if lines else f"exit {r.returncode}")


def handle(raw):
    """Return the message to print, or None."""
    try:
        data = json.loads(raw)
        path = data["tool_input"]["file_path"]
        if not isinstance(path, str) or not path:
            return None
    except (ValueError, KeyError, TypeError):
        return None
    return run_verify() if relevant(path) else None


def selftest():
    assert handle("{not json") is None
    assert handle("") is None
    assert handle("[]") is None
    assert handle('{"tool_input": {}}') is None
    assert handle(json.dumps({"tool_input": {"file_path": "C:/elsewhere/notes.txt"}})) is None
    assert handle(json.dumps({"tool_input": {"file_path": str(ROOT / "CLAUDE.md")}})) is None
    assert handle(json.dumps({"tool_input": {"file_path": "unrelated-folder"}})) is None
    assert relevant(str(ROOT / "04-starbucks-video-creative-performance-analysis" / "CASE_STUDY.md"))
    assert relevant(str(ROOT / "README.md"))
    assert relevant(str(ROOT / "portfolio" / "core.py"))
    assert relevant(str(ROOT / "dashboard" / "export.py"))
    assert not relevant(str(ROOT / "unrelated-folder" / "CASE_STUDY.md"))
    print("selftest ok: non-matching paths and malformed JSON handled; matching paths detected")


if __name__ == "__main__":
    try:
        if "--selftest" in sys.argv:
            selftest()
        else:
            msg = handle(sys.stdin.read())
            if msg:
                print(json.dumps({"systemMessage": msg}))  # plain stdout only shows in transcript view
    except Exception as e:
        print(json.dumps({"systemMessage": f"verify_after_edit hook: ignored error ({type(e).__name__})"}))
    sys.exit(0)
