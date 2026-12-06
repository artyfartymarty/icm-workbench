"""Tests for workbench.py. Run from the skill folder: python -m unittest discover -s scripts -v"""
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import workbench as wb  # noqa: E402

HAS_GIT = shutil.which("git") is not None


def set_field(path: Path, key: str, value: str) -> None:
    text = path.read_text(encoding="utf-8")
    path.write_text(re.sub(rf"^{key}:.*$", f"{key}: {value}", text, count=1, flags=re.M), encoding="utf-8")


def append(path: Path, text: str) -> None:
    path.write_text(path.read_text(encoding="utf-8") + text, encoding="utf-8")


def fill(path: Path) -> None:
    """Replace every {template prompt} the way a person filling the page would."""
    text = path.read_text(encoding="utf-8")
    path.write_text(re.sub(r"(?<!\{)\{[^{}\n]+\}(?!\})", "filled", text), encoding="utf-8")


class Bench(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "bench"
        wb.init(self.root, "Test bench")

    def tearDown(self):
        self.tmp.cleanup()

    def try_note(self, project="demo", part="model", slug="baseline", date="2026-01-10", verdict="worked"):
        if not (self.root / "projects" / project).exists():
            wb.new(self.root, "project", [project], area="forecasting")
        if not (self.root / "projects" / project / "parts" / part).exists():
            wb.new(self.root, "part", [project, part])
        path = wb.new(self.root, "try", [project, part, slug], date=date)[0]
        fill(path)
        set_field(path, "status", "done")
        set_field(path, "verdict", verdict)
        set_field(path, "description", "Does the change beat the baseline?")
        return path

    def topic(self, domain="forecasting", slug="backtests"):
        if not (self.root / "domains" / domain).exists():
            wb.new(self.root, "domain", [domain])
        path = wb.new(self.root, "topic", [domain, slug], kind="method")[0]
        fill(path)
        set_field(path, "description", "How to cut backtest folds.")
        return path

    def register(self, project="demo", slug="inputs"):
        """A filled register with one row."""
        if not (self.root / "projects" / project).exists():
            wb.new(self.root, "project", [project], area="forecasting")
        path = wb.new(self.root, "register", [project, slug])[0]
        fill(path)
        set_field(path, "description", "Every data input the project reads.")
        return path


class InitAndIndex(Bench):
    def test_fresh_workbench_passes_check(self):
        self.assertEqual(wb.check(self.root), [])

    def test_project_listed_under_its_area(self):
        wb.new(self.root, "project", ["demand-forecast"], area="forecasting")
        index = (self.root / "projects" / "_index.md").read_text(encoding="utf-8")
        self.assertIn("## forecasting", index)
        self.assertIn("[Demand forecast](demand-forecast/CONTEXT.md)", index)
        self.assertEqual(wb.check(self.root), [])

    def test_planned_try_shows_as_waiting(self):
        wb.new(self.root, "project", ["demo"], area="automation")
        wb.new(self.root, "part", ["demo", "intake"])
        wb.new(self.root, "try", ["demo", "intake", "split-workflow"], date="2026-02-01")
        index = (self.root / "projects" / "_index.md").read_text(encoding="utf-8")
        self.assertIn("Planned tries waiting for an OK", index)
        self.assertIn("demo/parts/intake/tries/2026-02-01-split-workflow.md", index)
        self.assertEqual(wb.check(self.root), [])

    def test_index_writes_only_what_changed(self):
        wb.new(self.root, "project", ["demo"], area="x")
        self.assertEqual(wb.build_indexes(self.root), [])

    def test_new_refuses_to_overwrite(self):
        wb.new(self.root, "project", ["demo"])
        with self.assertRaises(wb.WorkbenchError):
            wb.new(self.root, "project", ["demo"])

    def test_bad_slug_rejected(self):
        with self.assertRaises(wb.WorkbenchError):
            wb.new(self.root, "project", ["Demand Forecast"])

    def test_init_twice_keeps_notes(self):
        agents = self.root / "AGENTS.md"
        append(agents, "\nmy own line\n")
        wb.init(self.root, "Other title")
        self.assertIn("my own line", agents.read_text(encoding="utf-8"))


class Checks(Bench):
    def test_done_try_needs_verdict(self):
        path = self.try_note()
        set_field(path, "verdict", "")
        self.assertTrue(any("verdict" in p for p in wb.check(self.root)))

    def test_try_date_must_match_file_name(self):
        path = self.try_note()
        set_field(path, "date", "2026-03-03")
        self.assertTrue(any("should start with its date" in p for p in wb.check(self.root)))

    def test_finding_needs_a_try_link(self):
        topic = self.topic()
        append(topic, "\n- **finding**: fixed folds beat random splits.\n")
        self.assertTrue(any("finding needs a link" in p for p in wb.check(self.root)))

    def test_finding_with_try_link_passes(self):
        t = self.try_note()
        topic = self.topic()
        rel = Path("..", "..", t.relative_to(self.root)).as_posix()
        append(topic, f"\n- **finding**: fixed folds beat random splits. Evidence: [try]({rel})\n")
        self.assertEqual(wb.check(self.root), [])

    def test_best_practice_needs_two_projects(self):
        a = self.try_note(project="alpha")
        b = self.try_note(project="alpha", slug="second")
        topic = self.topic()
        links = " ".join(f"[t]({Path('..', '..', p.relative_to(self.root)).as_posix()})" for p in (a, b))
        append(topic, f"\n- **best practice**: cut folds at availability time.\n  Evidence: {links}\n")
        self.assertTrue(any("2+ projects, has 1" in p for p in wb.check(self.root)))

    def test_best_practice_from_two_projects_passes(self):
        a = self.try_note(project="alpha")
        b = self.try_note(project="beta")
        topic = self.topic()
        links = " ".join(f"[t]({Path('..', '..', p.relative_to(self.root)).as_posix()})" for p in (a, b))
        append(topic, f"\n- **best practice**: cut folds at availability time. Evidence: {links}\n")
        self.assertEqual(wb.check(self.root), [])

    def test_broken_link_reported(self):
        append(self.root / "AGENTS.md", "\nSee [missing](nowhere.md).\n")
        self.assertTrue(any("broken link: nowhere.md" in p for p in wb.check(self.root)))

    def test_links_in_code_and_comments_ignored(self):
        append(self.root / "AGENTS.md", "\n`[a](nowhere.md)`\n<!-- [b](gone.md) -->\n```\n[c](void.md)\n```\n")
        self.assertEqual(wb.check(self.root), [])

    def test_exports_must_stand_alone(self):
        (self.root / "exports" / "guide.md").write_text("# Guide\n\nSee [notes](../AGENTS.md).\n", encoding="utf-8")
        self.assertTrue(any("exports must stand alone" in p for p in wb.check(self.root)))

    def test_informs_must_name_a_topic(self):
        path = self.try_note()
        set_field(path, "informs", "[forecasting/nothing]")
        self.assertTrue(any("informs" in p for p in wb.check(self.root)))

    def test_part_can_be_dropped(self):
        wb.new(self.root, "project", ["demo"], area="x")
        part = wb.new(self.root, "part", ["demo", "intake"])[0]
        set_field(part, "status", "dropped")
        self.assertEqual(wb.check(self.root), [])

    def test_done_try_with_template_text_flagged(self):
        path = self.try_note()
        append(path, "\n{What this try should tell us.}\n")
        self.assertTrue(any("template text" in p for p in wb.check(self.root)))

    def test_planned_try_may_keep_template_text(self):
        wb.new(self.root, "project", ["demo"], area="x")
        wb.new(self.root, "part", ["demo", "model"])
        wb.new(self.root, "try", ["demo", "model", "idea"], date="2026-01-01")
        self.assertEqual(wb.check(self.root), [])

    def test_done_try_needs_description(self):
        path = self.try_note()
        set_field(path, "description", "")
        self.assertTrue(any("'description' is missing" in p for p in wb.check(self.root)))

    def test_active_project_with_template_text_flagged(self):
        ctx = wb.new(self.root, "project", ["demo"], area="x")[0]
        set_field(ctx, "status", "active")
        self.assertTrue(any("template text" in p for p in wb.check(self.root)))
        fill(ctx)
        self.assertEqual(wb.check(self.root), [])

    def test_template_text_in_code_ignored(self):
        path = self.try_note()
        append(path, "\n`{'a': 1}`\n```\n{\"json\": true}\n```\n")
        self.assertEqual(wb.check(self.root), [])

    def test_unfilled_topic_flagged(self):
        wb.new(self.root, "domain", ["forecasting"])
        wb.new(self.root, "topic", ["forecasting", "backtests"], kind="method")
        self.assertTrue(any("backtests.md" in p and "template text" in p for p in wb.check(self.root)))

    def test_topic_needs_description(self):
        topic = self.topic()
        set_field(topic, "description", "")
        self.assertTrue(any("backtests.md" in p and "'description' is missing" in p for p in wb.check(self.root)))

    def test_part_page_must_be_filled_once_the_project_is_past_idea(self):
        ctx = wb.new(self.root, "project", ["demo"], area="x")[0]
        part = wb.new(self.root, "part", ["demo", "intake"])[0]
        fill(ctx)
        set_field(ctx, "status", "active")
        problems = wb.check(self.root)
        self.assertTrue(any("parts/intake/CONTEXT.md" in p and "template text" in p for p in problems), problems)
        self.assertTrue(any("parts/intake/CONTEXT.md" in p and "'description' is missing" in p for p in problems), problems)
        fill(part)
        set_field(part, "description", "Takes orders in and validates them.")
        self.assertEqual(wb.check(self.root), [])

    def test_topic_kind_must_be_listed_by_domain(self):
        topic = self.topic()
        set_field(topic, "kind", "vibes")
        self.assertTrue(any("'kind: vibes'" in p for p in wb.check(self.root)))


class Registers(Bench):
    """A register is a table page for one kind of thing a project has many of."""

    def test_new_register_stamps_a_page_in_the_project(self):
        wb.new(self.root, "project", ["demo"], area="automation")
        path = wb.new(self.root, "register", ["demo", "integrations"])[0]
        self.assertEqual(path, self.root / "projects" / "demo" / "integrations.md")
        front, _ = wb.read_note(path)
        self.assertEqual((front.get("type"), front.get("project")), ("register", "demo"))

    def test_register_name_cannot_shadow_a_project_page(self):
        wb.new(self.root, "project", ["demo"], area="x")
        for name in ("context", "decisions"):
            with self.assertRaisesRegex(wb.WorkbenchError, "reserved"):
                wb.new(self.root, "register", ["demo", name])

    def test_unfilled_register_flagged(self):
        wb.new(self.root, "project", ["demo"], area="x")
        wb.new(self.root, "register", ["demo", "inputs"])
        self.assertTrue(any("inputs.md" in p and "template text" in p for p in wb.check(self.root)))

    def test_filled_register_passes(self):
        self.register()
        self.assertEqual(wb.check(self.root), [])

    def test_register_without_rows_flagged(self):
        path = self.register()
        lines = path.read_text(encoding="utf-8").splitlines()
        self.assertTrue(lines[-1].startswith("| filled"), lines[-1])  # the one data row
        path.write_text("\n".join(lines[:-1]) + "\n", encoding="utf-8")
        self.assertTrue(any("has no rows" in p for p in wb.check(self.root)))

    def test_project_index_lists_registers_with_row_counts(self):
        path = self.register()
        append(path, "| holidays | public holidays by region | `data/holidays.csv` | known ahead | in use | - |\n")
        wb.build_indexes(self.root)
        index = (self.root / "projects" / "demo" / "_index.md").read_text(encoding="utf-8")
        self.assertIn("## Registers", index)
        self.assertIn("| [Inputs](inputs.md) | Every data input the project reads. | 2 |", index)

    def test_project_without_registers_has_no_registers_section(self):
        wb.new(self.root, "project", ["demo"], area="x")
        index = (self.root / "projects" / "demo" / "_index.md").read_text(encoding="utf-8")
        self.assertNotIn("## Registers", index)

    def test_stray_page_in_a_project_folder_flagged(self):
        wb.new(self.root, "project", ["demo"], area="x")
        (self.root / "projects" / "demo" / "notes.md").write_text("# Notes\n\nloose text\n", encoding="utf-8")
        self.assertTrue(any("notes.md" in p and "type: register" in p for p in wb.check(self.root)))

    def test_literal_braces_in_backticks_are_not_template_text(self):
        path = self.register(slug="endpoints")
        append(path, "| get-user | reads one user | `GET /users/{id}` | none | in use | - |\n")
        self.assertEqual(wb.check(self.root), [])


class CommandLine(Bench):
    def run_tool(self, *args):
        return subprocess.run([sys.executable, str(self.root / "_tools" / "workbench.py"), *args],
                              capture_output=True, text=True)

    def test_check_exit_codes(self):
        self.assertEqual(self.run_tool("check").returncode, 0)
        append(self.root / "AGENTS.md", "\n[x](gone.md)\n")
        self.assertEqual(self.run_tool("check").returncode, 1)

    def test_status_hides_generated_comment(self):
        r = self.run_tool("status")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("<!--", r.stdout)
        self.assertIn("# Projects", r.stdout)

    def test_new_from_copied_tool(self):
        r = self.run_tool("new", "project", "demo", "--area", "reporting")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.root / "projects" / "demo" / "CONTEXT.md").is_file())


