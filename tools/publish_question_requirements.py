"""Project one selected Doorstop module to compact Markdown."""

from __future__ import annotations

import argparse
import os
import sys
import tempfile
from pathlib import Path, PurePosixPath

import doorstop

DOORSTOP_VERSION = "3.2"
DOCUMENT_PREFIX = "QAU"
CUSTOM_ATTRIBUTES = {"module", "rationale"}


class ProjectionError(ValueError):
    """Raised when a requirements document cannot be safely projected."""


def _is_link(path: Path) -> bool:
    return path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction())


def _safe_relative(value: object, *, name: str) -> PurePosixPath:
    if not isinstance(value, str) or not value:
        raise ProjectionError(f"{name} must be a nonempty repository-relative path")
    if "\\" in value or ":" in value:
        raise ProjectionError(f"{name} must use canonical forward-slash paths: {value!r}")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
        raise ProjectionError(f"{name} escapes its allowed root: {value!r}")
    if path.as_posix() != value or len(path.parts) < 2 or path.suffix != ".md":
        raise ProjectionError(f"{name} is not a canonical Markdown path: {value!r}")
    return path


def _module_path(value: object) -> PurePosixPath:
    path = _safe_relative(value, name="module")
    if path.parts[0] not in {"domains", "global"}:
        raise ProjectionError(f"module must be underneath rules/: {value!r}")
    return path


def _path_under(root: Path, relative: PurePosixPath, *, name: str) -> Path:
    target = root.joinpath(*relative.parts)
    current = root
    if _is_link(current):
        raise ProjectionError(f"{name} root is a symlink or junction: {current}")
    for part in relative.parts:
        current = current / part
        if _is_link(current):
            raise ProjectionError(f"{name} contains a symlink or junction: {current}")
    try:
        target.resolve(strict=False).relative_to(root.resolve())
    except ValueError as error:
        raise ProjectionError(f"{name} escapes its allowed root: {target}") from error
    return target


def _assert_no_link_ancestors(path: Path) -> None:
    current = path
    while True:
        if _is_link(current):
            raise ProjectionError(f"output path contains a symlink or junction: {current}")
        if current.parent == current:
            return
        current = current.parent


