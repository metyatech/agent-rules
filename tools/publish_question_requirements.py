"""Generate the migrated question-authoring rule and rationale views."""

from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys
import tempfile
from pathlib import Path, PurePosixPath

import doorstop

DOORSTOP_VERSION = "3.2"
DOCUMENT_PREFIX = "QAU"
RULE_MODULE = PurePosixPath("rules/domains/education/question-authoring.md")
RATIONALE_MODULE = PurePosixPath("rationale/domains/education/question-authoring.md")
MANIFEST_PATH = PurePosixPath("generated-rules.sha256")
REQUIREMENTS_PATH = PurePosixPath("requirements")
GENERATOR_PATH = PurePosixPath("tools/publish_question_requirements.py")
DEPENDENCIES_PATH = PurePosixPath("tools/requirements-doorstop.txt")
MANAGED_MODULES = (RULE_MODULE, RATIONALE_MODULE)
_SHA256_LINE = re.compile(r"([0-9a-f]{64})  (.+)\Z")


class ProjectionError(ValueError):
    """Raised when the managed requirements cannot be safely projected."""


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
    if path.parts[0] not in {"rules", "rationale"}:
        raise ProjectionError(f"module must be underneath rules/ or rationale/: {value!r}")
    return path


def _path_under(root: Path, relative: PurePosixPath, *, name: str) -> Path:
    target = root.joinpath(*relative.parts)
    if _is_link(root):
        raise ProjectionError(f"{name} root is a symlink or junction: {root}")
    current = root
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
            raise ProjectionError(f"path contains a symlink or junction: {current}")
        if current.parent == current:
            return
        current = current.parent