@unittest.skipUnless(HAS_GIT, "git is not installed")
class Install(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.host = Path(self.tmp.name) / "team-wiki"
        self.host.mkdir()
        subprocess.run(["git", "init", "-q", str(self.host)], check=True)
        (self.host / "CLAUDE.md").write_text("# Team wiki\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.host), *args], capture_output=True, text=True)

    def test_install_leaves_the_host_clean(self):
        wb.install(self.host, title="Bench")
        self.assertTrue((self.host / ".claude" / "skills" / "icm-workbench" / "SKILL.md").is_file())
        self.assertTrue((self.host / "workbench" / "AGENTS.md").is_file())
        self.assertIn("@workbench/AGENTS.md", (self.host / "CLAUDE.local.md").read_text(encoding="utf-8"))
        self.assertEqual((self.host / "CLAUDE.md").read_text(encoding="utf-8"), "# Team wiki\n")
        status = self.git("status", "--porcelain").stdout
        self.assertEqual(status.strip(), "?? CLAUDE.md", status)  # only the host's own untracked file
        self.assertEqual(wb.check(self.host / "workbench"), [])

    def test_install_twice_keeps_one_block_and_notes(self):
        wb.install(self.host)
        wb.new(self.host / "workbench", "project", ["demo"], area="x")
        wb.install(self.host)
        local = (self.host / "CLAUDE.local.md").read_text(encoding="utf-8")
        self.assertEqual(local.count(wb.BEGIN), 1)
        exclude = Path(self.git("rev-parse", "--absolute-git-dir").stdout.strip()) / "info" / "exclude"
        self.assertEqual(exclude.read_text(encoding="utf-8").count(wb.BEGIN), 1)
        self.assertTrue((self.host / "workbench" / "projects" / "demo" / "CONTEXT.md").is_file())

    def test_guard_blocks_forced_add(self):
        wb.install(self.host)
        self.assertEqual(self.git("add", "-f", "CLAUDE.local.md").returncode, 0)
        r = self.git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-m", "oops")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("icm-workbench", r.stderr)

    def test_workbench_is_its_own_repo(self):
        wb.install(self.host)
        self.assertTrue((self.host / "workbench" / ".git").exists())
        self.git("add", "-f", "workbench/AGENTS.md")  # git skips files inside a nested repo
        self.assertEqual(self.git("diff", "--cached", "--name-only").stdout.strip(), "")

    def test_reinstall_refreshes_templates_and_reports_schema(self):
        wb.install(self.host)
        bench = self.host / "workbench"
        (bench / "_templates" / "try.md").write_text("old template\n", encoding="utf-8")
        append(bench / "CONTEXT.md", "\nmy own rule\n")
        report = wb.install(self.host)
        skill_try = wb.skill_dir() / "assets" / "templates" / "try.md"
        self.assertEqual((bench / "_templates" / "try.md").read_text(encoding="utf-8"),
                         skill_try.read_text(encoding="utf-8"))
        self.assertIn("my own rule", (bench / "CONTEXT.md").read_text(encoding="utf-8"))
        self.assertTrue(any("CONTEXT.md, which differs from the skill" in line for line in report), report)

    def test_reinstall_updates_a_schema_the_person_never_edited(self):
        wb.install(self.host)
        bench = self.host / "workbench"
        pristine = bench / "_templates" / "workbench" / "CONTEXT.md"  # the schema as it was last installed
        pristine.parent.mkdir(parents=True, exist_ok=True)
        for old in (bench / "CONTEXT.md", pristine):
            old.write_text("rules from an older version of the skill\n", encoding="utf-8")
        report = wb.install(self.host)
        schema = wb.skill_dir() / "assets" / "templates" / "workbench" / "CONTEXT.md"
        self.assertEqual((bench / "CONTEXT.md").read_text(encoding="utf-8"), schema.read_text(encoding="utf-8"))
        self.assertTrue(any("CONTEXT.md to the skill's current rules" in line for line in report), report)

    def test_existing_hook_left_alone(self):
        hooks = Path(self.git("rev-parse", "--absolute-git-dir").stdout.strip()) / "hooks"
        (hooks / "pre-commit").write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
        report = wb.install(self.host)
        self.assertEqual((hooks / "pre-commit").read_text(encoding="utf-8"), "#!/bin/sh\nexit 0\n")
        self.assertTrue((hooks / "pre-commit-icm-workbench").is_file())
        self.assertTrue(any("left alone" in line for line in report))

    def test_dry_run_changes_nothing(self):
        report = wb.install(self.host, dry_run=True)
        self.assertTrue(all(line.startswith("would ") for line in report))
        self.assertFalse((self.host / "workbench").exists())
        self.assertFalse((self.host / "CLAUDE.local.md").exists())

    def test_uninstall_keeps_the_workbench(self):
        (self.host / "CLAUDE.local.md").write_text("my notes\n", encoding="utf-8")
        wb.install(self.host)
        wb.uninstall(self.host)
        self.assertEqual((self.host / "CLAUDE.local.md").read_text(encoding="utf-8"), "my notes\n")
        self.assertFalse((self.host / ".claude" / "skills" / "icm-workbench").exists())
        self.assertTrue((self.host / "workbench" / "AGENTS.md").is_file())


if __name__ == "__main__":
    unittest.main()