def _canonical_lf(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n")


def _item_source(item) -> PurePosixPath:
    if item.ref:
        raise ProjectionError(f"{item.uid} uses legacy ref; use a Doorstop references entry")
    references = item.references
    if not isinstance(references, list) or len(references) != 1:
        raise ProjectionError(f"{item.uid} must have one Doorstop source reference")
    reference = references[0]
    if reference.get("type", "file") != "file" or "keyword" in reference:
        raise ProjectionError(f"{item.uid} must reference its source file by path")
    return _safe_relative(reference.get("path"), name=f"source reference on {item.uid}")


def _build_document(root: Path):
    tree = doorstop.build(cwd=root, root=root)
    document = tree.find_document(DOCUMENT_PREFIX)
    if document is None:
        raise ProjectionError(f"Doorstop document {DOCUMENT_PREFIX} was not found under {root}")
    if not tree.validate():
        raise ProjectionError("Doorstop validation failed")
    return document


def _validate_items(root: Path, document, selected_module: PurePosixPath):
    items = list(document)
    if not items:
        raise ProjectionError("Doorstop document is empty")

    by_uid = {}
    module_spellings = {}
    levels = set()
    sources = {}
    modules = {}
    for item in items:
        uid = str(item.uid)
        if uid in by_uid:
            raise ProjectionError(f"duplicate Doorstop UID: {uid}")
        by_uid[uid] = item

        unexpected = set(item.extended) - CUSTOM_ATTRIBUTES
        if unexpected:
            raise ProjectionError(f"unsupported custom attributes on {uid}: {sorted(unexpected)}")

        module = _module_path(item.get("module"))
        modules[uid] = module
        folded = module.as_posix().casefold()
        prior = module_spellings.setdefault(folded, module.as_posix())
        if prior != module.as_posix():
            raise ProjectionError(f"module path collision: {prior!r} and {module.as_posix()!r}")

        level = str(item.level)
        if level in levels:
            raise ProjectionError(f"duplicate Doorstop level: {level}")
        levels.add(level)

        source = _item_source(item)
        expected_rule = PurePosixPath("rules", *module.parts)
        expected_rationale = PurePosixPath("rationale", *module.parts)
        if source not in {expected_rule, expected_rationale}:
            raise ProjectionError(
                f"source reference on {uid} must be exactly {expected_rule} or {expected_rationale}"
            )
        source_path = _path_under(root, source, name=f"source reference on {uid}")
        if not source_path.is_file():
            raise ProjectionError(f"source reference on {uid} is not an existing regular file: {source}")
        if source == expected_rationale and item.normative:
            raise ProjectionError(f"rationale source item {uid} must be non-normative")
        sources[uid] = source

    for item in items:
        uid = str(item.uid)
        rationale = item.get("rationale")
        module = modules[uid]
        expected_rule = PurePosixPath("rules", *module.parts)
        expected_rationale = PurePosixPath("rationale", *module.parts)
        source = sources[uid]
        if source == expected_rationale and rationale is not None:
            raise ProjectionError(f"rationale source item {uid} cannot point to another rationale item")
        if rationale is None:
            continue
        if source != expected_rule:
            raise ProjectionError(f"only a rule-source item may have a rationale reference: {uid}")
        if not isinstance(rationale, str) or rationale not in by_uid:
            raise ProjectionError(f"rationale on {item.uid} must reference a stable Doorstop UID")
        target = by_uid[rationale]
        if modules[rationale] != module:
            raise ProjectionError(f"rationale reference on {item.uid} points to a different module")
        if sources[rationale] != expected_rationale:
            raise ProjectionError(f"rationale reference on {item.uid} does not point to its rationale source")
        if not target.active:
            raise ProjectionError(f"rationale target {rationale} must be active")
        if target.normative:
            raise ProjectionError(f"rationale target {rationale} must be non-normative")
        if not str(target.text).strip():
            raise ProjectionError(f"rationale target {rationale} must have nonempty text")

    rule_source = PurePosixPath("rules", *selected_module.parts)
    rationale_source = PurePosixPath("rationale", *selected_module.parts)
    all_rule_items = []
    for item in items:
        if item.get("module") != selected_module.as_posix():
            continue
        source = sources[str(item.uid)]
        if source == rule_source:
            all_rule_items.append(item)
        elif source != rationale_source:
            raise ProjectionError(f"item {item.uid} has an unrecognized source for this module")

    active_items = [item for item in all_rule_items if item.active]
    if not active_items:
        raise ProjectionError(f"module has no active rule items: {selected_module.as_posix()}")
    return all_rule_items, active_items


def _separator(previous, current) -> str:
    previous_text = str(previous.text)
    current_text = str(current.text)
    if previous_text.startswith("- ") and current_text.startswith("- "):
        if previous.normative == current.normative:
            return "\n"
    return "\n\n"


def _render(all_items, active_items) -> bytes:
    ordered_all = sorted(all_items, key=lambda item: item.level)
    ordered_active = sorted(active_items, key=lambda item: item.level)
    positions = {str(item.uid): index for index, item in enumerate(ordered_all)}

    output = ""
    previous = None
    for item in ordered_active:
        body = str(item.text)
        if not body:
            raise ProjectionError(f"active item has empty text: {item.uid}")
        if previous is not None:
            previous_index = positions[str(previous.uid)]
            current_index = positions[str(item.uid)]
            inactive_between = any(
                not entry.active for entry in ordered_all[previous_index + 1 : current_index]
            )
            output += "\n\n" if inactive_between else _separator(previous, item)
        output += body
        previous = item

    return (output + "\n").encode("utf-8")


def _target_path(output_root: Path, module: PurePosixPath) -> Path:
    return _path_under(output_root, PurePosixPath("rules", *module.parts), name="output module")


def _write_atomic(target: Path, data: bytes) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=target.parent,
            prefix=f".{target.name}.",
            suffix=".tmp",
            delete=False,
        ) as stream:
            temp_name = stream.name
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, target)
    finally:
        if temp_name is not None and os.path.exists(temp_name):
            os.unlink(temp_name)


def project(root: Path, module_value: str, output_dir: Path, check: bool) -> bool:
    if doorstop.__version__ != DOORSTOP_VERSION:
        raise ProjectionError(f"Doorstop {DOORSTOP_VERSION} is required; found {doorstop.__version__}")
    module = _module_path(module_value)
    root = root.resolve(strict=True)
    output_root = output_dir.absolute()
    _assert_no_link_ancestors(output_root)

    document = _build_document(root)
    all_items, active_items = _validate_items(root, document, module)
    generated = _render(all_items, active_items)

    if check:
        if not output_root.exists():
            raise ProjectionError(f"output directory does not exist: {output_root}")
        target = _target_path(output_root, module)
        if not target.is_file():
            raise ProjectionError(f"generated module is missing: {target}")
        if _canonical_lf(target.read_bytes()) != generated:
            raise ProjectionError(f"generated module is stale: {target}")
        return False

    output_root.mkdir(parents=True, exist_ok=True)
    target = _target_path(output_root, module)
    _write_atomic(target, generated)
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Project one explicitly selected Doorstop module to compact Markdown. "
            "Requires Doorstop 3.2 in the current Python environment."
        ),
        epilog=(
            "Example: python tools/publish_question_requirements.py "
            "--module domains/education/question-authoring.md --output-dir <isolated-output>\n"
            "Check the canonical file without writing: add --check --output-dir ."
        ),
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="workspace root containing requirements/ and rules/",
    )
    parser.add_argument(
        "--module",
        required=True,
        help="one module path under rules/, such as domains/education/question-authoring.md",
    )
    parser.add_argument(
        "--output-dir",
        required=True,
        type=Path,
        help="output workspace root; the module is written under rules/ below it",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="compare the selected output file without writing",
    )
    args = parser.parse_args(argv)

    try:
        wrote = project(args.root, args.module, args.output_dir, args.check)
    except (OSError, ProjectionError, doorstop.DoorstopError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    if args.check:
        print(f"current: rules/{args.module}")
    elif wrote:
        relative = Path("rules", *_module_path(args.module).parts)
        print(f"wrote: {args.output_dir / relative}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
