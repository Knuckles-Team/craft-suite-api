"""The class of one live call, with the facts the table asks for (CONN-CRAFT-SUITE-API-APPS-R026).

``command_classes`` decides; this module finds out what a call would touch: is
its output path something new inside the exchange's output folder, and has the
open document unsaved changes. A fact that cannot be found out is unknown, and
an unknown fact makes the call destructive.
"""

from __future__ import annotations

import json
import logging
import re
from collections.abc import Mapping
from pathlib import Path, PurePosixPath
from typing import Any

from mcp.types import ToolAnnotations

from .app_dispatch import DISPATCH
from .app_output_paths import ROOT_RELATIVE_APPS, output_path_args
from .command_class_rules import READ, WRITE, Facts
from .command_classes import COMMANDS, UNSAVED_STATE, Verdict, classify

__all__ = ["class_annotations", "classify_call", "is_new_target"]

_logger = logging.getLogger(__name__)


def class_annotations(verdict: Verdict) -> ToolAnnotations:
    """The tool hints of a declared class."""
    return ToolAnnotations(
        readOnlyHint=verdict.effect == READ,
        destructiveHint=verdict.effect not in (READ, WRITE),
    )


def _is_free(root: Path, target: Path) -> bool:
    """Whether nothing under ``root`` would be replaced by writing ``target``."""
    if target == root or not target.is_relative_to(root):
        return False
    if target.is_dir():
        return not any(target.iterdir())
    if not target.parent.is_dir():
        return not target.parent.exists()
    taken = re.compile(re.escape(target.stem) + r"([^0-9A-Za-z]|$)")
    return not any(taken.match(entry.name) for entry in target.parent.iterdir())


def is_new_target(path: str, folder: Path) -> bool:
    """Whether ``path`` names something new inside ``folder``.

    ``folder`` is the working folder and the base of a relative path. An app may
    add an extension or write companion files beside the named one, so a
    neighbour with the same stem counts as an existing file. An
    empty folder is a new target; one with content is not.
    """
    if ".." in PurePosixPath(path.replace("\\", "/")).parts:
        return False
    try:
        return _is_free(folder.resolve(), (folder.resolve() / path).resolve())
    except (OSError, ValueError):
        return False


def _output_folder(app: str, meta: Mapping[str, Any] | None) -> tuple[Path, Path]:
    """The output tree, and where a relative output path of this call lands."""
    from scion_sdk.exchange.staging import output_tree, run_id_from_meta

    from .app_command_tool import _exchange_runtime

    runtime = _exchange_runtime()
    if runtime is None:
        raise LookupError("no exchange")
    tree = output_tree(Path(runtime.settings.staging_root))
    return tree, tree / app / run_id_from_meta(meta)


def _target_check(
    app: str, arguments: Mapping[str, Any], meta: Mapping[str, Any] | None
) -> Any:
    try:
        tree, run = _output_folder(app, meta)
    except (LookupError, ValueError):
        return lambda _path: False
    # Only these relative values are moved into the run before the app runs.
    moved = {str(arguments[name]) for name in output_path_args(dict(arguments))}

    def new_target(path: str) -> bool:
        if PurePosixPath(path).is_absolute():
            return is_new_target(path, tree)
        if path in moved:
            return is_new_target(path, run)
        # These apps resolve every relative path against the output tree.
        return app in ROOT_RELATIVE_APPS and is_new_target(path, tree)

    return new_target


async def _ask(app: str, server: Any) -> Any:
    """Ask the app whether its document has unsaved work."""
    command, field = UNSAVED_STATE[app]
    dispatch = DISPATCH[app]
    result = await server.call_tool(
        f"{app}_{dispatch.run_tool}",
        {dispatch.id_arg: command, dispatch.params_arg: {}},
    )
    value: Any = json.loads("".join(b.text for b in result.content))
    for key in field:
        value = value[key]
    return value


async def _unsaved(app: str, server: Any) -> bool | None:
    """The app's own answer about unsaved work; ``None`` when it gives none."""
    try:
        value = await _ask(app, server)
    except Exception as exc:  # any failure to answer is an unknown state
        _logger.warning("%s: its unsaved state is unknown: %r", app, exc)
        return None
    return value if isinstance(value, bool) else None


async def classify_call(
    app: str,
    name: str,
    arguments: Mapping[str, Any],
    *,
    section: str = COMMANDS,
    server: Any = None,
    meta: Mapping[str, Any] | None = None,
) -> Verdict:
    """The class of one call, asking the app only when the answer matters."""
    check = _target_check(app, arguments, meta)
    verdict = classify(app, name, arguments, facts=Facts(check), section=section)
    if verdict.effect in (READ, WRITE) or app not in UNSAVED_STATE or server is None:
        return verdict
    saved = classify(
        app, name, arguments, facts=Facts(check, unsaved=False), section=section
    )
    if saved.effect == verdict.effect:
        return verdict
    return saved if await _unsaved(app, server) is False else verdict
