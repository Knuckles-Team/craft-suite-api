"""The declared craftanything upstream tools, in served order (part 2)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "craftanything",
        "core_report_save",
        "Save a report a client composed (Markdown, HTML or plain text) to an absolute path the person chose.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "path": {
                    "description": "Where to save it: an absolute path ending in .md, .html, .htm or .txt.",
                    "type": "string",
                },
                "text": {"description": "The report's text.", "type": "string"},
            },
            "required": ["path", "text"],
            "title": "SaveParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_report_write",
        "Turn the investigation (brief, plan, findings, hypotheses, handoff) and the evidence ledger into a readable report: what we looked at, what we found (each finding with its plain-English summary, confidence and cited evidence), open questions, and how it was done.",
        {
            "$defs": {"ReportFormat": {"enum": ["markdown", "html"], "type": "string"}},
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "format": {
                    "$ref": "#/$defs/ReportFormat",
                    "default": "markdown",
                    "description": "markdown (default) or html. HTML is a self-contained styled page.",
                },
                "include_evidence": {
                    "default": True,
                    "description": "Include the full evidence ledger as an appendix (default true). Findings always cite ids.",
                    "type": "boolean",
                },
                "path": {
                    "default": None,
                    "description": "Absolute path to write the report to. When omitted the text is returned instead.",
                    "type": ["string", "null"],
                },
            },
            "title": "ReportParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_targets_list",
        "Every open target with its id, kind and sha256.",
        {"additionalProperties": False, "properties": {}, "type": "object"},
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_unknowns_show",
        "Recorded unknowns, filtered by status, severity or domain.",
        {
            "$defs": {
                "SeverityParam": {
                    "enum": ["low", "medium", "high", "critical"],
                    "type": "string",
                },
                "UnknownStatusParam": {
                    "description": "Mirrors [`UnknownStatus`] for the schema.",
                    "enum": [
                        "open",
                        "investigating",
                        "blocked",
                        "contradicted",
                        "resolved",
                    ],
                    "type": "string",
                },
            },
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "domain": {"default": None, "type": ["string", "null"]},
                "severity": {
                    "anyOf": [{"$ref": "#/$defs/SeverityParam"}, {"type": "null"}]
                },
                "status": {
                    "anyOf": [{"$ref": "#/$defs/UnknownStatusParam"}, {"type": "null"}]
                },
            },
            "title": "ListUnknownsParams",
            "type": "object",
        },
        False,
    ),
)
