"""Generate Markdown views from the validated Doorstop rule requirements."""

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
DOCUMENT_DIGITS = 3
MANIFEST_PATH = PurePosixPath("generated-rules.sha256")
REQUIREMENTS_PATH = PurePosixPath("requirements")
DOORSTOP_CONFIG = PurePosixPath("requirements/.doorstop.yml")
GENERATOR_PATH = PurePosixPath("tools/publish_question_requirements.py")
DEPENDENCIES_PATH = PurePosixPath("tools/requirements-doorstop.txt")
_ITEM_FILENAME = re.compile(r"QAU[0-9]{3}\Z")
_SHA256_LINE = re.compile(r"([0-9a-f]{64})  (.+)\Z")
_WINDOWS_RESERVED_NAMES = {
    "con",
    "prn",
    "aux",
    "nul",
    *(f"com{number}" for number in range(1, 10)),
    *(f"lpt{number}" for number in range(1, 10)),
    "com¹",
    "com²",
    "com³",
    "lpt¹",
    "lpt²",
    "lpt³",
}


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
    if path.as_posix() != value:
        raise ProjectionError(f"{name} is not a canonical path: {value!r}")
    for part in path.parts:
        if part.endswith((" ", ".")) or any(
            ord(character) < 32 or character in '<>:"|?*' for character in part
        ):
            raise ProjectionError(f"{name} contains a non-portable path component: {value!r}")
        device_name = part.split(".", 1)[0].rstrip(" .").casefold()
        if device_name in _WINDOWS_RESERVED_NAMES:
            raise ProjectionError(f"{name} contains a reserved Windows device name: {value!r}")
    return path


def _safe_manifest_path(value: str) -> PurePosixPath:
    path = _safe_relative(value, name="manifest path")
    if not path.parts:
        raise ProjectionError(f"manifest path is empty: {value!r}")
    return path


def _module_path(value: object) -> PurePosixPath:
    path = _safe_relative(value, name="module")
    if path.suffix != ".md":
        raise ProjectionError(f"module must be a Markdown path: {value!r}")
    if path.parts[:2] == ("rules", "global") and len(path.parts) == 3:
        return path
    if path.parts[:2] == ("rules", "domains") and len(path.parts) >= 4:
        return path
    if path.parts[:1] == ("rationale",) and len(path.parts) >= 3:
        return path
    raise ProjectionError(
        "module must use rules/global/<file>.md, rules/domains/<domain>/.../<file>.md, "
        f"or a corresponding rationale path: {value!r}"
    )


def _rationale_path(rule_module: PurePosixPath) -> PurePosixPath:
    return PurePosixPath("rationale", *rule_module.parts[1:])


def _rule_path(rationale_module: PurePosixPath) -> PurePosixPath:
    return PurePosixPath("rules", *rationale_module.parts[1:])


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
        if str(document.prefix) != DOCUMENT_PREFIX or document.digits != DOCUMENT_DIGITS:
            raise ProjectionError(
                f"Doorstop document must retain prefix {DOCUMENT_PREFIX} and "
                f"{DOCUMENT_DIGITS}-digit UIDs"
            )
        if not tree.validate():
            raise ProjectionError("Doorstop validation failed")
        return document, list(document)
    finally:
        doorstop.settings.REFORMAT = previous_reformat
        doorstop.settings.ADDREMOVE_FILES = previous_addremove


def _item_relative_path(root: Path, item) -> PurePosixPath:
    path = Path(item.path)
    try:
        relative = path.relative_to(root)
    except ValueError as error:
        raise ProjectionError(f"Doorstop item path escapes the repository: {path}") from error
    return PurePosixPath(relative.as_posix())