def _canonical_lf(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n")


def _module_for(item) -> PurePosixPath:
    return _module_path(item.get("module"))


def _build_document(root: Path):
    previous_reformat = doorstop.settings.REFORMAT
    previous_addremove = doorstop.settings.ADDREMOVE_FILES
    doorstop.settings.REFORMAT = False
    doorstop.settings.ADDREMOVE_FILES = False
    try:
        tree = doorstop.build(cwd=root, root=root)
        document = tree.find_document(DOCUMENT_PREFIX)
        if document is None:
            raise ProjectionError(f"Doorstop document {DOCUMENT_PREFIX} was not found under {root}")
        if not tree.validate():
            raise ProjectionError("Doorstop validation failed")
        return document, list(document)
    finally:
        doorstop.settings.REFORMAT = previous_reformat
        doorstop.settings.ADDREMOVE_FILES = previous_addremove


def _validate_items(document, items=None):
    items = list(document) if items is None else items
    if not items:
        raise ProjectionError("Doorstop document is empty")

    by_uid = {}
    module_spellings = {}
    levels = set()
    modules = {}
    for item in items:
        uid = str(item.uid)
        if uid in by_uid:
            raise ProjectionError(f"duplicate Doorstop UID: {uid}")
        by_uid[uid] = item

        unexpected = set(item.extended) - {"module", "rationale"}
        if unexpected:
            raise ProjectionError(f"unsupported custom attributes on {uid}: {sorted(unexpected)}")

        module = _module_for(item)
        if module not in MANAGED_MODULES:
            raise ProjectionError(
                f"{uid} uses unsupported module path: {module.as_posix()}"
            )
        modules[uid] = module
        spelling = module.as_posix()
        folded = spelling.casefold()
        prior = module_spellings.setdefault(folded, spelling)
        if prior != spelling:
            raise ProjectionError(f"module path collision: {prior!r} and {spelling!r}")

        level = str(item.level)
        if level in levels:
            raise ProjectionError(f"duplicate Doorstop level: {level}")
        levels.add(level)

        if item.ref:
            raise ProjectionError(f"{uid} uses a legacy Doorstop ref")
        if item.references:
            raise ProjectionError(f"{uid} has a file reference; module is the output path")

        if module.parts[0] == "rationale":
            if item.normative:
                raise ProjectionError(f"rationale item {uid} must be non-normative")
            if item.get("rationale") is not None:
                raise ProjectionError(f"rationale item {uid} cannot point to another rationale item")

    for item in items:
        uid = str(item.uid)
        module = modules[uid]
        rationale = item.get("rationale")
        if module.parts[0] == "rationale" or rationale is None:
            continue
        if not isinstance(rationale, str) or rationale not in by_uid:
            raise ProjectionError(f"rationale on {uid} must reference a stable Doorstop UID")

        target = by_uid[rationale]
        target_module = modules[rationale]
        expected_target = PurePosixPath("rationale", *module.parts[1:])
        if module.parts[0] != "rules":
            raise ProjectionError(f"only a rule item may have a rationale reference: {uid}")
        if target_module != expected_target:
            raise ProjectionError(
                f"rationale reference on {uid} must target {expected_target.as_posix()}"
            )
        if not target.active:
            raise ProjectionError(f"rationale target {rationale} must be active")
        if target.normative:
            raise ProjectionError(f"rationale target {rationale} must be non-normative")
        if not str(target.text).strip():
            raise ProjectionError(f"rationale target {rationale} must have nonempty text")

    for module in MANAGED_MODULES:
        module_items = [item for item in items if modules[str(item.uid)] == module]
        active = [item for item in module_items if item.active]
        if not active:
            raise ProjectionError(f"module has no active items: {module.as_posix()}")
        for item in active:
            if not str(item.text).strip():
                raise ProjectionError(f"active item has empty text: {item.uid}")

    return items, modules


def _separator(previous, current) -> str:
    previous_text = str(previous.text)
    current_text = str(current.text)
    if previous_text.startswith("- ") and current_text.startswith("- "):
        if previous.normative == current.normative:
            return "\n"
    return "\n\n"


def _render(items) -> bytes:
    ordered = sorted(items, key=lambda item: item.level)
    active = [item for item in ordered if item.active]
    if not active:
        raise ProjectionError("cannot render a module without active items")

    positions = {str(item.uid): index for index, item in enumerate(ordered)}
    output = ""
    previous = None
    for item in active:
        body = str(item.text)
        if not body:
            raise ProjectionError(f"active item has empty text: {item.uid}")
        if previous is not None:
            previous_index = positions[str(previous.uid)]
            current_index = positions[str(item.uid)]
            inactive_between = any(
                not entry.active for entry in ordered[previous_index + 1 : current_index]
            )
            output += "\n\n" if inactive_between else _separator(previous, item)
        output += body
        previous = item

    rendered = _canonical_lf((output + "\n").encode("utf-8"))
    if rendered.startswith(b"\xef\xbb\xbf") or b"\r" in rendered:
        raise ProjectionError("generated Markdown must use UTF-8 without a BOM and LF line endings")
    return rendered


def _safe_manifest_path(value: str) -> PurePosixPath:
    if not value or "\\" in value or ":" in value:
        raise ProjectionError(f"manifest path is not canonical: {value!r}")
    path = PurePosixPath(value)
    if (
        path.is_absolute()
        or path.as_posix() != value
        or any(part in {"", ".", ".."} for part in path.parts)
    ):
        raise ProjectionError(f"manifest path escapes the repository: {value!r}")
    return path


def _walk_requirement_files(root: Path) -> list[PurePosixPath]:
    directory = _path_under(root, REQUIREMENTS_PATH, name="requirements")
    if not directory.is_dir():
        raise ProjectionError("requirements/ is missing or is not a directory")

    files = []

    def visit(current: Path) -> None:
        for entry in sorted(current.iterdir(), key=lambda path: path.name):
            if _is_link(entry):
                raise ProjectionError(f"requirements contains a symlink or junction: {entry}")
            if entry.is_dir():
                visit(entry)
            elif entry.is_file():
                relative = PurePosixPath(entry.relative_to(root).as_posix())
                _safe_manifest_path(relative.as_posix())
                files.append(relative)
            else:
                raise ProjectionError(f"requirements contains a non-regular entry: {entry}")

    visit(directory)
    return sorted(files, key=lambda path: path.as_posix())


def _read_regular_file(root: Path, relative: PurePosixPath) -> bytes:
    path = _path_under(root, relative, name=relative.as_posix())
    if not path.is_file():
        raise ProjectionError(f"required regular file is missing: {relative.as_posix()}")
    return path.read_bytes()


def _manifest_bytes(root: Path, generated: dict[PurePosixPath, bytes]) -> bytes:
    paths = _walk_requirement_files(root)
    paths.extend((GENERATOR_PATH, DEPENDENCIES_PATH, *MANAGED_MODULES))
    path_spellings = {}
    contents = {}

    for relative in paths:
        spelling = relative.as_posix()
        _safe_manifest_path(spelling)
        folded = spelling.casefold()
        prior = path_spellings.setdefault(folded, spelling)
        if prior != spelling:
            raise ProjectionError(f"case-insensitive manifest path collision: {prior!r} and {spelling!r}")
        if relative in generated:
            contents[relative] = generated[relative]
        else:
            contents[relative] = _read_regular_file(root, relative)

    lines = []
    for relative in sorted(contents, key=lambda path: path.as_posix()):
        canonical = _canonical_lf(contents[relative])
        try:
            canonical.decode("utf-8")
        except UnicodeDecodeError as error:
            raise ProjectionError(f"manifest input is not UTF-8 text: {relative.as_posix()}") from error
        digest = hashlib.sha256(canonical).hexdigest()
        lines.append(f"{digest}  {relative.as_posix()}\n")
    return "".join(lines).encode("utf-8")


def _validate_manifest(data: bytes, expected: bytes) -> None:
    normalized = _canonical_lf(data)
    if b"\r" in normalized:
        raise ProjectionError("manifest has invalid line endings")
    try:
        text = normalized.decode("utf-8")
    except UnicodeDecodeError as error:
        raise ProjectionError("manifest is not UTF-8") from error
    if text.startswith("\ufeff") or not text.endswith("\n") or text.endswith("\n\n"):
        raise ProjectionError("manifest must have one terminal LF and no BOM")

    lines = text[:-1].split("\n")
    parsed_paths = []
    seen = {}
    for line in lines:
        match = _SHA256_LINE.fullmatch(line)
        if match is None:
            raise ProjectionError(f"malformed checksum manifest line: {line!r}")
        path = _safe_manifest_path(match.group(2))
        spelling = path.as_posix()
        folded = spelling.casefold()
        prior = seen.setdefault(folded, spelling)
        if prior != spelling:
            raise ProjectionError(f"case-insensitive manifest path collision: {prior!r} and {spelling!r}")
        parsed_paths.append(spelling)
    if parsed_paths != sorted(parsed_paths) or len(set(parsed_paths)) != len(parsed_paths):
        raise ProjectionError("manifest paths must be unique and lexicographically sorted")
    if normalized != expected:
        raise ProjectionError("checksum manifest is stale or has incorrect coverage")


def _validate_output_path(root: Path, relative: PurePosixPath) -> Path:
    target = root.joinpath(*relative.parts)
    current = root
    if _is_link(root):
        raise ProjectionError(f"output root is a symlink or junction: {root}")
    for index, part in enumerate(relative.parts):
        current = current / part
        if _is_link(current):
            raise ProjectionError(f"output path contains a symlink or junction: {current}")
        if current.exists():
            is_parent = index < len(relative.parts) - 1
            if is_parent and not current.is_dir():
                raise ProjectionError(f"output parent is not a directory: {current}")
            if not is_parent and not current.is_file():
                raise ProjectionError(f"output target is not a regular file: {current}")
    try:
        target.resolve(strict=False).relative_to(root.resolve())
    except ValueError as error:
        raise ProjectionError(f"output path escapes its root: {target}") from error
    return target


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


def project(root: Path, check: bool = False) -> bool:
    if doorstop.__version__ != DOORSTOP_VERSION:
        raise ProjectionError(f"Doorstop {DOORSTOP_VERSION} is required; found {doorstop.__version__}")
    root = Path(root).absolute()
    if not root.is_dir() or _is_link(root):
        raise ProjectionError(f"repository root is missing or is a symlink or junction: {root}")
    _assert_no_link_ancestors(root)

    # Reject links before Doorstop enumerates inputs, then use its standard model validation.
    requirement_files = _walk_requirement_files(root)
    if not requirement_files:
        raise ProjectionError("requirements/ contains no regular files")
    document, items = _build_document(root)
    items, modules = _validate_items(document, items)

    generated = {}
    for module in MANAGED_MODULES:
        module_items = [item for item in items if modules[str(item.uid)] == module]
        generated[module] = _render(module_items)

    manifest = _manifest_bytes(root, generated)
    expected = {**generated, MANIFEST_PATH: manifest}
    targets = {
        relative: _validate_output_path(root, relative)
        for relative in expected
    }

    if check:
        for relative, data in expected.items():
            target = targets[relative]
            if not target.is_file():
                raise ProjectionError(f"generated output is missing: {relative.as_posix()}")
            actual = target.read_bytes()
            if relative == MANIFEST_PATH:
                _validate_manifest(actual, data)
            elif _canonical_lf(actual) != data:
                raise ProjectionError(f"generated output is stale: {relative.as_posix()}")
        return False

    # Keep byte-identical views in place; update the manifest only after both views.
    for relative in MANAGED_MODULES:
        target = targets[relative]
        if not target.is_file() or _canonical_lf(target.read_bytes()) != generated[relative]:
            _write_atomic(target, generated[relative])
    manifest_target = targets[MANIFEST_PATH]
    if not manifest_target.is_file() or _canonical_lf(manifest_target.read_bytes()) != manifest:
        _write_atomic(manifest_target, manifest)
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Generate the question-authoring rule and rationale views plus their "
            "checksum manifest. Requires Doorstop 3.2 in the active Python environment."
        ),
        epilog=(
            "From the repository root, run: python tools/publish_question_requirements.py\n"
            "Verify without writing: python tools/publish_question_requirements.py --check"
        ),
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="repository root containing requirements/, tools/, rules/, and rationale/",
    )
    parser.add_argument("--check", action="store_true", help="verify both views and the manifest without writing")
    args = parser.parse_args(argv)

    try:
        project(args.root, args.check)
    except (OSError, ProjectionError, doorstop.DoorstopError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    if args.check:
        print("current: both question-authoring views and generated-rules.sha256")
    else:
        print("generated: both question-authoring views and generated-rules.sha256")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
