"""Isolated checks for the Doorstop question-authoring pilot."""

from __future__ import annotations

import contextlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import doorstop
from doorstop.core.types import UID

ROOT = Path(__file__).resolve().parents[1]
MODULE = "domains/education/question-authoring.md"
RULE_SOURCE = f"rules/{MODULE}"
RATIONALE_SOURCE = f"rationale/{MODULE}"
TOOL = ROOT / "tools" / "publish_question_requirements.py"
sys.path.insert(0, str(ROOT / "tools"))

import publish_question_requirements as projection  # noqa: E402


def canonical_bytes(path: Path) -> bytes:
    return path.read_bytes().replace(b"\r\n", b"\n")


class QuestionRequirementsTests(unittest.TestCase):
    def setUp(self) -> None:
        previous_addremove = doorstop.settings.ADDREMOVE_FILES
        doorstop.settings.ADDREMOVE_FILES = False
        self.addCleanup(setattr, doorstop.settings, "ADDREMOVE_FILES", previous_addremove)
        self.temp = tempfile.TemporaryDirectory(prefix="question-requirements-")
        self.addCleanup(self.temp.cleanup)
        self.temp_root = Path(self.temp.name)
        self.root = self.temp_root / "workspace"
        self.root.mkdir()
        subprocess.run(["git", "init", "--quiet", str(self.root)], check=True)

        shutil.copytree(ROOT / "requirements", self.root / "requirements")
        for relative in (
            RULE_SOURCE,
            RATIONALE_SOURCE,
            "rules/domains/education/course-purpose.md",
        ):
            destination = self.root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / relative, destination)
        subprocess.run(["git", "-C", str(self.root), "add", "--", "."], check=True)
        subprocess.run(
            [
                "git",
                "-C",
                str(self.root),
                "-c",
                "user.name=Doorstop pilot fixture",
                "-c",
                "user.email=doorstop-pilot@example.invalid",
                "commit",
                "--quiet",
                "-m",
                "fixture baseline",
            ],
            check=True,
        )

    def run_tool(self, output_dir: Path, *options: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable,
                str(TOOL),
                "--root",
                str(self.root),
                "--module",
                MODULE,
                "--output-dir",
                str(output_dir),
                *options,
            ],
            cwd=self.root,
            capture_output=True,
            text=True,
            check=False,
        )

    def document(self):
        tree = doorstop.build(cwd=self.root, root=self.root)
        return tree.find_document("QAU")

    def items_for_source(self, source: str):
        return [
            item
            for item in self.document()
            if item.references and item.references[0]["path"] == source
        ]

    def save_item(self, item) -> None:
        with contextlib.chdir(self.root):
            item.save()

    def set_item(self, item, attribute: str, value) -> None:
        with contextlib.chdir(self.root):
            item.set(attribute, value)

    def add_other_module_item(self) -> None:
        document = self.document()
        with mock.patch.object(doorstop.settings, "ADDREMOVE_FILES", False):
            with contextlib.chdir(self.root):
                item = document.add_item()
                item.auto = False
                item.set_attributes(
                    {
                        "active": True,
                        "level": "2.0",
                        "module": "domains/education/course-purpose.md",
                        "normative": True,
                        "rationale": None,
                        "references": [
                            {"path": "rules/domains/education/course-purpose.md", "type": "file"}
                        ],
                        "text": "Fixture requirement for a different module.",
                    }
                )
                item.save()

    def test_rule_and_rationale_items_round_trip_exactly(self) -> None:
        rule_source = canonical_bytes(self.root / RULE_SOURCE)
        rule_items = self.items_for_source(RULE_SOURCE)
        self.assertEqual(len(rule_items), 30)
        rendered_rules = projection._render(rule_items, [item for item in rule_items if item.active])
        self.assertEqual(rendered_rules, rule_source)

        rationale_source = canonical_bytes(self.root / RATIONALE_SOURCE)
        rationale_items = self.items_for_source(RATIONALE_SOURCE)
        self.assertEqual(len(rationale_items), 1)
        self.assertEqual([str(item.uid) for item in rationale_items], ["QAU031"])
        rendered_rationale = projection._render(rationale_items, rationale_items)
        self.assertEqual(rendered_rationale, rationale_source)

        document = self.document()
        explanation_items = [
            item
            for item in document
            if str(item.text).startswith(
                (
                    "- Explanations MUST state the reasoning",
                    "- Explanations for novice learners MUST be instructional",
                )
            )
        ]
        self.assertEqual(len(explanation_items), 2)
        self.assertEqual([str(item.uid) for item in explanation_items], ["QAU024", "QAU025"])
        self.assertEqual([item.get("rationale") for item in explanation_items], ["QAU031", "QAU031"])
        self.assertEqual(str(rationale_items[0].text) + "\n", rationale_source.decode("utf-8"))

        rationale_file = self.root / RATIONALE_SOURCE
        relative_rule_link = rationale_file.parent / "../../../rules/domains/education/question-authoring.md"
        relative_course_link = rationale_file.parent / "../../../rules/domains/education/course-purpose.md"
        self.assertEqual(relative_rule_link.resolve(), (self.root / RULE_SOURCE).resolve())
        self.assertEqual(
            relative_course_link.resolve(),
            (self.root / "rules/domains/education/course-purpose.md").resolve(),
        )

    def test_selected_output_is_exact_deterministic_and_hides_rationale(self) -> None:
        self.add_other_module_item()
        output_root = self.temp_root / "isolated-output"
        result = self.run_tool(output_root)
        self.assertEqual(result.returncode, 0, result.stderr)

        output = output_root / RULE_SOURCE
        original = canonical_bytes(self.root / RULE_SOURCE)
        self.assertEqual(output.read_bytes(), original)
        self.assertEqual(
            [path.relative_to(output_root).as_posix() for path in output_root.rglob("*") if path.is_file()],
            [RULE_SOURCE],
        )

        doc = self.document()
        rationale = next(item for item in doc if item.references[0]["path"] == RATIONALE_SOURCE)
        marker = "PILOT_RATIONALE_MUST_NOT_LEAK_7F3A"
        self.set_item(rationale, "text", f"{rationale.text}\n{marker}")
        self.save_item(rationale)
        result = self.run_tool(output_root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn(marker.encode(), output.read_bytes())

        first = output.read_bytes()
        result = self.run_tool(output_root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(output.read_bytes(), first)

    def test_inactive_rule_item_is_omitted(self) -> None:
        doc = self.document()
        item = next(
            item
            for item in doc
            if str(item.text).startswith("- Multiple-choice distractors MUST be plausible")
        )
        self.set_item(item, "active", False)
        self.save_item(item)

        output_root = self.temp_root / "inactive-output"
        result = self.run_tool(output_root)
        self.assertEqual(result.returncode, 0, result.stderr)
        output = (output_root / RULE_SOURCE).read_bytes()
        self.assertNotIn(b"Multiple-choice distractors MUST be plausible", output)
        self.assertIn(b"Each multiple-choice distractor MUST differ", output)

    def test_check_detects_missing_stale_and_hand_edited_output_without_writes(self) -> None:
        missing_output = self.temp_root / "missing-output"
        missing_output.mkdir()
        before = {path.relative_to(missing_output): path.read_bytes() for path in missing_output.rglob("*") if path.is_file()}
        result = self.run_tool(missing_output, "--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing", result.stderr)
        self.assertEqual(before, {path.relative_to(missing_output): path.read_bytes() for path in missing_output.rglob("*") if path.is_file()})
        self.assertFalse((missing_output / "rules").exists())

        canonical = self.root / RULE_SOURCE
        on_disk = canonical.read_bytes()
        original = canonical_bytes(canonical)
        result = self.run_tool(self.root, "--check")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(canonical_bytes(canonical), original)

        output_root = self.temp_root / "stale-output"
        result = self.run_tool(output_root)
        self.assertEqual(result.returncode, 0, result.stderr)
        target = output_root / RULE_SOURCE
        target.write_bytes(target.read_bytes() + b"\nhand edit\n")
        edited = target.read_bytes()
        result = self.run_tool(output_root, "--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("stale", result.stderr)
        self.assertEqual(target.read_bytes(), edited)

        try:
            canonical.write_bytes(original[:-1])
            edited_canonical = canonical.read_bytes()
            result = self.run_tool(self.root, "--check")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("stale", result.stderr)
            self.assertEqual(canonical.read_bytes(), edited_canonical)

            canonical.write_bytes(original + b"\nhand edit\n")
            edited_canonical = canonical.read_bytes()
            result = self.run_tool(self.root, "--check")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("stale", result.stderr)
            self.assertEqual(canonical.read_bytes(), edited_canonical)
        finally:
            canonical.write_bytes(on_disk)

    def test_unsafe_empty_and_colliding_module_paths_fail_closed(self) -> None:
        item = next(iter(self.document()))
        output_root = self.temp_root / "rejected-output"

        for invalid in ("", "../escape.md", "domains\\education\\question-authoring.md", "/absolute.md"):
            with self.subTest(invalid=invalid):
                self.set_item(item, "module", invalid)
                self.save_item(item)
                result = self.run_tool(output_root)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(output_root.exists())
        self.set_item(item, "module", MODULE)
        self.save_item(item)

        first = next(iter(self.document()))
        another = next(item for item in self.document() if str(item.uid) != str(first.uid))
        self.set_item(another, "module", "domains/Education/question-authoring.md")
        self.save_item(another)
        result = self.run_tool(output_root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("collision", result.stderr)
        self.assertFalse(output_root.exists())

    def test_output_link_is_rejected(self) -> None:
        output_root = self.temp_root / "linked-output"
        with mock.patch.object(
            projection,
            "_is_link",
            side_effect=lambda path: Path(path) == output_root,
        ):
            with self.assertRaisesRegex(projection.ProjectionError, "symlink or junction"):
                projection.project(self.root, MODULE, output_root, check=False)
        self.assertFalse(output_root.exists())

        with mock.patch.object(
            projection,
            "_is_link",
            side_effect=lambda path: Path(path) == self.root / RULE_SOURCE,
        ):
            with self.assertRaisesRegex(projection.ProjectionError, "source reference.*symlink or junction"):
                projection.project(self.root, MODULE, output_root, check=False)
        self.assertFalse(output_root.exists())

    def test_doorstop_review_fingerprint_covers_text_module_and_rationale(self) -> None:
        document = self.document()
        item = document.find_item("QAU024")
        with contextlib.chdir(self.root):
            item.review()
        self.assertEqual(item.is_reviewed(), item.stamp(links=True))
        self.set_item(item, "text", f"{item.text} changed")
        self.assertNotEqual(item.is_reviewed(), item.stamp(links=True))

        item = document.find_item("QAU024")
        with contextlib.chdir(self.root):
            item.review()
        self.set_item(item, "module", "domains/education/other.md")
        self.assertNotEqual(item.is_reviewed(), item.stamp(links=True))

        item = document.find_item("QAU024")
        self.set_item(item, "module", MODULE)
        self.set_item(item, "rationale", "QAU031")
        with contextlib.chdir(self.root):
            item.review()
        self.assertEqual(item.is_reviewed(), item.stamp(links=True))
        self.set_item(item, "rationale", None)
        self.assertNotEqual(item.is_reviewed(), item.stamp(links=True))

    def test_invalid_rationale_targets_and_rationale_source_links_fail_closed(self) -> None:
        document = self.document()
        target = document.find_item("QAU031")
        rationale_text = canonical_bytes(self.root / RATIONALE_SOURCE).decode("utf-8").rstrip("\n")
        output_root = self.temp_root / "invalid-rationale-output"
        invalid_targets = (
            ("active", False, "must be active"),
            ("normative", True, "must be non-normative"),
            ("text", "", "must have nonempty text"),
            (
                "references",
                [{"path": "rationale/domains/education/other.md", "type": "file"}],
                "must be exactly",
            ),
        )
        valid_values = {
            "active": True,
            "normative": False,
            "text": rationale_text,
            "references": [{"path": RATIONALE_SOURCE, "type": "file"}],
        }
        wrong_rationale = self.root / "rationale/domains/education/other.md"
        wrong_rationale.parent.mkdir(parents=True, exist_ok=True)
        wrong_rationale.write_text("Fixture decoy rationale.\n", encoding="utf-8", newline="\n")

        for attribute, invalid_value, expected_message in invalid_targets:
            with self.subTest(attribute=attribute):
                self.set_item(target, attribute, invalid_value)
                self.save_item(target)
                with self.assertRaisesRegex(projection.ProjectionError, expected_message):
                    projection.project(self.root, MODULE, output_root, check=False)
                self.set_item(target, attribute, valid_values[attribute])
                self.save_item(target)

        alternate = self.root / "rationale/domains/education/course-purpose.md"
        alternate.parent.mkdir(parents=True, exist_ok=True)
        alternate.write_text("Fixture rationale record.\n", encoding="utf-8", newline="\n")
        self.set_item(target, "module", "domains/education/course-purpose.md")
        self.set_item(target, "references", [{"path": "rationale/domains/education/course-purpose.md", "type": "file"}])
        self.save_item(target)
        with self.assertRaisesRegex(projection.ProjectionError, "different module"):
            projection.project(self.root, MODULE, output_root, check=False)

        self.set_item(target, "module", MODULE)
        self.set_item(target, "references", [{"path": RATIONALE_SOURCE, "type": "file"}])
        self.set_item(target, "rationale", "QAU031")
        self.save_item(target)
        with self.assertRaisesRegex(projection.ProjectionError, "cannot point to another rationale item"):
            projection.project(self.root, MODULE, output_root, check=False)
        self.assertFalse(output_root.exists())

    def test_nonselected_module_source_mismatch_fails_closed(self) -> None:
        self.add_other_module_item()
        wrong_source = self.root / "rules/domains/education/wrong.md"
        wrong_source.write_text("Fixture decoy source.\n", encoding="utf-8", newline="\n")
        item = next(
            item
            for item in self.document()
            if item.get("module") == "domains/education/course-purpose.md"
        )
        self.set_item(item, "references", [{"path": "rules/domains/education/wrong.md", "type": "file"}])
        self.save_item(item)
        output_root = self.temp_root / "nonselected-mismatch-output"
        with self.assertRaisesRegex(projection.ProjectionError, "must be exactly"):
            projection.project(self.root, MODULE, output_root, check=False)
        self.assertFalse(output_root.exists())

    def test_doorstop_cli_validates_duplicate_ids_invalid_ids_and_links(self) -> None:
        doorstop_cli = Path(sys.executable).with_name("doorstop.exe")
        self.assertTrue(doorstop_cli.is_file())

        duplicate = self.root / "requirements" / "QAU001.yaml"
        shutil.copy2(self.root / "requirements" / "QAU001.yml", duplicate)
        result = subprocess.run(
            [str(doorstop_cli), "-e", "-j", str(self.root), "-F"],
            cwd=self.root,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("QAU001", result.stdout + result.stderr)
        duplicate.unlink()

        with self.assertRaises(doorstop.DoorstopError):
            UID("bad").check()

        item = self.document().find_item("QAU001")
        with contextlib.chdir(self.root):
            item.set_attributes({"links": ["MISSING001"]})
        result = subprocess.run(
            [str(doorstop_cli), "-e", "-j", str(self.root), "-F"],
            cwd=self.root,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("MISSING", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