def _validate_document_files(root: Path, items, requirement_files) -> None:
    if DOORSTOP_CONFIG not in requirement_files:
        raise ProjectionError("requirements/.doorstop.yml is missing")

    candidates = []
    for relative in requirement_files:
        if relative == DOORSTOP_CONFIG:
            continue
        if relative.suffix.lower() not in {".yml", ".yaml"}:
            continue
        if (
            len(relative.parts) != 2
            or relative.parts[0] != "requirements"
            or relative.suffix != ".yml"
            or not _ITEM_FILENAME.fullmatch(relative.stem)
        ):
            raise ProjectionError(
                f"unrecognized Doorstop item file: {relative.as_posix()}"
            )
        candidates.append(relative)

    loaded = {}
    for item in items:
        uid = str(item.uid)
        if not _ITEM_FILENAME.fullmatch(uid):
            raise ProjectionError(f"Doorstop UID must use {DOCUMENT_PREFIX} plus three digits: {uid}")
        relative = _item_relative_path(root, item)
        if relative not in candidates:
            raise ProjectionError(
                f"Doorstop loaded an item from an unrecognized file: {relative.as_posix()}"
            )
        if relative in loaded:
            raise ProjectionError(f"multiple Doorstop items loaded from {relative.as_posix()}")
        if relative.stem != uid:
            raise ProjectionError(
                f"Doorstop item filename and UID do not match: {relative.as_posix()} contains {uid}"
            )
        loaded[relative] = uid

    missing = sorted(set(candidates) - set(loaded), key=lambda path: path.as_posix())
    if missing:
        raise ProjectionError(
            "Doorstop item files were not loaded and validated: "
            + ", ".join(path.as_posix() for path in missing)
        )
    if not loaded:
        raise ProjectionError("requirements/ contains no Doorstop item files")


def _validate_items(document, items=None):
    items = list(document) if items is None else list(items)
    if not items:
        raise ProjectionError("Doorstop document is empty")

    by_uid = {}
    module_spellings = {}
    levels = set()
    modules = {}
    module_items = {}
    inbound_rationales = set()

    for item in items:
        uid = str(item.uid)
        if uid in by_uid:
            raise ProjectionError(f"duplicate Doorstop UID: {uid}")
        by_uid[uid] = item

        unexpected = set(item.extended) - {"module", "rationale"}
        if unexpected:
            raise ProjectionError(f"unsupported custom attributes on {uid}: {sorted(unexpected)}")

        module = _module_for(item)
        spelling = module.as_posix()
        folded = spelling.casefold()
        prior = module_spellings.setdefault(folded, spelling)
        if prior != spelling:
            raise ProjectionError(f"module path collision: {prior!r} and {spelling!r}")
        modules[uid] = module
        module_items.setdefault(module, []).append(item)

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

    for module in module_items:
        if module.parts[0] == "rationale":
            rule_module = _rule_path(module)
            if rule_module not in module_items:
                raise ProjectionError(
                    f"rationale module has no matching rule module: {module.as_posix()}"
                )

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
        expected_target = _rationale_path(module)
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
        inbound_rationales.add(rationale)

    for module, grouped_items in module_items.items():
        if module.parts[0] == "rationale":
            for item in grouped_items:
                if str(item.uid) not in inbound_rationales:
                    raise ProjectionError(
                        f"orphan rationale item {item.uid} in {module.as_posix()}"
                    )
        active = [item for item in grouped_items if item.active]
        if not active:
            raise ProjectionError(f"module has no active items: {module.as_posix()}")
        for item in active:
            if not str(item.text).strip():
                raise ProjectionError(f"active item has empty text: {item.uid}")

    return items, modules, module_items


def _walk_files(root: Path, relative_root: PurePosixPath, *, name: str) -> list[PurePosixPath]:
    directory = _path_under(root, relative_root, name=name)
    if not directory.exists():
        return []
    if not directory.is_dir():
        raise ProjectionError(f"{name} root is missing or is not a directory")

    files = []

    def visit(current: Path) -> None:
        sibling_spellings = {}
        for entry in sorted(current.iterdir(), key=lambda path: (path.name.casefold(), path.name)):
            if _is_link(entry):
                raise ProjectionError(f"{name} contains a symlink or junction: {entry}")
            folded = entry.name.casefold()
            prior = sibling_spellings.setdefault(folded, entry.name)
            if prior != entry.name:
                raise ProjectionError(
                    f"case-insensitive path collision under {current}: {prior!r} and {entry.name!r}"
                )
            if entry.is_dir():
                visit(entry)
            elif entry.is_file():
                relative = PurePosixPath(entry.relative_to(root).as_posix())
                _safe_manifest_path(relative.as_posix())
                files.append(relative)
            else:
                raise ProjectionError(f"{name} contains a non-regular entry: {entry}")

    visit(directory)
    return files


