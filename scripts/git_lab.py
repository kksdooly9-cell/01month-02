"""실제 Git을 사용하는 격리 재현 실습. 기존 작업 트리/원격을 변경하지 않는다."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

def run(root, *args, expected=0):
    print("$ git " + " ".join(args), flush=True)
    result = subprocess.run(["git", *args], cwd=root, text=True,
                            encoding="utf-8", errors="replace",
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            env={**os.environ, "GIT_TERMINAL_PROMPT": "0",
                                 "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull})
    print(result.stdout, end="")
    print(f"[exit={result.returncode}]")
    if result.returncode != expected:
        raise RuntimeError(f"expected {expected}, got {result.returncode}")
    return result.stdout

def write(root, text):
    (root / "settings.txt").write_text(text, encoding="utf-8")

def commit(root, message):
    run(root, "add", "settings.txt")
    run(root, "commit", "-m", message)

def main():
    print("격리 실습: 로컬 임시 저장소. 실제 팀원 GitHub 활동이 아님.")
    with TemporaryDirectory(prefix="mission2-2-git-lab-") as directory:
        root = Path(directory) / "work"
        root.mkdir()
        remote = Path(directory) / "remote.git"
        run(Path(directory), "init", "--bare", str(remote))
        run(root, "init", "-b", "main")
        run(root, "config", "user.name", "Mission Lab Automation")
        run(root, "config", "user.email", "lab@example.invalid")
        run(root, "config", "commit.gpgsign", "false")
        run(root, "config", "core.autocrlf", "false")
        base = "BANNER=team\n"
        boundary = "# line 1\n# line 2\n# line 3\n# line 4\n# line 5\n# line 6\n# line 7\n"
        guide = "GUIDE=enter command\n"
        write(root, base + boundary + guide)
        commit(root, "feat: initialize shared settings")
        run(root, "branch", "feature/lab-banner")
        run(root, "branch", "feature/lab-guide")
        run(root, "switch", "feature/lab-banner")
        write(root, "BANNER=friends python\n" + boundary + guide)
        commit(root, "feat: propose banner text")
        run(root, "switch", "feature/lab-guide")
        write(root, base + boundary + "GUIDE=use help\n")
        commit(root, "docs: propose help text")
        run(root, "switch", "main")
        write(root, "BANNER=team utilities\n" + boundary + "GUIDE=provide arguments\n")
        commit(root, "feat: refine common display text")

        print("\n=== Conflict #1: same file, same hunk (banner) ===")
        run(root, "switch", "feature/lab-banner")
        run(root, "merge", "main", expected=1)
        run(root, "status", "--short")
        conflict = (root / "settings.txt").read_text(encoding="utf-8")
        print(conflict)
        assert "<<<<<<<" in conflict and "=======" in conflict and ">>>>>>>" in conflict
        merged_banner = "BANNER=friends team utilities\n"
        write(root, merged_banner + boundary + "GUIDE=provide arguments\n")
        commit(root, "fix: resolve banner conflict preserving both intents")
        run(root, "switch", "main")
        run(root, "merge", "--no-ff", "feature/lab-banner", "-m", "merge: integrate banner resolution")

        print("\n=== Conflict #2: same file, same hunk (guide) ===")
        run(root, "switch", "feature/lab-guide")
        run(root, "merge", "main", expected=1)
        run(root, "status", "--short")
        conflict = (root / "settings.txt").read_text(encoding="utf-8")
        print(conflict)
        assert "<<<<<<<" in conflict and "=======" in conflict and ">>>>>>>" in conflict
        resolved = merged_banner + boundary + "GUIDE=use help and provide arguments\n"
        write(root, resolved)
        commit(root, "fix: resolve guide conflict preserving both intents")
        run(root, "switch", "main")
        run(root, "merge", "--no-ff", "feature/lab-guide", "-m", "merge: integrate guide resolution")
        assert (root / "settings.txt").read_text(encoding="utf-8") == resolved

        print("\n=== Troubleshooting: amend (unpublished) ===")
        run(root, "switch", "-c", "feature/lab-troubleshooting")
        write(root, resolved + "NOTE=draft\n")
        commit(root, "docs: add exercise note")
        before = run(root, "rev-parse", "HEAD").strip()
        run(root, "commit", "--amend", "-m", "docs: clarify exercise note for amend demonstration")
        after = run(root, "rev-parse", "HEAD").strip()
        assert before != after

        print("\n=== Troubleshooting: reset --soft (unpublished) ===")
        write(root, resolved + "NOTE=draft\nREVIEW=pending\n")
        commit(root, "docs: add temporary review note")
        run(root, "reset", "--soft", "HEAD~1")
        status = run(root, "status", "--short")
        assert status.startswith("M ")
        commit(root, "docs: preserve staged review note")

        print("\n=== Troubleshooting: revert (pushed to local bare remote) ===")
        run(root, "remote", "add", "origin", str(remote))
        run(root, "push", "-u", "origin", "feature/lab-troubleshooting")
        latest = run(root, "rev-parse", "HEAD").strip()
        run(root, "revert", "--no-edit", latest)
        run(root, "push", "origin", "feature/lab-troubleshooting")
        assert (root / "settings.txt").read_text(encoding="utf-8") == resolved + "NOTE=draft\n"

        print("\n=== Troubleshooting: stash and stash pop ===")
        pending = resolved + "NOTE=draft\nLOCAL=not committed\n"
        write(root, pending)
        run(root, "stash", "push", "-m", "draft: hold uncommitted changes")
        run(root, "stash", "list")
        assert run(root, "status", "--short").strip() == ""
        run(root, "switch", "main")
        run(root, "switch", "feature/lab-troubleshooting")
        run(root, "stash", "pop")
        assert (root / "settings.txt").read_text(encoding="utf-8") == pending
        run(root, "status", "--short")
        run(root, "restore", "settings.txt")
        print("\n=== Actual isolated Git history ===")
        run(root, "log", "--oneline", "--graph", "--all")
        print("PASS: 2 conflicts, amend, reset --soft, revert, stash/pop.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
