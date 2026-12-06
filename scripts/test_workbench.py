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


def set_section(path: Path, name: str, text: str) -> None:
    """Replace the body of a page's '## name' section, or add the section at the end."""
    body = path.read_text(encoding="utf-8")
    m = re.search(rf"^## {re.escape(name)}[ \t]*\n", body, re.M)
    if not m:
        path.write_text(body.rstrip("\n") + f"\n\n## {name}\n\n{text}\n", encoding="utf-8")
        return
    rest = body[m.end():]
    n = re.search(r"^## ", rest, re.M)
    tail = rest[n.start():] if n else ""
    path.write_text(body[:m.end()] + f"\n{text}\n\n" + tail, encoding="utf-8")


def append(path: Path, text: str) -> None:
    path.write_text(path.read_text(encoding="utf-8") + text, encoding="utf-8")


def fill(path: Path) -> None:
    """Replace every {template prompt} the way a person filling the page would."""
    text = path.read_text(encoding="utf-8")
    path.write_text(re.sub(r"(?<!\{)\{[^{}\n]+\}(?!\})", "filled", text), encoding="utf-8")


def finish_setup(root: Path) -> None:
    """What Setup does after init, before the first project: name the work areas and fill the wiki page."""
    agents = root / "AGENTS.md"
    text = agents.read_text(encoding="utf-8")
    placeholder = next(line for line in text.splitlines() if line.startswith("- unknown:"))
    agents.write_text(text.replace(placeholder, "- forecasting\n- automation\n- reporting\n- x"), encoding="utf-8")
    fill(root / "_shared" / "wiki.md")