def _walk_requirement_files(root: Path) -> list[PurePosixPath]:
    files = _walk_files(root, REQUIREMENTS_PATH, name="requirements")
    return sorted(files, key=lambda path: path.as_posix())


def _walk_markdown_files(root: Path, relative_root: PurePosixPath) -> list[PurePosixPath]:
    files = _walk_files(root, relative_root, name=relative_root.as_posix())
    return sorted(
        (path for path in files if path.suffix.casefold() == ".md"),
        key=lambda path: path.as_posix(),
    )


def _read_regular_file(root: Path, relative: PurePosixPath) -> bytes:
    path = _path_under(root, relative, name=relative.as_posix())
    if not path.is_file():
        raise ProjectionError(f"required regular file is missing: {relative.as_posix()}")
    return path.read_bytes()


def _manifest_bytes(root: Path, generated: dict[PurePosixPath, bytes]) -> bytes:
    paths = _walk_requirement_files(root)
    paths.extend((GENERATOR_PATH, DEPENDENCIES_PATH, *generated))
    path_spellings = {}
    contents = {}

    for relative in paths:
        spelling = relative.as_posix()
        _safe_manifest_path(spelling)
        folded = spelling.casefold()
        prior = path_spellings.setdefault(folded, spelling)
        if prior != spelling:
            raise ProjectionError(
                f"case-insensitive manifest path collision: {prior!r} and {spelling!r}"
            )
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
            raise ProjectionError(
                f"manifest input is not UTF-8 text: {relative.as_posix()}"
            ) from error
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
            raise ProjectionError(
                f"case-insensitive manifest path collision: {prior!r} and {spelling!r}"
            )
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


def project(root: Path, check: bool = False) -> bool:
    if doorstop.__version__ != DOORSTOP_VERSION:
        raise ProjectionError(
            f"Doorstop {DOORSTOP_VERSION} is required; found {doorstop.__version__}"
        )
    root = Path(root).absolute()
    if not root.is_dir() or _is_link(root):
        raise ProjectionError(f"repository root is missing or is a symlink or junction: {root}")
    _assert_no_link_ancestors(root)

    requirement_files = _walk_requirement_files(root)
    if not requirement_files:
        raise ProjectionError("requirements/ contains no regular files")
    document, items = _build_document(root)
    _validate_document_files(root, items, requirement_files)
    items, modules, module_items = _validate_items(document, items)

    existing_markdown = set()
    for directory in (PurePosixPath("rules"), PurePosixPath("rationale")):
        existing_markdown.update(_walk_markdown_files(root, directory))

    expected_modules = set(module_items)
    expected_spellings = {}
    for module in expected_modules:
        spelling = module.as_posix()
        folded = spelling.casefold()
        prior = expected_spellings.setdefault(folded, spelling)
        if prior != spelling:
            raise ProjectionError(f"case-insensitive module path collision: {prior!r} and {spelling!r}")

    extra_markdown = sorted(existing_markdown - expected_modules, key=lambda path: path.as_posix())
    if extra_markdown:
        raise ProjectionError(
            "unmanaged Markdown exists under rules/ or rationale/: "
            + ", ".join(path.as_posix() for path in extra_markdown)
            + "; remove an obsolete generated view as part of a coordinated module move/removal"
        )

    generated = {
        module: _render(module_items[module])
        for module in sorted(module_items, key=lambda path: path.as_posix())
    }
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

    for relative in generated:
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
            "Generate Doorstop-authored rule and rationale Markdown views plus their "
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
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify all generated rule and rationale views and the manifest without writing",
    )
    args = parser.parse_args(argv)

    try:
        project(args.root, args.check)
    except (OSError, ProjectionError, doorstop.DoorstopError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    if args.check:
        print("current: all generated rule and rationale views and generated-rules.sha256")
    else:
        print("generated: all rule and rationale views and generated-rules.sha256")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
