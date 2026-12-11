"""The output-path rules of the command tools and the apps' own tools (R020).

Command parameters that name an output file or folder carry a relative value
that lands in the run folder; the same names also carry non-file values
(photocraft's ``"path": "work"`` names a vector path), which have no
extension and pass through unchanged. The root-relative apps take every path
relative to their read or write root and refuse an absolute one.
"""

from __future__ import annotations

from typing import Any

__all__ = [
    "DIR_OUTPUT_ARGS",
    "FILE_OUTPUT_ARGS",
    "ROOT_RELATIVE_APPS",
    "output_path_args",
    "root_relative",
]

#: Command parameters that name an output file; a relative value with a file
#: extension lands in the run folder. The same names also carry non-file
#: values (photocraft's ``"path": "work"`` names a vector path), which have no
#: extension and pass through unchanged.
FILE_OUTPUT_ARGS = ("path", "out", "output", "outputPath", "outPath")
#: Command parameters that name an output folder; a relative value lands in
#: the run folder.
DIR_OUTPUT_ARGS = ("dir", "out_dir", "outDir", "outputDir")

#: Apps that take every file path relative to their read or write root and
#: refuse an absolute one (``path rejected (absolute)``).
ROOT_RELATIVE_APPS = frozenset({"materialcraft", "texturecraft"})


def output_path_args(arguments: dict[str, Any]) -> tuple[str, ...]:
    """The arguments of one call whose relative values are run output paths."""
    from pathlib import PurePosixPath

    names: list[str] = []
    for key, value in arguments.items():
        if not isinstance(value, str) or not value or "://" in value:
            continue
        if PurePosixPath(value).is_absolute():
            continue
        if key in DIR_OUTPUT_ARGS or (
            key in FILE_OUTPUT_ARGS and PurePosixPath(value).suffix
        ):
            names.append(key)
    return tuple(names)


def root_relative(arguments: dict[str, Any], runtime: Any) -> dict[str, Any]:
    """``arguments`` with exchange paths made relative to their tree's root.

    The exchange hands an app absolute paths inside its input tree (staged
    inputs) and output tree (run outputs); those trees are the app's read and
    write roots, so the app gets the same files as root-relative paths.
    """
    from pathlib import PurePosixPath

    from scion_sdk.exchange.staging import input_tree, output_tree

    roots = [
        PurePosixPath(str(tree(runtime.settings.staging_root)))
        for tree in (output_tree, input_tree)
    ]

    def one(value: Any) -> Any:
        if isinstance(value, list):
            return [one(item) for item in value]
        if not isinstance(value, str) or not value.startswith("/"):
            return value
        path = PurePosixPath(value)
        for root in roots:
            if path.is_relative_to(root):
                return path.relative_to(root).as_posix() or "."
        return value

    return {key: one(value) for key, value in arguments.items()}