class Bench(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "bench"
        wb.init(self.root, "Test bench")
        finish_setup(self.root)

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
            page = wb.new(self.root, "domain", [domain])[0]
            fill(page)
            set_field(page, "description", "What I learned about this field.")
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

    def test_untouched_workbench_passes_check_until_it_has_a_project(self):
        fresh = Path(self.tmp.name) / "fresh"
        wb.init(fresh, "Fresh")
        self.assertEqual(wb.check(fresh), [])
        wb.new(fresh, "project", ["demo"], area="forecasting")
        problems = wb.check(fresh)
        self.assertTrue(any(p.startswith("AGENTS.md") and "work areas" in p for p in problems), problems)
        self.assertTrue(any(p.startswith("_shared/wiki.md") and "template text" in p for p in problems), problems)

    def test_project_area_must_be_a_listed_work_area(self):
        wb.new(self.root, "project", ["demo"], area="forcasting")  # a typo
        problems = wb.check(self.root)
        self.assertTrue(any("'area: forcasting'" in p and "work areas" in p for p in problems), problems)

    def test_brackets_in_a_title_survive_the_index(self):
        path = self.try_note()
        text = path.read_text(encoding="utf-8")
        path.write_text(re.sub(r"^# .*$", '# A "[no speech]" option', text, count=1, flags=re.M), encoding="utf-8")
        wb.build_indexes(self.root)
        index = (path.parent / "_index.md").read_text(encoding="utf-8")
        self.assertIn('[A "\\[no speech\\]" option](', index)
        self.assertEqual(wb.check(self.root), [])

    def test_project_listed_under_its_area(self):
        wb.new(self.root, "project", ["sales-dashboard"], area="forecasting")
        index = (self.root / "projects" / "_index.md").read_text(encoding="utf-8")
        self.assertIn("## forecasting", index)
        self.assertIn("[Sales dashboard](sales-dashboard/CONTEXT.md)", index)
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
            wb.new(self.root, "project", ["Sales Dashboard"])

    def test_init_twice_keeps_notes(self):
        agents = self.root / "AGENTS.md"
        append(agents, "\nmy own line\n")
        wb.init(self.root, "Other title")
        self.assertIn("my own line", agents.read_text(encoding="utf-8"))

    def test_a_topic_that_says_none_yet_has_no_open_question(self):
        topic = self.topic()

        def counted():
            wb.build_indexes(self.root)
            index = (topic.parent / "_index.md").read_text(encoding="utf-8")
            row = next(line for line in index.splitlines() if "backtests.md" in line)
            return row.rstrip().rstrip("|").rsplit("|", 1)[-1].strip()

        set_section(topic, "Open questions", "- None yet.")
        self.assertEqual(counted(), "0")
        set_section(topic, "Open questions", "- None.")
        self.assertEqual(counted(), "0")
        set_section(topic, "Open questions", "- None of the tries ran on weekly data: does it hold there?")
        self.assertEqual(counted(), "1")
        set_section(topic, "Open questions", "- Does it hold on weekly data?\n- Which fold size is too small?")
        self.assertEqual(counted(), "2")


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

    def test_domain_with_a_topic_must_be_filled(self):
        wb.new(self.root, "domain", ["automation"])
        self.assertEqual(wb.check(self.root), [])  # an empty domain may wait for Distill
        path = wb.new(self.root, "topic", ["automation", "retries"], kind="method")[0]
        fill(path)
        set_field(path, "description", "How to retry a failed call.")
        problems = [p for p in wb.check(self.root) if p.startswith("domains/automation/CONTEXT.md")]
        self.assertTrue(any("'description' is missing" in p for p in problems), problems)
        self.assertTrue(any("template text" in p for p in problems), problems)

    def test_informs_needs_the_domain_on_the_project(self):
        self.topic()
        path = self.try_note()
        set_field(path, "informs", "[forecasting/backtests]")
        problems = wb.check(self.root)
        self.assertTrue(any(p.startswith("projects/demo/CONTEXT.md") and "domains:" in p and "forecasting" in p
                            for p in problems), problems)
        set_field(self.root / "projects" / "demo" / "CONTEXT.md", "domains", "[forecasting]")
        self.assertEqual(wb.check(self.root), [])

    def test_findings_line_needs_a_label(self):
        topic = self.topic()
        text = topic.read_text(encoding="utf-8")
        self.assertIn("## Findings\n\nfilled\n", text)
        topic.write_text(text.replace("## Findings\n\nfilled\n", "## Findings\n\n- cut folds at availability time\n"),
                         encoding="utf-8")
        problems = wb.check(self.root)
        self.assertTrue(any("backtests.md" in p and "no label" in p for p in problems), problems)

    def test_export_with_template_text_flagged(self):
        shutil.copy(self.root / "_templates" / "guide.md", self.root / "exports" / "guide.md")
        problems = wb.check(self.root)
        self.assertTrue(any(p.startswith("exports/guide.md") and "template text" in p for p in problems), problems)

    def test_new_guide_is_named_for_its_domain_and_reader(self):
        self.topic()
        path = wb.new(self.root, "guide", ["forecasting", "finance-team"], date="2026-03-01")[0]
        self.assertEqual(path, self.root / "exports" / "forecasting-for-finance-team-2026-03-01.md")
        self.assertIn("# Forecasting: a guide for finance team", path.read_text(encoding="utf-8"))

    def test_new_guide_needs_a_domain_that_exists(self):
        with self.assertRaisesRegex(wb.WorkbenchError, "no domain"):
            wb.new(self.root, "guide", ["nowhere", "finance-team"])

    def test_a_problem_is_reported_once(self):
        append(self.root / "AGENTS.md", "\nSee [missing](nowhere.md) and [again](nowhere.md).\n")
        problems = wb.check(self.root)
        self.assertEqual(sum("broken link: nowhere.md" in p for p in problems), 1, problems)

    def test_frontmatter_value_that_yaml_would_misread_is_flagged(self):
        path = self.try_note()
        for value in ("Phase B: does the change beat the baseline?",  # ': ' starts a mapping
                      "Does fix #12 hold up",                          # ' #' starts a comment
                      "`fetch.py` reads every input",                  # a backtick cannot start a value
                      "[draft] does it beat the baseline?"):           # '[' starts a list
            set_field(path, "description", value)
            problems = wb.check(self.root)
            self.assertTrue(any("baseline.md" in p and "'description'" in p and "double quotes" in p for p in problems),
                            (value, problems))

    def test_quoted_frontmatter_value_passes_and_reads_back_whole(self):
        path = self.try_note()
        set_field(path, "description", '"Phase B: does fix #12 beat the baseline?"')
        self.assertEqual(wb.check(self.root), [])
        wb.build_indexes(self.root)
        index = (path.parent / "_index.md").read_text(encoding="utf-8")
        self.assertIn("| Phase B: does fix #12 beat the baseline? |", index)

    def test_plain_frontmatter_values_are_not_flagged(self):
        path = self.try_note()
        set_field(path, "description", "Does 12:30 data from https://example.com/a beat C:/data/base.csv?")
        self.assertEqual(wb.check(self.root), [])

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


class Requirements(Bench):
    """A part states what must be true; tries name the requirement they test."""

    def part_with_requirement(self):
        path = self.try_note()
        set_section(path.parent.parent / "CONTEXT.md", "Requirements",
                    "- R1: beats the baseline. Met when: the error is lower on the holdout.")
        return path

    def test_untested_requirement_is_a_note_not_a_problem(self):
        path = self.part_with_requirement()
        self.assertEqual(wb.check(self.root), [])
        self.assertTrue(any("model" in n and "R1" in n for n in wb.untested(self.root)), wb.untested(self.root))
        set_field(path, "tests", "[R1]")
        self.assertEqual(wb.untested(self.root), [])

    def test_try_cannot_test_a_requirement_the_part_does_not_state(self):
        path = self.part_with_requirement()
        set_field(path, "tests", "[R9]")
        problems = wb.check(self.root)
        self.assertTrue(any("baseline.md" in p and "R9" in p for p in problems), problems)

    def test_only_active_parts_are_noted(self):
        path = self.part_with_requirement()
        set_field(path.parent.parent / "CONTEXT.md", "status", "paused")
        self.assertEqual(wb.untested(self.root), [])

    def second_part(self, name="runtime"):
        """Another part of the same project, with one requirement of its own."""
        wb.new(self.root, "part", ["demo", name])
        page = self.root / "projects" / "demo" / "parts" / name / "CONTEXT.md"
        set_section(page, "Requirements", "- R1: starts in a second. Met when: the timer says so.")
        return page

    def test_a_try_can_test_a_requirement_on_another_part(self):
        path = self.part_with_requirement()
        self.second_part()
        self.assertTrue(any("runtime" in n and "R1" in n for n in wb.untested(self.root)), wb.untested(self.root))
        set_field(path, "tests", "[R1, runtime/R1]")
        self.assertEqual(wb.check(self.root), [])
        self.assertEqual(wb.untested(self.root), [])

    def test_a_requirement_named_on_another_part_has_to_exist(self):
        path = self.part_with_requirement()
        self.second_part()
        set_field(path, "tests", "[runtime/R7]")
        problems = wb.check(self.root)
        self.assertTrue(any("baseline.md" in p and "runtime/R7" in p for p in problems), problems)
        set_field(path, "tests", "[nowhere/R1]")
        problems = wb.check(self.root)
        self.assertTrue(any("baseline.md" in p and "nowhere/R1" in p for p in problems), problems)

    def test_check_command_prints_notes_and_still_passes(self):
        self.part_with_requirement()
        r = subprocess.run([sys.executable, str(self.root / "_tools" / "workbench.py"), "check"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("note: ", r.stdout)
        self.assertIn("check passed", r.stdout)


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

    def test_register_must_keep_the_fixed_columns(self):
        path = self.register()
        text = path.read_text(encoding="utf-8")
        self.assertIn("| Status | Tries |", text)
        path.write_text(text.replace("| Status | Tries |", "| State | Tries |"), encoding="utf-8")
        problems = wb.check(self.root)
        self.assertTrue(any("inputs.md" in p and "missing the column Status" in p for p in problems), problems)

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


class Find(Bench):
    """Before planning a try, look for the same idea in every project's tries and decisions."""

    def two_projects(self):
        a = self.try_note(project="alpha", slug="retry-backoff", verdict="failed")
        set_field(a, "description", "Does a retry with backoff stop the timeouts?")
        b = self.try_note(project="beta", slug="bigger-batch")
        set_field(b, "description", "Does a bigger batch run faster?")
        return a, b

    def test_find_matches_tries_in_every_project(self):
        self.two_projects()
        hits = wb.find(self.root, ["retry", "BACKOFF"])
        self.assertEqual(len(hits), 1, hits)
        self.assertIn("alpha", hits[0])
        self.assertIn("failed", hits[0])
        self.assertIn("retry-backoff.md", hits[0])

    def test_find_takes_a_quoted_phrase_as_one_term(self):
        path = self.try_note()
        append(path, "\nThe run time went down after the change.\n")
        self.assertEqual(len(wb.find(self.root, ["run time"])), 1)
        self.assertEqual(wb.find(self.root, ["time run"]), [])
        self.assertEqual(len(wb.find(self.root, ["time", "run"])), 1)

    def test_find_needs_every_word(self):
        self.two_projects()
        self.assertEqual(wb.find(self.root, ["retry", "batch"]), [])

    def test_find_reads_decisions_one_entry_at_a_time(self):
        self.two_projects()
        append(self.root / "projects" / "beta" / "decisions.md",
               "\n## 2026-02-01: Use the weekly grain\nDecided by: me\nWhy: the daily data was too sparse.\n"
               "\n## 2026-02-09: Keep the old loader\nDecided by: me\nWhy: the new one was slower.\n")
        hits = wb.find(self.root, ["sparse"])
        self.assertEqual(len(hits), 1, hits)
        self.assertIn("beta/decisions.md", hits[0])
        self.assertIn("Use the weekly grain", hits[0])

    def test_find_command_prints_hits_and_wants_words(self):
        self.two_projects()
        tool = [sys.executable, str(self.root / "_tools" / "workbench.py")]
        r = subprocess.run(tool + ["find", "batch"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("bigger-batch.md", r.stdout)
        self.assertEqual(subprocess.run(tool + ["find"], capture_output=True, text=True).returncode, 2)
        r = subprocess.run(tool + ["find", "nothing-like-this"], capture_output=True, text=True)
        self.assertIn("no match", r.stdout)


class Stale(Bench):
    """Notes, not problems: pages that fell behind the tries."""

    def project_with_try(self):
        path = self.try_note()                      # a done try dated 2026-01-10
        return path, self.root / "projects" / "demo" / "CONTEXT.md", path.parent.parent / "CONTEXT.md"

    def test_fresh_pages_get_no_note(self):
        self.project_with_try()
        self.assertEqual(wb.stale(self.root), [])

    def test_active_project_with_nothing_recorded_for_30_days(self):
        _, project, _ = self.project_with_try()
        set_field(project, "status", "active")
        set_field(project, "updated", "2026-01-12")
        self.assertEqual(wb.stale(self.root, on="2026-02-01"), [])
        notes = wb.stale(self.root, on="2026-03-01")
        self.assertTrue(any("demo/CONTEXT.md" in n and "2026-01-12" in n for n in notes), notes)
        set_field(project, "status", "paused")
        self.assertEqual(wb.stale(self.root, on="2026-03-01"), [])

    def test_project_page_older_than_a_finished_try(self):
        _, project, _ = self.project_with_try()
        set_field(project, "updated", "2026-01-01")
        notes = wb.stale(self.root, on="2026-01-11")
        self.assertTrue(any("demo/CONTEXT.md" in n and "2026-01-10" in n for n in notes), notes)

    def test_part_page_older_than_its_newest_finished_try(self):
        _, _, part = self.project_with_try()
        set_field(part, "updated", "2026-01-01")
        notes = wb.stale(self.root, on="2026-01-11")
        self.assertTrue(any("parts/model/CONTEXT.md" in n and "2026-01-10" in n for n in notes), notes)

    def test_planned_try_does_not_make_a_page_stale(self):
        path, project, part = self.project_with_try()
        set_field(project, "updated", "2026-01-01")
        set_field(part, "updated", "2026-01-01")
        set_field(path, "status", "planned")
        self.assertEqual(wb.stale(self.root, on="2026-01-11"), [])

    def test_new_pages_are_stamped_with_date_and_time(self):
        _, project, part = self.project_with_try()
        for page in (project, part):
            self.assertRegex(str(wb.read_note(page)[0].get("updated", "")),
                             "^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}$")
        self.assertEqual(wb.check(self.root), [])

    def test_updated_may_carry_a_time_but_nothing_else(self):
        _, project, _ = self.project_with_try()
        for good in ("2026-01-12", "2026-01-12 09:30"):
            set_field(project, "updated", good)
            self.assertEqual(wb.check(self.root), [], good)
        set_field(project, "updated", "2026-01-12 9am")
        self.assertTrue(any("updated" in x for x in wb.check(self.root)))

    def test_an_updated_time_later_than_the_clock_fails_check(self):
        _, project, part = self.project_with_try()
        set_field(project, "updated", "2026-01-12")
        set_field(part, "updated", "2026-01-12 10:30")                       # written by guess, half an hour ahead
        problems = wb.check(self.root, at="2026-01-12 10:00")
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("parts/model/CONTEXT.md", problems[0])
        self.assertIn("later than the clock", problems[0])
        self.assertEqual(wb.check(self.root, at="2026-01-12 10:30"), [])     # the minute it names has come

    def test_an_updated_date_with_no_time_is_held_to_the_day(self):
        _, project, part = self.project_with_try()
        set_field(part, "updated", "2026-01-12")
        set_field(project, "updated", "2026-01-13")                          # a day that has not come
        problems = wb.check(self.root, at="2026-01-12 23:59")
        self.assertEqual(len(problems), 1, problems)
        self.assertTrue(problems[0].startswith("projects/demo/CONTEXT.md"), problems)
        self.assertEqual(wb.check(self.root, at="2026-01-13 00:00"), [])

    def test_a_topic_stamped_ahead_of_the_clock_fails_too(self):
        topic = self.topic()
        set_field(topic, "updated", "2026-01-12 10:30")
        self.assertEqual(wb.check(self.root, at="2026-01-12 10:30"), [])
        problems = wb.check(self.root, at="2026-01-12 10:00")
        self.assertTrue(any("backtests.md" in p and "later than the clock" in p for p in problems), problems)

    def test_pages_stamped_by_new_are_never_ahead_of_the_clock(self):
        self.project_with_try()
        self.topic()
        self.assertEqual(wb.check(self.root), [])

    def test_a_page_stamped_with_a_time_can_still_be_stale(self):
        _, project, part = self.project_with_try()
        set_field(project, "updated", "2026-01-01 08:00")
        set_field(part, "updated", "2026-01-01 08:00")
        notes = wb.stale(self.root, on="2026-01-11")
        self.assertEqual(len(notes), 2, notes)
        set_field(project, "updated", "2026-01-10 17:45")
        set_field(part, "updated", "2026-01-10 17:45")
        self.assertEqual(wb.stale(self.root, on="2026-01-11"), [])

    def test_check_command_prints_stale_notes_and_still_passes(self):
        _, project, _ = self.project_with_try()
        set_field(project, "updated", "2026-01-01")
        r = subprocess.run([sys.executable, str(self.root / "_tools" / "workbench.py"), "check"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("note: ", r.stdout)
        self.assertIn("2026-01-10", r.stdout)


class Version(unittest.TestCase):
    """One version number, in the script; the changelog and the command line agree with it."""

    def test_version_is_three_numbers(self):
        self.assertRegex(wb.VERSION, "^[0-9]+[.][0-9]+[.][0-9]+$")

    def test_version_flag_prints_it(self):
        r = subprocess.run([sys.executable, wb.__file__, "--version"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn(wb.VERSION, r.stdout)

    def test_changelog_leads_with_this_version(self):
        log = Path(wb.__file__).resolve().parent.parent / "CHANGELOG.md"
        self.assertTrue(log.is_file(), "CHANGELOG.md is missing")
        first = next(line for line in log.read_text(encoding="utf-8").splitlines() if line.startswith("## "))
        self.assertIn(wb.VERSION, first)


class Review(Bench):
    """After a draft: open questions and draft pages are counted, and a reviewed page loses its draft line."""

    def drafted(self):
        self.try_note()
        project = self.root / "projects" / "demo" / "CONTEXT.md"
        part = self.root / "projects" / "demo" / "parts" / "model" / "CONTEXT.md"
        set_section(project, "Open questions", "- Q1: Who owns the nightly run?\n- Q2: Review the drafted pages.")
        append(part, "\nDraft, waiting for review (open question Q2).\n")
        return project, part

    def projects_index(self):
        wb.build_indexes(self.root)
        return (self.root / "projects" / "_index.md").read_text(encoding="utf-8")

    def project_index(self):
        wb.build_indexes(self.root)
        return (self.root / "projects" / "demo" / "_index.md").read_text(encoding="utf-8")

    def test_project_index_names_the_draft_pages(self):
        self.drafted()
        text = self.project_index()
        self.assertIn("## Drafts waiting for review", text)
        listed = text.split("## Drafts waiting for review")[1]
        self.assertIn("(parts/model/CONTEXT.md)", listed)
        self.assertIn("Q2", listed)
        self.assertEqual(wb.check(self.root), [])

    def test_project_index_has_no_drafts_section_without_drafts(self):
        self.try_note()
        self.assertNotIn("## Drafts waiting for review", self.project_index())

    def test_open_questions_are_read_by_id(self):
        project, _ = self.drafted()
        self.assertEqual(wb.open_questions(wb.read_note(project)[1]), [1, 2])

    def test_plain_numbered_questions_still_count(self):
        project, _ = self.drafted()
        set_section(project, "Open questions", "1. Who owns the nightly run?\n2. Review the drafted pages.")
        self.assertEqual(wb.open_questions(wb.read_note(project)[1]), [1, 2])

    def test_template_bullet_is_not_a_question(self):
        self.try_note()
        project = self.root / "projects" / "demo" / "CONTEXT.md"
        self.assertEqual(wb.open_questions(wb.read_note(project)[1]), [])

    def test_an_answered_question_is_no_longer_open(self):
        project, _ = self.drafted()
        set_section(project, "Open questions", "- Q2: Review the drafted pages.")
        set_section(project, "Answered questions",
                    "- Q1: Who owns the nightly run? Answered 2026-02-01: the platform team.")
        self.assertEqual(wb.open_questions(wb.read_note(project)[1]), [2])
        self.assertEqual(wb.check(self.root), [])

    def test_project_list_counts_open_questions(self):
        self.drafted()
        lines = self.projects_index().splitlines()
        names = [c.strip() for c in next(x for x in lines if x.startswith("| Project")).strip("|").split("|")]
        cells = [c.strip() for c in next(x for x in lines if x.startswith("| [Demo]")).strip("|").split("|")]
        self.assertEqual(cells[names.index("Open questions")], "2")

    def test_project_list_says_which_drafts_wait_for_review(self):
        self.drafted()
        index = self.projects_index()
        self.assertIn("## Drafts waiting for review", index)
        self.assertIn("1 draft page, 2 open questions", index)

    def test_no_drafts_no_waiting_section(self):
        self.try_note()
        self.assertNotIn("Drafts waiting for review", self.projects_index())

    def test_draft_line_pointing_at_an_answered_question_fails_check(self):
        project, _ = self.drafted()
        self.assertEqual(wb.check(self.root), [])
        set_section(project, "Open questions", "- Q1: Who owns the nightly run?")
        set_section(project, "Answered questions", "- Q2: Review the drafted pages. Answered 2026-02-01: reviewed.")
        problems = wb.check(self.root)
        self.assertTrue(any("parts/model/CONTEXT.md" in p and "Q2" in p and "draft" in p for p in problems), problems)

    def test_the_same_question_cannot_be_open_and_answered(self):
        project, _ = self.drafted()
        set_section(project, "Answered questions",
                    "- Q1: Who owns the nightly run? Answered 2026-02-01: the platform team.")
        problems = wb.check(self.root)
        self.assertTrue(any("demo/CONTEXT.md" in p and "Q1" in p for p in problems), problems)

    def test_older_draft_lines_are_read_too(self):
        _, part = self.drafted()
        text = part.read_text(encoding="utf-8")
        part.write_text(text.replace("Draft, waiting for review (open question Q2).",
                                     "> Draft, waiting for review (project open question 2). Nothing was run."),
                        encoding="utf-8")
        self.assertIn("1 draft page", self.projects_index())
        self.assertEqual(wb.check(self.root), [])


class RequirementsTable(Bench):
    """The project index shows every requirement next to the latest try that tested it."""

    def part_with_requirements(self):
        path = self.try_note()                        # a done try dated 2026-01-10, verdict worked
        part = path.parent.parent / "CONTEXT.md"
        set_section(part, "Requirements",
                    "- R1: beats the baseline. Met when: the error is lower on the holdout.\n"
                    "- R2: runs in a minute. Met when: the timer says so.")
        return path, part

    def index(self):
        wb.build_indexes(self.root)
        return (self.root / "projects" / "demo" / "_index.md").read_text(encoding="utf-8")

    def row(self, rid):
        return next((x for x in self.index().splitlines() if x.startswith("|") and f" {rid}: " in x), "")

    def test_each_requirement_gets_a_row(self):
        self.part_with_requirements()
        self.assertIn("## Requirements", self.index())
        self.assertIn("beats the baseline", self.row("R1"))
        self.assertNotIn("Met when", self.row("R1"))
        self.assertIn("not tested yet", self.row("R1"))
        self.assertIn("not tested yet", self.row("R2"))

    def test_row_shows_the_try_that_tested_it_and_its_verdict(self):
        path, _ = self.part_with_requirements()
        set_field(path, "tests", "[R1]")
        self.assertIn("baseline.md", self.row("R1"))
        self.assertIn("worked", self.row("R1"))
        self.assertIn("not tested yet", self.row("R2"))

    def test_the_latest_finished_try_wins(self):
        path, _ = self.part_with_requirements()
        set_field(path, "tests", "[R1]")
        later = self.try_note(slug="second-look", date="2026-02-01", verdict="failed")
        set_field(later, "tests", "[R1]")
        self.assertIn("second-look.md", self.row("R1"))
        self.assertIn("failed", self.row("R1"))

    def test_a_planned_try_shows_until_one_finishes(self):
        path, _ = self.part_with_requirements()
        set_field(path, "tests", "[R2]")
        set_field(path, "status", "planned")
        self.assertIn("planned", self.row("R2"))
        self.assertIn("baseline.md", self.row("R2"))

    def test_no_requirements_no_table(self):
        _, part = self.part_with_requirements()
        set_section(part, "Requirements", "None stated yet.")
        self.assertNotIn("## Requirements", self.index())

    def test_template_requirement_is_not_listed(self):
        self.try_note()
        self.assertNotIn("## Requirements", self.index())

    def test_dropped_part_is_left_out(self):
        _, part = self.part_with_requirements()
        set_field(part, "status", "dropped")
        self.assertNotIn("## Requirements", self.index())

    def test_a_dropped_requirement_keeps_its_id_and_leaves_the_table(self):
        path, part = self.part_with_requirements()
        set_field(path, "tests", "[R1]")                 # a finished try tested R1 before it was dropped
        set_section(part, "Requirements",
                    "- R1: dropped 2026-02-01. Was: beats the baseline.\n"
                    "- R2: runs in a minute. Met when: the timer says so.")
        self.assertEqual(self.row("R1"), "")
        self.assertIn("not tested yet", self.row("R2"))
        self.assertEqual(wb.check(self.root), [])        # the old try still names an id the page knows
        self.assertFalse(any("R1" in n for n in wb.untested(self.root)), wb.untested(self.root))
        self.assertTrue(any("R2" in n for n in wb.untested(self.root)), wb.untested(self.root))

    def test_a_try_on_another_part_shows_against_the_requirement_it_names(self):
        path, _ = self.part_with_requirements()        # part "model", a done try "baseline" that worked
        wb.new(self.root, "part", ["demo", "runtime"])
        runtime = self.root / "projects" / "demo" / "parts" / "runtime" / "CONTEXT.md"
        set_section(runtime, "Requirements", "- R1: starts in a second. Met when: the timer says so.")
        set_field(path, "tests", "[runtime/R1]")
        row = next(x for x in self.index().splitlines() if "starts in a second" in x)
        self.assertIn("baseline.md", row)
        self.assertIn("worked", row)
        self.assertIn("not tested yet", self.row("R1"))   # the model part's own R1 was not named

    def test_index_with_the_table_still_passes_check(self):
        path, _ = self.part_with_requirements()
        set_field(path, "tests", "[R1]")
        wb.build_indexes(self.root)
        self.assertEqual(wb.check(self.root), [])

    def test_a_link_in_a_requirement_does_not_break_the_index(self):
        _, part = self.part_with_requirements()
        set_section(part, "Requirements",
                    "- R1: standard library only ([decisions.md](../../decisions.md), 2026-01-05). "
                    "Met when: nothing has to be installed.")
        row = self.row("R1")
        self.assertIn("standard library only (decisions.md, 2026-01-05)", row)
        self.assertNotIn("../../decisions.md", row)
        self.assertEqual(wb.check(self.root), [])

    def test_copied_text_loses_its_links_and_code_stays(self):
        self.assertEqual(wb.cell("see [the try](tries/a.md) first"), "see the try first")
        self.assertEqual(wb.cell("uses `rows[0](x)` as it is"), "uses `rows[0](x)` as it is")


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

    def test_init_on_a_workbench_that_exists_says_it_was_updated(self):
        def init(folder):
            r = subprocess.run([sys.executable, wb.__file__, "init", str(folder)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            return r.stdout

        first = init(Path(self.tmp.name) / "fresh")
        self.assertIn("workbench ready", first)
        self.assertIn("fill _shared/wiki.md", first)                 # the first-time steps
        again = init(self.root)
        self.assertIn("workbench updated", again)
        self.assertIn(wb.VERSION, again)
        self.assertNotIn("fill _shared/wiki.md", again)              # nothing to set up a second time


@unittest.skipUnless(HAS_GIT, "git is not installed")
class Commit(Bench):
    """commit saves the workbench's history, and only ever in the workbench's own repo."""

    def git(self, *args, cwd=None):
        return subprocess.run(["git", "-C", str(cwd or self.root), *args], capture_output=True, text=True)

    def own_repo(self):
        self.git("init", "-q")
        self.git("config", "user.name", "t")
        self.git("config", "user.email", "t@example.com")

    def test_commit_in_its_own_repo(self):
        self.own_repo()
        self.assertIn("committed", wb.commit(self.root, "Set up the workbench"))
        self.assertEqual(self.git("log", "--format=%s").stdout.strip(), "Set up the workbench")
        self.assertEqual(self.git("status", "--porcelain").stdout.strip(), "")

    def test_commit_never_touches_a_repo_the_workbench_only_sits_inside(self):
        outer = Path(self.tmp.name)
        self.git("init", "-q", cwd=outer)  # the workbench folder now sits inside someone else's repo
        self.assertIn("not committed", wb.commit(self.root, "Adopt demo"))
        self.assertEqual(self.git("diff", "--cached", "--name-only", cwd=outer).stdout.strip(), "")
        self.assertNotEqual(self.git("log", "-1", cwd=outer).returncode, 0)  # the outer repo still has no commits

    def test_commit_refuses_while_check_fails(self):
        self.own_repo()
        append(self.root / "AGENTS.md", "\nSee [missing](nowhere.md).\n")
        with self.assertRaisesRegex(wb.WorkbenchError, "check"):
            wb.commit(self.root, "Broken")
        self.assertNotEqual(self.git("log", "-1").returncode, 0)

    def test_commit_with_nothing_new_says_so(self):
        self.own_repo()
        wb.commit(self.root, "First")
        self.assertIn("nothing to commit", wb.commit(self.root, "Second"))

    def test_commit_from_the_command_line(self):
        self.own_repo()
        r = subprocess.run([sys.executable, str(self.root / "_tools" / "workbench.py"), "commit", "From the tool"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.git("log", "--format=%s").stdout.strip(), "From the tool")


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

    def test_install_says_which_version_it_put_in(self):
        lines = wb.install(self.host)
        self.assertTrue(any(f"version {wb.VERSION}" in line for line in lines), lines)

    def test_update_says_which_version_it_replaced(self):
        wb.install(self.host)
        copy = self.host / ".claude" / "skills" / "project-logbook" / "scripts" / "workbench.py"
        text = copy.read_text(encoding="utf-8")
        copy.write_text(text.replace(f'VERSION = "{wb.VERSION}"', 'VERSION = "0.0.9"'), encoding="utf-8")
        lines = wb.install(self.host)
        self.assertTrue(any("0.0.9" in line and wb.VERSION in line for line in lines), lines)

    def test_update_over_a_copy_with_no_version(self):
        wb.install(self.host)
        copy = self.host / ".claude" / "skills" / "project-logbook" / "scripts" / "workbench.py"
        text = copy.read_text(encoding="utf-8")
        copy.write_text(text.replace(f'VERSION = "{wb.VERSION}"', ""), encoding="utf-8")
        lines = wb.install(self.host, dry_run=True)
        self.assertTrue(any("unversioned" in line and wb.VERSION in line for line in lines), lines)

    def test_install_leaves_the_host_clean(self):
        wb.install(self.host, title="Bench")
        self.assertTrue((self.host / ".claude" / "skills" / "project-logbook" / "SKILL.md").is_file())
        self.assertTrue((self.host / "workbench" / "AGENTS.md").is_file())
        self.assertIn("@workbench/AGENTS.md", (self.host / "CLAUDE.local.md").read_text(encoding="utf-8"))
        self.assertEqual((self.host / "CLAUDE.md").read_text(encoding="utf-8"), "# Team wiki\n")
        status = self.git("status", "--porcelain").stdout
        self.assertEqual(status.strip(), "?? CLAUDE.md", status)  # only the host's own untracked file
        self.assertEqual(wb.check(self.host / "workbench"), [])

    def test_host_that_relies_on_agents_md_keeps_it_loaded(self):
        # Claude Code reads a repo's AGENTS.md by itself only while no CLAUDE.md or CLAUDE.local.md exists.
        (self.host / "CLAUDE.md").unlink()
        (self.host / "AGENTS.md").write_text("# Team rules\n", encoding="utf-8")
        report = wb.install(self.host)
        lines = (self.host / "CLAUDE.local.md").read_text(encoding="utf-8").splitlines()
        self.assertIn("@AGENTS.md", lines)
        self.assertIn("@workbench/AGENTS.md", lines)
        self.assertTrue(any("imports AGENTS.md too" in line for line in report), report)
        self.assertEqual((self.host / "AGENTS.md").read_text(encoding="utf-8"), "# Team rules\n")

    def test_host_with_a_claude_md_gets_no_agents_import(self):
        (self.host / "AGENTS.md").write_text("# Team rules\n", encoding="utf-8")
        wb.install(self.host)
        lines = (self.host / "CLAUDE.local.md").read_text(encoding="utf-8").splitlines()
        self.assertNotIn("@AGENTS.md", lines)
        self.assertIn("@workbench/AGENTS.md", lines)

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
        self.assertIn("project-logbook", r.stderr)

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
        self.assertTrue((hooks / "pre-commit-project-logbook").is_file())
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
        self.assertFalse((self.host / ".claude" / "skills" / "project-logbook").exists())
        self.assertTrue((self.host / "workbench" / "AGENTS.md").is_file())


if __name__ == "__main__":
    unittest.main()
