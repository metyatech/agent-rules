"""Isolated checks for the Doorstop rule-module projection."""

from __future__ import annotations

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
from doorstop.core.types import Level, UID

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "tools" / "publish_question_requirements.py"
DEPENDENCIES = "tools/requirements-doorstop.txt"
MANIFEST = "generated-rules.sha256"
RULE_FIRST = "rules/domains/demo/first.md"
RULE_SECOND = "rules/global/second.md"
RATIONALE_FIRST = "rationale/domains/demo/first.md"
sys.path.insert(0, str(ROOT / "tools"))

import publish_question_requirements as projection  # noqa: E402


class RuleProjectionTests(unittest.TestCase):
    def setUp(self) -> None:
        previous_addremove = doorstop.settings.ADDREMOVE_FILES
        previous_reformat = doorstop.settings.REFORMAT
        doorstop.settings.ADDREMOVE_FILES = False
        doorstop.settings.REFORMAT = False
        self.addCleanup(setattr, doorstop.settings, "ADDREMOVE_FILES", previous_addremove)
        self.addCleanup(setattr, doorstop.settings, "REFORMAT", previous_reformat)

        self.temp = tempfile.TemporaryDirectory(prefix="agent-rules-projection-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "workspace"
        self.root.mkdir()
        requirements = self.root / "requirements"
        requirements.mkdir()
        (requirements / ".doorstop.yml").write_text(
            "settings:\n"
            "  digits: 3\n"
            "  itemformat: yaml\n"
            "  prefix: QAU\n"
            "  sep: ''\n"
            "attributes:\n"
            "  reviewed:\n"
            "    - module\n"
            "    - rationale\n"
            "active: true\n",
            encoding="utf-8",
            newline="\n",
        )
        (requirements / "old-reference.md").write_text(
            "Fixture reference target.\n",
            encoding="utf-8",
            newline="\n",
        )
        tools = self.root / "tools"
        tools.mkdir()
        shutil.copyfile(TOOL, tools / "publish_question_requirements.py")
        shutil.copyfile(ROOT / DEPENDENCIES, tools / "requirements-doorstop.txt")

        self.add_item(
            1,
            RULE_FIRST,
            "# First module\n\n"
            "- First MUST clause with a continuation\n"
            "  that remains inside this item.\n"
            "  - Nested MUST example\n"
            "- Second MUST clause.",
            normative=True,
            rationale="QAU002",
        )
        self.add_item(
            2,
            RATIONALE_FIRST,
            "# Shared rationale\n\n"
            "Reason with a [relative rule link](../../../rules/domains/demo/first.md).",
            normative=False,
        )
        self.add_item(
            3,
            RULE_SECOND,
            "# Second module\n\n- Secondary MUST clause.",
            normative=True,
        )
        self.generate()

    def document(self):
        tree = doorstop.build(cwd=self.root, root=self.root)
        return tree.find_document("QAU")

    def item(self, uid: str):
        return next(item for item in self.document() if str(item.uid) == uid)

    def add_item(
        self,
        number: int,
        module: str,
        text: str,
        *,
        normative: bool,
        active: bool = True,
        rationale: str | None = None,
    ):
        document = self.document()
        item = document.add_item(
            number=number,
            level=Level(f"1.{number}"),
            reorder=False,
        )
        item.load()
        item.auto = False
        item.text = text
        item.active = active
        item.normative = normative
        item.set("module", module)
        item.set("rationale", rationale)
        item.review()
        item.auto = True
        item.save()
        return item

    def save_item(self, uid: str, *, mark_reviewed: bool = True, **changes) -> None:
        item = self.item(uid)
        item.load()
        item.auto = False
        for name, value in changes.items():
            if name in {"module", "rationale", "extra"}:
                item.set(name, value)
            elif name == "level":
                item.level = Level(value)
            else:
                setattr(item, name, value)
        if mark_reviewed:
            item.review()
        item.auto = True
        item.save()

    def run_tool(self, *options: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(TOOL), "--root", str(self.root), *options],
            cwd=self.root,
            capture_output=True,
            text=True,
            check=False,
        )

    def run_cli(self, *options: str) -> subprocess.CompletedProcess[str]:
        doorstop_cli = shutil.which("doorstop", path=sysconfig.get_path("scripts"))
        self.assertIsNotNone(doorstop_cli, "Doorstop CLI missing from active Python environment")
        return subprocess.run(
            [str(doorstop_cli), *options, "-j", str(self.root)],
            cwd=self.root,
            capture_output=True,
            text=True,
            check=False,
        )

    def generate(self) -> None:
        projection.project(self.root)

    def generated_paths(self) -> tuple[str, ...]:
        return (RULE_FIRST, RULE_SECOND, RATIONALE_FIRST, MANIFEST)

    def output_snapshot(self) -> dict[str, bytes]:
        return {
            relative: (self.root / relative).read_bytes()
            for relative in self.generated_paths()
        }

    def manifest_entries(self) -> list[str]:
        return [
            line.split("  ", 1)[1]
            for line in (self.root / MANIFEST).read_text(encoding="utf-8").splitlines()
        ]

    def expected_manifest(self) -> bytes:
        paths = {
            path.relative_to(self.root).as_posix()
            for path in (self.root / "requirements").rglob("*")
            if path.is_file()
        }
        paths.update(
            {
                "tools/publish_question_requirements.py",
                DEPENDENCIES,
                RULE_FIRST,
                RULE_SECOND,
                RATIONALE_FIRST,
            }
        )
        lines = []
        for relative in sorted(paths):
            data = (self.root / relative).read_bytes().replace(b"\r\n", b"\n")
            digest = hashlib.sha256(data).hexdigest()
            lines.append(f"{digest}  {relative}\n")
        return "".join(lines).encode("utf-8")

    def test_dynamic_projection_covers_rule_modules_and_shared_rationale(self) -> None:
        self.assertEqual(
            (self.root / RULE_FIRST).read_bytes(),
            b"# First module\n\n"
            b"- First MUST clause with a continuation\n"
            b"  that remains inside this item.\n"
            b"  - Nested MUST example\n"
            b"- Second MUST clause.\n",
        )
        self.assertEqual(
            (self.root / RULE_SECOND).read_bytes(),
            b"# Second module\n\n- Secondary MUST clause.\n",
        )
        self.assertIn(b"relative rule link", (self.root / RATIONALE_FIRST).read_bytes())
        self.assertNotIn(b"Reason with", (self.root / RULE_FIRST).read_bytes())
        entries = self.manifest_entries()
        self.assertEqual(entries, sorted(entries))
        self.assertEqual(len(entries), len(set(entries)))
        self.assertEqual(
            set(entries),
            {
                "requirements/.doorstop.yml",
                "requirements/QAU001.yml",
                "requirements/QAU002.yml",
                "requirements/QAU003.yml",
                "requirements/old-reference.md",
                DEPENDENCIES,
                "tools/publish_question_requirements.py",
                RULE_FIRST,
                RULE_SECOND,
                RATIONALE_FIRST,
            },
        )
        self.assertEqual((self.root / MANIFEST).read_bytes(), self.expected_manifest())
        self.assertEqual(self.run_tool("--check").returncode, 0)
        strict = self.run_cli("-e", "-F")
        self.assertEqual(strict.returncode, 0, strict.stdout + strict.stderr)

    def test_normative_status_distinguishes_rules_from_context_and_examples(self) -> None:
        module = "rules/domains/demo/normative-status.md"
        self.add_item(
            4,
            module,
            "- Restart the service after changing its configuration.",
            normative=True,
        )
        self.add_item(5, module, "# Example heading", normative=False)
        self.add_item(
            6,
            module,
            "Example command:\n\n```sh\nservice restart\n```",
            normative=False,
        )
        self.add_item(
            7,
            module,
            "This note explains why the service has a restart command.",
            normative=False,
        )

        self.assertTrue(self.item("QAU004").normative)
        self.assertFalse(self.item("QAU005").normative)
        self.assertFalse(self.item("QAU006").normative)
        self.assertFalse(self.item("QAU007").normative)
        self.assertFalse(self.item("QAU002").normative)

    def test_new_module_and_missing_views_recover_from_items(self) -> None:
        new_module = "rules/domains/demo/new-module.md"
        text = (
            "# New module\n\n"
            "- New MUST clause with nested material.\n"
            "  - Nested list clause\n"
            "  ~~~md\n"
            "  # Embedded heading\n"
            "  - Example bullet remains inside the fence\n"
            "  ~~~"
        )
        self.add_item(4, new_module, text, normative=True)
        self.generate()
        expected = (text + "\n").encode("utf-8")
        self.assertEqual((self.root / new_module).read_bytes(), expected)

        for relative in (*self.generated_paths(), new_module):
            (self.root / relative).unlink()
        self.generate()
        self.assertEqual((self.root / new_module).read_bytes(), expected)
        self.assertEqual(self.run_tool("--check").returncode, 0)

    def test_fenced_examples_and_nested_markdown_stay_inside_one_item(self) -> None:
        module = "rules/domains/demo/fenced-example.md"
        text = (
            "# Example module\n\n"
            "Keep this fenced example intact:\n\n"
            "```markdown\n"
            "## Example heading\n\n"
            "- Example list entry\n"
            "```\n\n"
            "- Outside obligation MUST remain separate text.\n"
            "  - Nested explanation stays with it."
        )
        self.add_item(4, module, text, normative=True)
        self.generate()
        self.assertEqual((self.root / module).read_bytes(), (text + "\n").encode("utf-8"))

    def test_generation_is_deterministic_and_check_never_writes(self) -> None:
        before = self.output_snapshot()
        with mock.patch.object(projection, "_write_atomic") as write:
            projection.project(self.root)
            projection.project(self.root, check=True)
        write.assert_not_called()
        self.assertEqual(self.output_snapshot(), before)

    def test_missing_stale_and_hand_edited_views_fail_check_without_writes(self) -> None:
        before = self.output_snapshot()
        target = self.root / RULE_FIRST
        target.unlink()
        with self.assertRaisesRegex(projection.ProjectionError, "missing"):
            projection.project(self.root, check=True)
        self.assertFalse(target.exists())
        self.generate()
        self.assertEqual(self.output_snapshot(), before)

        target.write_bytes(before[RULE_FIRST] + b"hand edit\n")
        edited = target.read_bytes()
        with self.assertRaisesRegex(projection.ProjectionError, "stale"):
            projection.project(self.root, check=True)
        self.assertEqual(target.read_bytes(), edited)
        self.generate()
        self.assertEqual(self.output_snapshot(), before)

        manifest = self.root / MANIFEST
        manifest.write_bytes(before[MANIFEST] + b"hand edit\n")
        edited_manifest = manifest.read_bytes()
        with self.assertRaisesRegex(projection.ProjectionError, "manifest"):
            projection.project(self.root, check=True)
        self.assertEqual(manifest.read_bytes(), edited_manifest)
        self.generate()
        self.assertEqual(self.output_snapshot(), before)

    def test_manifest_exact_coverage_and_crlf_normalization(self) -> None:
        note = self.root / "requirements/notes/operator-data.txt"
        note.parent.mkdir()
        note.write_text("fixture input\n", encoding="utf-8", newline="\n")
        for path in (self.root / "requirements").rglob("*"):
            if path.is_file():
                data = path.read_bytes().replace(b"\r\n", b"\n")
                path.write_bytes(data.replace(b"\n", b"\r\n"))

        self.generate()
        entries = self.manifest_entries()
        self.assertEqual(entries, sorted(entries))
        self.assertEqual(len(entries), len(set(path.casefold() for path in entries)))
        self.assertIn("requirements/.doorstop.yml", entries)
        self.assertIn("requirements/QAU003.yml", entries)
        self.assertIn("requirements/notes/operator-data.txt", entries)
        self.assertIn(RULE_FIRST, entries)
        self.assertIn(RULE_SECOND, entries)
        self.assertIn(RATIONALE_FIRST, entries)
        self.assertEqual((self.root / MANIFEST).read_bytes(), self.expected_manifest())
        manifest = (self.root / MANIFEST).read_bytes()
        self.assertFalse(manifest.startswith(b"\xef\xbb\xbf"))
        self.assertTrue(manifest.endswith(b"\n"))
        self.assertFalse(manifest.endswith(b"\n\n"))

        for relative in self.generated_paths():
            path = self.root / relative
            data = path.read_bytes().replace(b"\r\n", b"\n")
            path.write_bytes(data.replace(b"\n", b"\r\n"))
        self.assertEqual(self.run_tool("--check").returncode, 0)

    def test_requirement_change_requires_manifest_update_without_view_write(self) -> None:
        before = self.output_snapshot()
        source = self.root / "requirements/QAU001.yml"
        source.write_bytes(source.read_bytes() + b"\n# checksum-only fixture change\n")
        changed = source.read_bytes()
        with self.assertRaisesRegex(projection.ProjectionError, "manifest"):
            projection.project(self.root, check=True)
        self.assertEqual(self.output_snapshot(), before)
        self.assertEqual(source.read_bytes(), changed)
        self.generate()
        self.assertEqual((self.root / RULE_FIRST).read_bytes(), before[RULE_FIRST])
        self.assertEqual((self.root / MANIFEST).read_bytes(), self.expected_manifest())

    def test_rationale_edit_regenerates_only_the_shared_rationale_view(self) -> None:
        before = self.output_snapshot()
        self.save_item("QAU002", text="# Shared rationale\n\nUpdated fixture reasoning.")
        with self.assertRaisesRegex(projection.ProjectionError, "stale"):
            projection.project(self.root, check=True)
        self.assertEqual(self.output_snapshot(), before)

        self.generate()
        self.assertEqual((self.root / RULE_FIRST).read_bytes(), before[RULE_FIRST])
        self.assertNotEqual((self.root / RATIONALE_FIRST).read_bytes(), before[RATIONALE_FIRST])
        self.assertEqual((self.root / MANIFEST).read_bytes(), self.expected_manifest())

    def test_extra_markdown_and_missing_last_item_fail_without_writes(self) -> None:
        before = self.output_snapshot()
        orphan = self.root / "rules/domains/demo/orphan.md"
        orphan.write_text("# Unmanaged\n", encoding="utf-8", newline="\n")
        with self.assertRaisesRegex(projection.ProjectionError, "unmanaged Markdown"):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)
        orphan.unlink()

        (self.root / "requirements/QAU003.yml").unlink()
        with self.assertRaisesRegex(projection.ProjectionError, "unmanaged Markdown"):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)

    def test_module_move_requires_coordinated_removal(self) -> None:
        before = self.output_snapshot()
        self.save_item("QAU003", module="rules/global/moved.md")
        with self.assertRaisesRegex(projection.ProjectionError, "unmanaged Markdown"):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)

    def test_invalid_and_case_colliding_modules_fail_without_writes(self) -> None:
        before = self.output_snapshot()
        for value in (
            "",
            "../escape.md",
            "rules/../escape.md",
            "rules\\domains\\demo\\first.md",
            "/absolute.md",
            "C:/absolute.md",
            "rules/other/file.md",
            "rules/domains/demo/",
            "rules/global/CON.md",
            "rules/global/COM1.md",
            "rules/global/trailing-dot.md.",
            "rules/global/wildcard?.md",
        ):
            with self.subTest(module=value):
                self.save_item("QAU003", module=value)
                with self.assertRaises(projection.ProjectionError):
                    projection.project(self.root)
                self.assertEqual(self.output_snapshot(), before)
                self.save_item("QAU003", module=RULE_SECOND)

        self.save_item("QAU003", module="rules/domains/DEMO/first.md")
        with self.assertRaisesRegex(projection.ProjectionError, "module path collision"):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)

    def test_unrecognized_and_malformed_item_files_fail_without_writes(self) -> None:
        before = self.output_snapshot()
        alias = self.root / "requirements/QAU004.yaml"
        shutil.copyfile(self.root / "requirements/QAU003.yml", alias)
        with self.assertRaises((projection.ProjectionError, doorstop.DoorstopError)):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)
        alias.unlink()

        malformed = self.root / "requirements/QAU004.yml"
        malformed.write_bytes(b"\xff malformed\n")
        with self.assertRaises((projection.ProjectionError, doorstop.DoorstopError, UnicodeError)):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)

    def test_non_utf8_manifest_input_fails_without_writes(self) -> None:
        before = self.output_snapshot()
        malformed = self.root / "requirements/notes/invalid.txt"
        malformed.parent.mkdir()
        malformed.write_bytes(b"invalid UTF-8: \xff\n")
        with self.assertRaisesRegex(projection.ProjectionError, "not UTF-8 text"):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)

    def test_rationale_pointers_targets_and_orphans(self) -> None:
        before = self.output_snapshot()
        for value in ("QAU999", "QAU003"):
            with self.subTest(pointer=value):
                self.save_item("QAU001", rationale=value)
                with self.assertRaises(projection.ProjectionError):
                    projection.project(self.root)
                self.assertEqual(self.output_snapshot(), before)
                self.save_item("QAU001", rationale="QAU002")

        self.save_item("QAU001", rationale=None)
        with self.assertRaisesRegex(projection.ProjectionError, "orphan rationale"):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)
        self.save_item("QAU001", rationale="QAU002")

        cases = (
            ("active", False, "must be active"),
            ("normative", True, "must be non-normative"),
            ("text", " ", "must have nonempty text"),
        )
        for attribute, value, message in cases:
            with self.subTest(attribute=attribute):
                self.save_item("QAU002", **{attribute: value})
                with self.assertRaisesRegex(projection.ProjectionError, message):
                    projection.project(self.root)
                self.assertEqual(self.output_snapshot(), before)
                if attribute == "text":
                    self.save_item(
                        "QAU002",
                        text=(
                            "# Shared rationale\n\n"
                            "Reason with a [relative rule link](../../../rules/domains/demo/first.md)."
                        ),
                    )
                else:
                    self.save_item("QAU002", active=True, normative=False)

        self.save_item("QAU002", rationale="QAU001")
        with self.assertRaisesRegex(projection.ProjectionError, "cannot point to another rationale"):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)

    def test_inactive_items_are_omitted_and_all_inactive_module_fails(self) -> None:
        inactive = "INACTIVE_FIXTURE_SENTINEL_7862"
        self.add_item(4, RULE_SECOND, f"- {inactive}", normative=False, active=False)
        self.generate()
        second = (self.root / RULE_SECOND).read_bytes()
        self.assertNotIn(inactive.encode("utf-8"), second)
        self.assertIn(b"Secondary MUST clause", second)

        self.add_item(
            5,
            "rules/domains/demo/all-inactive.md",
            "- Inactive only",
            normative=False,
            active=False,
        )
        with self.assertRaisesRegex(projection.ProjectionError, "module has no active items"):
            projection.project(self.root)

    def test_review_stamp_and_official_cli_review(self) -> None:
        item = self.add_item(
            4,
            "rules/domains/demo/new-module.md",
            "- A new MUST clause.",
            normative=True,
        )
        self.assertTrue(item.reviewed)
        self.save_item(
            "QAU004",
            mark_reviewed=False,
            module="rules/domains/demo/reviewed-module.md",
        )
        self.assertFalse(self.item("QAU004").reviewed)

        result = self.run_cli("-f", "review", "QAU004")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(self.item("QAU004").reviewed)

    def test_duplicate_levels_and_custom_attributes_fail_without_writes(self) -> None:
        before = self.output_snapshot()
        self.save_item("QAU003", level="1.1")
        with self.assertRaises(projection.ProjectionError):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)
        self.save_item("QAU003", level="1.3")

        self.save_item("QAU003", extra="unsupported")
        with self.assertRaisesRegex(projection.ProjectionError, "unsupported custom attributes"):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)

    def test_legacy_refs_and_invalid_links_fail(self) -> None:
        before = self.output_snapshot()
        self.save_item("QAU003", ref="old-reference.md")
        with self.assertRaisesRegex(projection.ProjectionError, "legacy Doorstop ref"):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)
        self.save_item("QAU003", ref="")

        self.save_item("QAU003", links=["QAU999"])
        with self.assertRaises(projection.ProjectionError):
            projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)

    def test_linked_roots_inputs_and_outputs_are_rejected(self) -> None:
        before = self.output_snapshot()
        requirement_link = self.root / "requirements/QAU001.yml"
        with mock.patch.object(
            projection,
            "_is_link",
            side_effect=lambda path: Path(path) == requirement_link,
        ):
            with self.assertRaisesRegex(projection.ProjectionError, "symlink or junction"):
                projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)

        output_path = self.root / RULE_FIRST
        with mock.patch.object(
            projection,
            "_is_link",
            side_effect=lambda path: Path(path) == output_path,
        ):
            with self.assertRaisesRegex(projection.ProjectionError, "symlink or junction"):
                projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)

        with mock.patch.object(
            projection,
            "_is_link",
            side_effect=lambda path: Path(path) == self.root.parent,
        ):
            with self.assertRaisesRegex(projection.ProjectionError, "symlink or junction"):
                projection.project(self.root)
        self.assertEqual(self.output_snapshot(), before)

    def test_manifest_traversal_and_case_collisions_are_rejected(self) -> None:
        manifest = self.root / MANIFEST
        original = manifest.read_bytes()
        malformed = (
            b"0" * 64 + b"  ../outside.txt\n",
            b"0" * 64 + b"  rules/domains/demo/first.md\n"
            + b"1" * 64
            + b"  Rules/domains/demo/first.md\n",
        )
        for data in malformed:
            manifest.write_bytes(data)
            with self.assertRaisesRegex(projection.ProjectionError, "manifest"):
                projection.project(self.root, check=True)
            self.assertEqual(manifest.read_bytes(), data)
        manifest.write_bytes(original)

    def test_doorstop_uid_and_duplicate_file_validation(self) -> None:
        with self.assertRaises(doorstop.DoorstopError):
            UID("bad").check()
        result = self.run_cli("-e", "-F")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

        duplicate = self.root / "requirements/QAU001.yaml"
        shutil.copyfile(self.root / "requirements/QAU001.yml", duplicate)
        result = self.run_cli("-e", "-F")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("QAU001", result.stdout + result.stderr)
        duplicate.unlink()


if __name__ == "__main__":
    unittest.main()
