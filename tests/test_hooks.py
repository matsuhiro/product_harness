#!/usr/bin/env python3
"""Tests of the harness hooks: which checkout they examine, and what the guard refuses.

scripts/verify runs this file (harness/app-checks.txt). It writes only into a temporary folder.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = "---\nid: w\ntitle: {}\nkind: chore\nstatus: review\nsize: small\n---\n"


def clean_env(**more):
    """Without GIT_DIR and similar variables: with them, git changes the real repository, not the test one."""
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "HARNESS_"))}
    return {**env, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", **more}


def git(folder, *args):
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=folder,
                          env=clean_env(), check=True, capture_output=True, text=True).stdout


def repository(folder):
    for name in ("work", "retros"):
        (folder / "harness" / name).mkdir(parents=True)
        (folder / "harness" / name / "_keep").touch()
    shutil.copytree(ROOT / "harness" / "hooks", folder / "harness" / "hooks",
                    ignore=shutil.ignore_patterns("__pycache__"))
    (folder / "harness" / "guard-patterns.txt").write_text("only-main => main\n")
    (folder / "harness" / "work" / "w.md").write_text(WORK.format("item of main"))
    (folder / "scripts").mkdir()
    (folder / "scripts" / "verify").write_text("#!/bin/sh\nexit 0\n")
    (folder / "scripts" / "verify").chmod(0o755)
    (folder / ".gitignore").write_text("harness/events.jsonl\n")
    git(folder, "init", "-q")
    git(folder, "add", "-A")
    git(folder, "commit", "-qm", "start")
    return folder


class Hooks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.base = Path(temp.name).resolve()
        cls.main = repository(cls.base / "main")
        cls.other = repository(cls.base / "other")
        (cls.other / "harness" / "guard-patterns.txt").write_text("# no patterns\n")
        cls.tree = cls.main / ".claude" / "worktrees" / "tree"
        git(cls.main, "worktree", "add", "-q", str(cls.tree))
        (cls.tree / "sub").mkdir()
        (cls.tree / "harness" / "guard-patterns.txt").write_text("only-tree => tree\n")
        (cls.tree / "harness" / "work" / "w.md").write_text(WORK.format("item of the worktree"))
        (cls.tree / "harness" / "fast-checks.txt").write_text("*.note => sh -c 'echo NOTE; exit 1' {file}\n")
        (cls.tree / "a.note").touch()
        (cls.tree / "scripts" / "verify").write_text("#!/bin/sh\necho BROKEN\nexit 1\n")
        cls.other_tree = cls.base / "other-tree"  # a linked worktree with patterns, but of a different repository
        git(cls.other, "worktree", "add", "-q", str(cls.other_tree))
        (cls.other_tree / "harness" / "guard-patterns.txt").write_text("only-tree => other\n")
        cls.empty = cls.base / "empty"
        git(cls.main, "worktree", "add", "-q", str(cls.empty))
        (cls.empty / "harness" / "guard-patterns.txt").write_text("# no patterns\n")
        cls.bare = cls.base / "bare"
        git(cls.main, "worktree", "add", "-q", str(cls.bare))
        (cls.bare / "harness" / "guard-patterns.txt").unlink()

    def hook(self, name, cwd, project=None, env=None, **data):
        if cwd:
            data["cwd"] = str(cwd)
        env = clean_env(CLAUDE_PROJECT_DIR=str(project or self.main), **(env or {}))
        res = subprocess.run([sys.executable, str(self.main / "harness" / "hooks" / name)], input=json.dumps(data),
                             text=True, capture_output=True, env=env, cwd=self.base, timeout=60)
        return res.returncode, res.stdout + res.stderr

    def refused(self, command, cwd, project=None, env=None):
        code, text = self.hook("guard_bash.py", cwd, project, env, tool_name="Bash", tool_input={"command": command})
        self.assertIn(code, (0, 2), text)
        return code == 2

    def test_guard_uses_the_worktree(self):
        for folder in (self.tree, self.tree / "sub"):
            with self.subTest(folder=folder):
                self.assertTrue(self.refused("only-tree", folder))
                self.assertFalse(self.refused("only-main", folder))

    def test_guard_keeps_the_project_patterns_elsewhere(self):
        for folder in (self.main, self.main / "scripts", self.other, self.other_tree, self.empty, self.bare, Path("/"), self.base / "missing", None):
            with self.subTest(folder=folder):
                self.assertTrue(self.refused("only-main", folder))
                self.assertFalse(self.refused("only-tree", folder))

    def test_session_of_a_worktree_stays_there_in_the_main_checkout(self):
        self.assertTrue(self.refused("only-tree", self.main, self.tree))
        self.assertEqual(self.hook("stop_gate.py", self.main, self.tree)[0], 2)

    def test_git_variables_do_not_remove_the_protection(self):
        for folder in (self.main / ".git", self.main / ".git" / "worktrees" / "tree"):
            with self.subTest(folder=folder):
                self.assertTrue(self.refused("only-main", self.other, env={"GIT_DIR": str(folder)}))
        # The main checkout has no changes. With these variables, git would not see the changes of the worktree.
        env = {"GIT_DIR": str(self.main / ".git"), "GIT_WORK_TREE": str(self.main)}
        self.assertEqual(self.hook("stop_gate.py", self.tree, env=env)[0], 2)

    def test_slow_git_does_not_use_the_time_of_the_guard(self):
        slow = self.base / "slow"
        slow.mkdir()
        (slow / "git").write_text("#!/bin/sh\nexec sleep 20\n")
        (slow / "git").chmod(0o755)
        start = time.monotonic()
        self.assertTrue(self.refused("only-main", self.tree, env={"PATH": f"{slow}:{os.environ['PATH']}"}))
        self.assertLess(time.monotonic() - start, 8)

    def test_these_tests_do_not_change_the_repository_of_git_variables(self):
        victim = repository(self.base / "victim")
        before = git(victim, "rev-parse", "HEAD"), git(victim, "status", "--porcelain"), git(victim, "config", "--list", "--local")
        os.environ["GIT_DIR"] = str(victim / ".git")
        self.addCleanup(os.environ.pop, "GIT_DIR", None)
        repository(self.base / "fixture")
        self.assertTrue((self.base / "fixture" / ".git").is_dir())
        del os.environ["GIT_DIR"]
        self.assertEqual(before, (git(victim, "rev-parse", "HEAD"), git(victim, "status", "--porcelain"),
                                  git(victim, "config", "--list", "--local")))

    def test_stop_examines_the_worktree(self):
        code, text = self.hook("stop_gate.py", self.tree)
        self.assertEqual(code, 2)
        self.assertIn("BROKEN", text)
        self.assertEqual(self.hook("stop_gate.py", self.main)[0], 0)

    def test_harness_check_examines_the_worktree(self):
        """scripts/harness-check reads CLAUDE_PROJECT_DIR, so the hooks must give it the worktree."""
        show = "#!/bin/sh\necho \"PROJECT=$CLAUDE_PROJECT_DIR\"\nexit 1\n"
        verify, before = self.tree / "scripts" / "verify", (self.tree / "scripts" / "verify").read_text()
        verify.write_text(show)
        self.addCleanup(verify.write_text, before)
        self.assertIn(f"PROJECT={self.tree}\n", self.hook("stop_gate.py", self.tree)[1])
        check = self.tree / "scripts" / "harness-check"
        check.write_text("import os\nprint('PROJECT=' + os.environ['CLAUDE_PROJECT_DIR'])\n")
        self.addCleanup(check.unlink)
        self.assertIn(f"PROJECT={self.tree}\n", self.hook("session_start.py", self.tree)[1])

    def test_start_shows_the_work_of_the_worktree(self):
        self.assertIn("item of the worktree", self.hook("session_start.py", self.tree)[1])
        self.assertIn("item of main", self.hook("session_start.py", self.main)[1])

    def test_correction_goes_to_the_worktree(self):
        self.hook("capture_correction.py", self.tree, prompt="違う")
        self.assertTrue((self.tree / "harness" / "events.jsonl").is_file())
        self.assertFalse((self.main / "harness" / "events.jsonl").exists())

    def test_fast_check_uses_the_checkout_of_the_file(self):
        for cwd in (self.tree, self.main):
            with self.subTest(cwd=cwd):
                code, text = self.hook("fast_check.py", cwd, tool_input={"file_path": str(self.tree / "a.note")})
                self.assertEqual(code, 2)
                self.assertIn("NOTE", text)
        wrong = self.main / "harness" / "work" / "wrong.md"
        wrong.write_text("no frontmatter\n")
        self.addCleanup(wrong.unlink)
        self.assertEqual(self.hook("fast_check.py", self.tree, tool_input={"file_path": str(wrong)})[0], 2)

    def test_deletion_patterns(self):
        """The real patterns. A command on a different line is a different command."""
        refused = ("rm -rf /", 'rm -rf "$HOME"', "rm -r ~/", "rm -rf build $HOME", 'rm -rf \\\n  "$HOME"',
                   "cd x && rm --recursive /", "echo a\nrm -rf /\n", 'rm -rf "${HOME}"', "rm -fr /*", "sudo rm -Rf ~",
                   "rm \\\n -rf \\\n /", "rm -rf build\nrm -rf /", "git push --force", "git reset --hard", "git clean -fd",
                   # A quote before or after the folder does not hide it.
                   """bash -c 'rm -rf "$HOME"'""", "sh -c 'rm -rf /'", 'zsh -c "rm -rf ~"', "rm -rf '/'",
                   r'bash -c "rm -rf \"$HOME\""', 'rm -rf "$HOME"/', 'rm -rf "$HOME"/*', "eval 'rm -rf ${HOME}/*'",
                   "rm -rf ~\\\n  build",
                   # A subshell or a redirection ends the folder.
                   "(rm -rf /)", "x=$(rm -rf ~)", "`rm -rf ~`", 'rm -rf "$HOME">/dev/null', "rm -rf /<in",
                   "(bash -c 'rm -rf /')",
                   # A line break in a quoted argument does not end the command.
                   'rm -rf "a\nb" /', "rm -rf 'x\ny' ~", 'rm -rf "$(\n pwd\n)/build" ~', 'rm -rf "a;b" /',
                   'rm -rf --x="a\nb" /', """bash -c 'rm -rf "a\nb" /'""",
                   # Quotes in a "$(...)" do not end the argument.
                   'rm -rf "$(cd "$D" && pwd)/build" ~', 'rm -rf "$(cd "$(dirname "$0")" && pwd)/build" ~',
                   'rm -rf "$(dirname "$X" | head -1)" ~', 'rm -rf "$(\n dirname "$X"\n)" ~')
        permitted = ('rm -rf -- "$WORK"\ncp a "$HOME"', 'rm -rf "build"\ncp "a" ~', "rm -rf 'a\nb'\nls /", "rm -rf build\nls /", "rm -f a", "rm -rf build", "git status",
                     "bash -c 'rm -rf build'", 'rm -rf "$HOME/dev/build"', "rm -rf '/tmp/a b'", 'rm -rf "$HOME"/dev/build',
                     "rm -rf ~/dev/build", 'rm -rf "$WORK"/*', """bash -c 'rm -rf "$WORK"' && ls '/'""",
                     "rm -rf ~/\\\ndev/build", "rm -rf ~/\\ foo",
                     "(rm -rf build)", "x=$(rm -rf ~/dev/build)", "`rm -rf build`", "rm -rf build >/dev/null 2>&1",
                     'rm -rf "$HOME/dev/build">/dev/null', "rm -rf build > ~/log",
                     # The quote that ends a string around the command does not start an argument.
                     "trap 'rm -rf \"$T\"' EXIT\nawk '{print $1 / 2}' f", "trap 'rm -r $T' EXIT\npython3 -c 'print(6 / 2)'",
                     "trap \"rm -rf '$T'\" EXIT\necho 'a / b'", "git commit -m 'Explain rm -r build'\necho 'yes / no'",
                     'echo "rm -r build"\necho "a / b"', "echo rm -r isn't here\necho 'a / b'",
                     'x="$(rm -rf "$T")"\necho "a / b"', 'rm -rf "$(cd "$D" && pwd)/build"\necho "a / b"')
        for command in refused:
            with self.subTest(command=command):
                self.assertTrue(self.refused(command, ROOT, ROOT))
        for command in permitted:
            with self.subTest(command=command):
                self.assertFalse(self.refused(command, ROOT, ROOT))


if __name__ == "__main__":
    unittest.main()
