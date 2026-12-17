"""The app tools that send, overwrite or run code, and what declares them.

An app's own tools are served by a child process, so their annotations come from
the app. The caller's approval rules read the destructive declaration, and a tool
that sends mail, saves or exports over a file or runs a script must carry it.
``APPROVAL_TOOLS`` is the one list of those tools by served name, with the effect
each has, and ``DeclareApprovalTools`` puts the declaration on the served tool
(CONN-CRAFT-SUITE-API-CONNECTOR-CONTENT-R014).

Creating and editing in the working copy runs freely: only sending, writing over
an original or an exported file, applying a redaction and running a script wait.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from typing import Any

from fastmcp.server.transforms import Transform
from fastmcp.tools import Tool
from mcp.types import ToolAnnotations

__all__ = [
    "APPROVAL_TOOLS",
    "EFFECT_PHRASE",
    "DeclareApprovalTools",
    "approval_effect",
]

SEND = "send"
OVERWRITE = "overwrite"
RUN = "run"

#: What each effect class is, in the words a prompt states it.
EFFECT_PHRASE = {
    SEND: "sending to other people",
    OVERWRITE: "saving or exporting over an existing file, or applying a redaction",
    RUN: "running a script or a command line",
}

#: Served tool name to its effect.
APPROVAL_TOOLS: dict[str, str] = {
    "mailcraft_send_message": SEND,
    "anicraft_anicraft_run_script": RUN,
    "cadcraft_script": RUN,
    "cadcraft_command_line": RUN,
    "effectcraft_run_script": RUN,
    "wordcraft_save_document": OVERWRITE,
    "deckcraft_save_presentation": OVERWRITE,
    "deckcraft_export": OVERWRITE,
    "cadcraft_save": OVERWRITE,
    "mailcraft_save_mailbox": OVERWRITE,
    "soundcraft_save_session": OVERWRITE,
    "soundcraft_bounce_mix": OVERWRITE,
    "photocraft_doc_export": OVERWRITE,
    "photocraft_doc_export_layers": OVERWRITE,
    "vectorcraft_export": OVERWRITE,
    "solidcraft_export": OVERWRITE,
    "solidcraft_new_design": OVERWRITE,
    "materialcraft_outputs_export": OVERWRITE,
    "texturecraft_textures_export": OVERWRITE,
    "pdfcraft_doc_export_text": OVERWRITE,
    "pdfcraft_redact_apply": OVERWRITE,
    "craftanything_core_report_save": OVERWRITE,
    "craftanything_core_report_write": OVERWRITE,
}

#: The generated command tools that write a file the person may already have.
_FILE_COMMANDS = re.compile(
    r"_cmd_(?:file_export|file_save|comp_saveFrameAs|renderQueue_render)"
)


def approval_effect(name: str) -> str | None:
    """The effect that makes a served tool wait for approval, or ``None``."""
    if name in APPROVAL_TOOLS:
        return APPROVAL_TOOLS[name]
    if _FILE_COMMANDS.search(name):
        return OVERWRITE
    return None


class DeclareApprovalTools(Transform):
    """Serves each sending, overwriting or script tool as destructive."""

    @staticmethod
    def _mark(tool: Any) -> Any:
        if tool is None or approval_effect(tool.name) is None:
            return tool
        return tool.model_copy(
            update={
                "annotations": ToolAnnotations(
                    title=getattr(tool.annotations, "title", None),
                    readOnlyHint=False,
                    destructiveHint=True,
                    idempotentHint=False,
                    openWorldHint=True,
                )
            }
        )

    async def list_tools(self, tools: Sequence[Tool]) -> Sequence[Tool]:
        return [self._mark(tool) for tool in tools]

    async def get_tool(self, name: str, call_next: Any, *, version: Any = None) -> Any:
        return self._mark(await call_next(name, version=version))
