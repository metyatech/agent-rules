"""Isolated checks for the Doorstop question-authoring projection."""

from __future__ import annotations

import contextlib
import hashlib
import shutil
import subprocess
import sys
import sysconfig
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
DEPENDENCIES = "tools/requirements-doorstop.txt"
MANIFEST = "generated-rules.sha256"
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
        subprocess.run(
            ["git", "-C", str(self.root), "config", "core.autocrlf", "false"],
            check=True,
        )

        shutil.copytree(ROOT / "requirements", self.root / "requirements")
        for relative in (
            RULE_SOURCE,
            RATIONALE_SOURCE,
            "rules/domains/education/course-purpose.md",
            "tools/publish_question_requirements.py",
            DEPENDENCIES,
        ):
            destination = self.root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / relative, destination)

        self.expected_rule = canonical_bytes(self.root / RULE_SOURCE)
        self.expected_rationale = canonical_bytes(self.root / RATIONALE_SOURCE)
        self.expected_other = canonical_bytes(
            self.root / "rules/domains/education/course-purpose.md"
        )
        self.migrate_fixture()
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

    def migrate_fixture(self) -> None:
        document = self.document()
        original = [
            (
                str(item.uid),
                str(item.level),
                str(item.text),
                item.get("rationale"),
                item.active,
                item.normative,
            )
            for item in document
        ]
        with contextlib.chdir(self.root):
            for item in document:
                is_rationale = str(item.uid) == "QAU031"
                item.auto = False
                item.set(
                    "module",
                    RATIONALE_SOURCE if is_rationale else RULE_SOURCE,
                )
                item.set("references", [])
                item.review()
                item.auto = True
                item.save()
        migrated = [
            (
                str(item.uid),
                str(item.level),
                str(item.text),
                item.get("rationale"),
                item.active,
                item.normative,
            )
            for item in self.document()
        ]
        self.assertEqual(migrated, original)
        self.assertTrue(all(not item.references for item in self.document()))

    def run_tool(self, *options: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                sys.executable,
                str(TOOL),
                "--root",
                str(self.root),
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

    def item(self, uid: str):
        return next(item for item in self.document() if str(item.uid) == uid)

    def add_fixture_item(self, level: str, text: str, *, active: bool):
        document = self.document()
        with mock.patch.object(doorstop.settings, "ADDREMOVE_FILES", False):
            with contextlib.chdir(self.root):
                item = document.add_item()
                item.auto = False
                item.set_attributes(
                    {
                        "active": active,
                        "level": level,
                        "module": RULE_SOURCE,
                        "normative": False,
                        "rationale": None,
                        "references": [],
                        "text": text,
                    }
                )
                item.review()
                item.auto = True
                item.save()
        return item

    def clear_outputs(self) -> None:
        for relative in (RULE_SOURCE, RATIONALE_SOURCE, MANIFEST):
            target = self.root / relative
            if target.exists():
                target.unlink()

    def save_item(self, item, **changes) -> None:
        with contextlib.chdir(self.root):
            item.auto = False
            for attribute, value in changes.items():
                item.set(attribute, value)
            item.review()
            item.auto = True
            item.save()

    def generate(self) -> None:
        result = self.run_tool()
        self.assertEqual(result.returncode, 0, result.stderr)

    def manifest_entries(self) -> list[str]:
        return [
            line.split("  ", 1)[1]
            for line in (self.root / MANIFEST).read_text(encoding="utf-8").splitlines()
        ]

    def expected_manifest(self) -> bytes:
        source_paths = [
            path.relative_to(self.root).as_posix()
            for path in (self.root / "requirements").rglob("*")
            if path.is_file()
        ]
        paths = sorted(
            [
                *source_paths,
                "tools/publish_question_requirements.py",
                DEPENDENCIES,
                RULE_SOURCE,
                RATIONALE_SOURCE,
            ]
        )
        lines = []
        for relative in paths:
            data = (self.root / relative).read_bytes().replace(b"\r\n", b"\n")
            digest = hashlib.sha256(data).hexdigest()
            lines.append(f"{digest}  {relative}\n")
        return "".join(lines).encode("utf-8")

    def test_migration_recreates_both_missing_views_from_requirements_alone(self) -> None:
        (self.root / RULE_SOURCE).unlink()
        (self.root / RATIONALE_SOURCE).unlink()
        self.assertFalse((self.root / RULE_SOURCE).exists())
        self.assertFalse((self.root / RATIONALE_SOURCE).exists())

        self.generate()

        rule = (self.root / RULE_SOURCE).read_bytes()
        rationale = (self.root / RATIONALE_SOURCE).read_bytes()
        self.assertEqual(rule, self.expected_rule)
        self.assertEqual(len(rule), 6282)
        self.assertEqual(rationale, self.expected_rationale)
        self.assertEqual(
            canonical_bytes(self.root / "rules/domains/education/course-purpose.md"),
            self.expected_other,
        )

        doc = self.document()
        self.assertEqual([str(item.uid) for item in doc], [f"QAU{i:03}" for i in range(1, 32)])
        explanation_items = [
            item
            for item in doc
            if str(item.uid) in {"QAU024", "QAU025"}
        ]
        self.assertEqual([item.get("rationale") for item in explanation_items], ["QAU031", "QAU031"])
        self.assertEqual(
            [item.get("module") for item in explanation_items],
            [RULE_SOURCE, RULE_SOURCE],
        )
        rationale_item = doc.find_item("QAU031")
        self.assertEqual(rationale_item.get("module"), RATIONALE_SOURCE)
        self.assertFalse(rationale_item.normative)
        self.assertTrue(rationale_item.active)
        self.assertEqual(str(rationale_item.text) + "\n", rationale.decode("utf-8"))

        rationale_file = self.root / RATIONALE_SOURCE
        relative_rule_link = rationale_file.parent / "../../../rules/domains/education/question-authoring.md"
        relative_course_link = rationale_file.parent / "../../../rules/domains/education/course-purpose.md"
        self.assertEqual(relative_rule_link.resolve(), (self.root / RULE_SOURCE).resolve())
        self.assertEqual(
            relative_course_link.resolve(),
            (self.root / "rules/domains/education/course-purpose.md").resolve(),
        )

        check = self.run_tool("--check")
        self.assertEqual(check.returncode, 0, check.stderr)
        self.assertEqual((self.root / MANIFEST).read_bytes(), self.expected_manifest())

    def test_manifest_has_exact_sorted_coverage_and_handles_crlf_checkouts(self) -> None:
        for path in (self.root / "requirements").rglob("*"):
            if path.is_file():
                original = path.read_bytes().replace(b"\r\n", b"\n")
                path.write_bytes(original.replace(b"\n", b"\r\n"))
        self.generate()

        expected = self.expected_manifest()
        manifest = (self.root / MANIFEST).read_bytes()
        self.assertEqual(manifest, expected)
        self.assertFalse(manifest.startswith(b"\xef\xbb\xbf"))
        self.assertTrue(manifest.endswith(b"\n"))
        self.assertFalse(manifest.endswith(b"\n\n"))
        entries = self.manifest_entries()
        self.assertEqual(entries, sorted(entries))
        self.assertEqual(len(entries), len(set(path.casefold() for path in entries)))
        self.assertIn("requirements/.doorstop.yml", entries)
        self.assertIn("requirements/QAU031.yml", entries)
        self.assertIn("tools/publish_question_requirements.py", entries)
        self.assertIn(DEPENDENCIES, entries)
        self.assertIn(RULE_SOURCE, entries)
        self.assertIn(RATIONALE_SOURCE, entries)
        self.assertNotIn("rules/domains/education/course-purpose.md", entries)

        for relative in (RULE_SOURCE, RATIONALE_SOURCE, MANIFEST):
            path = self.root / relative
            normalized = path.read_bytes().replace(b"\r\n", b"\n")
            path.write_bytes(normalized.replace(b"\n", b"\r\n"))
        check = self.run_tool("--check")
        self.assertEqual(check.returncode, 0, check.stderr)

    def test_repeat_generation_is_deterministic_and_does_not_rewrite_equal_files(self) -> None:
        self.generate()
        outputs = (RULE_SOURCE, RATIONALE_SOURCE, MANIFEST)
        before = {relative: (self.root / relative).read_bytes() for relative in outputs}
        with mock.patch.object(projection, "_write_atomic") as write:
            projection.project(self.root)
        write.assert_not_called()
        self.assertEqual(
            {relative: (self.root / relative).read_bytes() for relative in outputs},
            before,
        )

        check = self.run_tool("--check")
        self.assertEqual(check.returncode, 0, check.stderr)

    def test_check_detects_missing_stale_and_hand_edited_outputs_without_writing(self) -> None:
        self.generate()
        for relative in (RULE_SOURCE, RATIONALE_SOURCE, MANIFEST):
            target = self.root / relative
            original = canonical_bytes(target)
            target.unlink()
            result = self.run_tool("--check")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("missing", result.stderr)
            self.assertFalse(target.exists())
            self.generate()
            self.assertEqual(canonical_bytes(target), original)

        for relative in (RULE_SOURCE, RATIONALE_SOURCE):
            target = self.root / relative
            original = canonical_bytes(target)
            target.write_bytes(original + b"\nhand edit\n")
            edited = target.read_bytes()
            result = self.run_tool("--check")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("stale", result.stderr)
            self.assertEqual(target.read_bytes(), edited)
            self.generate()
            self.assertEqual(canonical_bytes(target), original)

        manifest = self.root / MANIFEST
        original_manifest = canonical_bytes(manifest)
        manifest.write_bytes(original_manifest + b"hand edit\n")
        edited_manifest = manifest.read_bytes()
        result = self.run_tool("--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("manifest", result.stderr)
        self.assertEqual(manifest.read_bytes(), edited_manifest)
        self.generate()
        self.assertEqual(canonical_bytes(manifest), original_manifest)

    def test_source_edit_with_unchanged_view_is_detected_by_manifest(self) -> None:
        self.generate()
        rule_before = (self.root / RULE_SOURCE).read_bytes()
        rationale_before = (self.root / RATIONALE_SOURCE).read_bytes()
        manifest_before = (self.root / MANIFEST).read_bytes()

        source = self.root / "requirements" / "QAU001.yml"
        source.write_bytes(source.read_bytes() + b"\n# checksum-only source change\n")
        changed_source = source.read_bytes()
        self.assertEqual((self.root / RULE_SOURCE).read_bytes(), rule_before)
        self.assertEqual((self.root / RATIONALE_SOURCE).read_bytes(), rationale_before)

        result = self.run_tool("--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("manifest", result.stderr)
        self.assertEqual((self.root / RULE_SOURCE).read_bytes(), rule_before)
        self.assertEqual((self.root / RATIONALE_SOURCE).read_bytes(), rationale_before)
        self.assertEqual((self.root / MANIFEST).read_bytes(), manifest_before)
        self.assertEqual(source.read_bytes(), changed_source)

    def test_check_rejects_traversal_and_case_insensitive_duplicate_manifest_paths(self) -> None:
        self.generate()
        manifest = self.root / MANIFEST
        original = canonical_bytes(manifest)
        malformed_manifests = (
            b"0" * 64 + b"  ../outside.txt\n",
            b"0" * 64 + b"  rules/domains/education/question-authoring.md\n"
            + b"1" * 64
            + b"  Rules/domains/education/question-authoring.md\n",
        )
        for malformed in malformed_manifests:
            with self.subTest(manifest=malformed):
                manifest.write_bytes(malformed)
                result = self.run_tool("--check")
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("manifest", result.stderr)
                self.assertEqual(manifest.read_bytes(), malformed)
        manifest.write_bytes(original)

    def test_rationale_only_edit_is_detected_and_regenerated_without_rule_change(self) -> None:
        self.generate()
        rule_before = (self.root / RULE_SOURCE).read_bytes()
        rationale_before = (self.root / RATIONALE_SOURCE).read_bytes()
        item = self.item("QAU031")
        self.save_item(item, text=f"{item.text}\nFixture rationale-only change.")

        result = self.run_tool("--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("stale", result.stderr)
        self.assertEqual((self.root / RULE_SOURCE).read_bytes(), rule_before)
        self.assertEqual((self.root / RATIONALE_SOURCE).read_bytes(), rationale_before)

        self.generate()
        self.assertEqual((self.root / RULE_SOURCE).read_bytes(), rule_before)
        self.assertNotEqual((self.root / RATIONALE_SOURCE).read_bytes(), rationale_before)
        result = self.run_tool("--check")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_added_and_deleted_requirement_files_stale_manifest_coverage(self) -> None:
        self.generate()
        extra = self.root / "requirements" / "notes" / "operator-data.txt"
        extra.parent.mkdir(parents=True)
        extra.write_text("fixture input\n", encoding="utf-8", newline="\n")

        result = self.run_tool("--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("manifest", result.stderr)
        self.generate()
        self.assertIn("requirements/notes/operator-data.txt", self.manifest_entries())

        extra.unlink()
        result = self.run_tool("--check")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("manifest", result.stderr)

    def test_inactive_rule_item_is_omitted_and_rationale_does_not_leak(self) -> None:
        self.add_fixture_item(
            "1.32",
            "FIXTURE_INACTIVE_SENTINEL_6821",
            active=False,
        )
        self.add_fixture_item(
            "1.33",
            "FIXTURE_ACTIVE_SENTINEL_6821",
            active=True,
        )
        rationale = self.item("QAU031")
        marker = "PILOT_RATIONALE_MUST_NOT_LEAK_7F3A"
        self.save_item(rationale, text=f"{rationale.text}\n{marker}")

        self.generate()
        rule = (self.root / RULE_SOURCE).read_bytes()
        rationale_view = (self.root / RATIONALE_SOURCE).read_bytes()
        self.assertNotIn(b"FIXTURE_INACTIVE_SENTINEL_6821", rule)
        self.assertIn(b"FIXTURE_ACTIVE_SENTINEL_6821", rule)
        self.assertNotIn(marker.encode("utf-8"), rule)
        self.assertIn(marker.encode("utf-8"), rationale_view)

    def test_unsafe_module_paths_fail_before_any_output_write(self) -> None:
        self.clear_outputs()
        invalid_values = (
            "",
            "../escape.md",
            "rules/../escape.md",
            "rules\\domains\\education\\question-authoring.md",
            "/absolute.md",
            "C:/absolute.md",
        )
        for invalid in invalid_values:
            with self.subTest(invalid=invalid):
                item = self.item("QAU001")
                self.save_item(item, module=invalid)
                with self.assertRaises(projection.ProjectionError):
                    projection.project(self.root)
                self.assertFalse((self.root / MANIFEST).exists())
                self.assertFalse((self.root / RULE_SOURCE).exists())
                item = self.item("QAU001")
                self.save_item(item, module=RULE_SOURCE)

    def test_unsupported_module_path_fails_before_any_output_write(self) -> None:
        self.clear_outputs()
        try:
            item = self.item("QAU001")
            self.save_item(item, module="rules/domains/education/other.md")

            with self.assertRaisesRegex(
                projection.ProjectionError,
                r"QAU001.*rules/domains/education/other\.md",
            ):
                projection.project(self.root)

            self.assertFalse((self.root / RULE_SOURCE).exists())
            self.assertFalse((self.root / RATIONALE_SOURCE).exists())
            self.assertFalse((self.root / MANIFEST).exists())
        finally:
            item = self.item("QAU001")
            self.save_item(item, module=RULE_SOURCE)

    def test_link_and_unsupported_module_paths_are_rejected(self) -> None:
        self.clear_outputs()
        with mock.patch.object(
            projection,
            "_is_link",
            side_effect=lambda path: Path(path) == self.root.parent,
        ):
            with self.assertRaisesRegex(projection.ProjectionError, "symlink or junction"):
                projection.project(self.root)
        self.assertFalse((self.root / RULE_SOURCE).exists())

        requirement_link = self.root / "requirements" / "QAU001.yml"
        with mock.patch.object(
            projection,
            "_is_link",
            side_effect=lambda path: Path(path) == requirement_link,
        ):
            with self.assertRaisesRegex(projection.ProjectionError, "symlink or junction"):
                projection.project(self.root)
        self.assertFalse((self.root / RULE_SOURCE).exists())

        output_link = self.root / RULE_SOURCE
        with mock.patch.object(
            projection,
            "_is_link",
            side_effect=lambda path: Path(path) == output_link,
        ):
            with self.assertRaisesRegex(projection.ProjectionError, "symlink or junction"):
                projection.project(self.root)
        self.assertFalse(output_link.exists())

        item = self.item("QAU002")
        self.save_item(item, module="rules/domains/Education/question-authoring.md")
        with self.assertRaisesRegex(projection.ProjectionError, "unsupported module path"):
            projection.project(self.root)
        self.assertFalse((self.root / MANIFEST).exists())

    def test_non_utf8_requirement_file_is_rejected_before_writing(self) -> None:
        self.generate()
        before = {
            relative: (self.root / relative).read_bytes()
            for relative in (RULE_SOURCE, RATIONALE_SOURCE, MANIFEST)
        }
        malformed = self.root / "requirements" / "notes" / "invalid.txt"
        malformed.parent.mkdir(parents=True)
        malformed.write_bytes(b"not UTF-8: \xff\n")

        with self.assertRaisesRegex(projection.ProjectionError, "not UTF-8 text"):
            projection.project(self.root)
        self.assertEqual(
            {
                relative: (self.root / relative).read_bytes()
                for relative in (RULE_SOURCE, RATIONALE_SOURCE, MANIFEST)
            },
            before,
        )

    def test_rationale_targets_must_be_same_module_active_nonnormative_and_nonempty(self) -> None:
        cases = (
            ("QAU024", "rationale", "MISSING031", "stable Doorstop UID"),
            ("QAU024", "rationale", "QAU024", "must target rationale/"),
            ("QAU024", "rationale", "QAU002", "must target rationale/"),
        )
        for uid, attribute, value, message in cases:
            with self.subTest(uid=uid, value=value):
                item = self.item(uid)
                old_value = item.get(attribute)
                self.save_item(item, **{attribute: value})
                with self.assertRaisesRegex(projection.ProjectionError, message):
                    projection.project(self.root)
                item = self.item(uid)
                self.save_item(item, **{attribute: old_value})

        target_checks = (
            ("active", False, "must be active"),
            ("normative", True, "must be non-normative"),
            ("text", "", ""),
            ("rationale", "QAU024", "cannot point to another rationale item"),
        )
        for attribute, value, message in target_checks:
            with self.subTest(attribute=attribute):
                item = self.item("QAU031")
                if attribute in {"module", "rationale"}:
                    old_value = item.get(attribute)
                elif attribute == "text":
                    old_value = str(item.text)
                else:
                    old_value = getattr(item, attribute)
                self.save_item(item, **{attribute: value})
                if message:
                    with self.assertRaisesRegex(projection.ProjectionError, message):
                        projection.project(self.root)
                else:
                    with self.assertRaises(projection.ProjectionError):
                        projection.project(self.root)
                item = self.item("QAU031")
                self.save_item(item, **{attribute: old_value})

    def test_doorstop_links_and_invalid_uids_fail_standard_validation(self) -> None:
        item = self.item("QAU001")
        self.save_item(item, links=["MISSING001"])
        with self.assertRaises(projection.ProjectionError):
            projection.project(self.root)
        item = self.item("QAU001")
        self.save_item(item, links=[])

        with self.assertRaises(doorstop.DoorstopError):
            UID("bad").check()

        doorstop_cli = shutil.which("doorstop", path=sysconfig.get_path("scripts"))
        self.assertIsNotNone(doorstop_cli, "Doorstop CLI missing from Python scripts directory")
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

    def test_nonmigrated_rule_file_remains_unchanged(self) -> None:
        before = (self.root / "rules/domains/education/course-purpose.md").read_bytes()
        self.generate()
        self.assertEqual(
            (self.root / "rules/domains/education/course-purpose.md").read_bytes(),
            before,
        )
        self.assertNotIn("rules/domains/education/course-purpose.md", self.manifest_entries())


if __name__ == "__main__":
    unittest.main()
