"""The declared craftanything upstream tools, in served order (part 1)."""

from scion_sdk.surface_contracts import UpstreamTool

UPSTREAM_TOOLS = (
    UpstreamTool(
        "craftanything",
        "core_brief_write",
        "Set the investigation brief: the question, purpose, targets, constraints and what 'done' means.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "constraints": {
                    "default": [],
                    "description": "Constraints (clean room, no running the target, time budget…).",
                    "items": {"type": "string"},
                    "type": "array",
                },
                "done_when": {
                    "default": None,
                    "description": "What a finished answer looks like.",
                    "type": ["string", "null"],
                },
                "purpose": {
                    "default": None,
                    "description": "Why the user is asking (interoperability, security review, learning…).",
                    "type": ["string", "null"],
                },
                "question": {
                    "description": "The question being answered, in one or two sentences.",
                    "type": "string",
                },
                "targets": {
                    "default": [],
                    "description": "Targets involved (paths, packages, URLs).",
                    "items": {"type": "string"},
                    "type": "array",
                },
            },
            "required": ["question"],
            "title": "BriefParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_evidence_browse",
        "View part of a stored (or inline) evidence record: the summary, one part, one row of a list, a page of a list's rows (optionally only the rows matching given field values, cut to chosen fields, with the field names listed), or a part of a function dossier (pseudocode, assembly, basic_blocks, callers, callees, flow_*…), with coverage and next_offset.",
        {
            "$defs": {
                "RecordSource": {
                    "oneOf": [
                        {
                            "additionalProperties": False,
                            "description": "Evidence already recorded in this session or project.",
                            "properties": {
                                "evidence_id": {"type": "string"},
                                "kind": {"const": "saved", "type": "string"},
                            },
                            "required": ["kind", "evidence_id"],
                            "type": "object",
                        },
                        {
                            "additionalProperties": False,
                            "description": "A full evidence record passed inline.",
                            "properties": {
                                "evidence": True,
                                "kind": {"const": "inline", "type": "string"},
                            },
                            "required": ["kind", "evidence"],
                            "type": "object",
                        },
                    ]
                },
                "Show": {
                    "oneOf": [
                        {
                            "additionalProperties": False,
                            "description": "The record without its result.",
                            "properties": {
                                "kind": {"const": "summary", "type": "string"}
                            },
                            "required": ["kind"],
                            "type": "object",
                        },
                        {
                            "additionalProperties": False,
                            "description": "One named part of the result (e.g. mitigations, linkage).",
                            "properties": {
                                "kind": {"const": "part", "type": "string"},
                                "name": {"type": "string"},
                            },
                            "required": ["kind", "name"],
                            "type": "object",
                        },
                        {
                            "additionalProperties": False,
                            "description": "One row of a list: by index, or the first whose name/address equals `pick`.",
                            "properties": {
                                "kind": {"const": "row", "type": "string"},
                                "list": {"type": "string"},
                                "pick": {"type": "string"},
                            },
                            "required": ["kind", "list", "pick"],
                            "type": "object",
                        },
                        {
                            "additionalProperties": False,
                            "description": "A page of a list (sections, symbols, functions…).",
                            "properties": {
                                "field_names": {
                                    "default": False,
                                    "description": "Also list the field names of the matching rows, to see what to match or pick.",
                                    "type": "boolean",
                                },
                                "fields": {
                                    "default": [],
                                    "description": "Return only these fields of each row (`a.b` reaches inside); a row without one leaves it out.",
                                    "items": {"type": "string"},
                                    "type": "array",
                                },
                                "kind": {"const": "rows", "type": "string"},
                                "limit": {
                                    "default": 64,
                                    "format": "uint",
                                    "minimum": 0,
                                    "type": "integer",
                                },
                                "list": {"type": "string"},
                                "matching": {
                                    "additionalProperties": True,
                                    "default": {},
                                    "description": 'Keep only the rows whose fields equal these values, e.g. `{"kind": "require", "path":\n["main.js", "preload.js"]}`: every field must match, a list means any of its values,\n`a.b` reaches inside a row and null matches a field the row doesn\'t have.',
                                    "type": "object",
                                },
                                "offset": {
                                    "default": 0,
                                    "description": "Counts matching rows when `matching` is given.",
                                    "format": "uint",
                                    "minimum": 0,
                                    "type": "integer",
                                },
                            },
                            "required": ["kind", "list"],
                            "type": "object",
                        },
                        {
                            "additionalProperties": False,
                            "description": "A part of a native function dossier (pseudocode, assembly, basic_blocks, callers, callees,\nincoming_references, outgoing_references, unresolved_calls, referenced_strings,\nreferenced_names, native_api, flow_summary, flow_nodes,\nflow_edges, flow_effects, flow_parameters, flow_parameter_uses,\ncomments, function). Text facets page by UTF-16 units.",
                            "properties": {
                                "kind": {"const": "function-part", "type": "string"},
                                "limit": {
                                    "default": 64,
                                    "format": "uint",
                                    "minimum": 0,
                                    "type": "integer",
                                },
                                "name": {"type": "string"},
                                "offset": {
                                    "default": 0,
                                    "format": "uint",
                                    "minimum": 0,
                                    "type": "integer",
                                },
                            },
                            "required": ["kind", "name"],
                            "type": "object",
                        },
                    ]
                },
            },
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "show": {
                    "$ref": "#/$defs/Show",
                    "description": "What part of it to show.",
                },
                "source": {
                    "$ref": "#/$defs/RecordSource",
                    "description": "Where the evidence comes from.",
                },
            },
            "required": ["source", "show"],
            "title": "ShowParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_evidence_show",
        "All evidence recorded in this session (detail=summary for a compact list; filter by operation or evidence_id).",
        {
            "$defs": {"Detail": {"enum": ["complete", "summary"], "type": "string"}},
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "detail": {"$ref": "#/$defs/Detail"},
                "evidence_id": {
                    "default": None,
                    "description": "Only this record.",
                    "type": ["string", "null"],
                },
                "operation": {
                    "default": None,
                    "description": "Only records produced by this operation.",
                    "type": ["string", "null"],
                },
            },
            "title": "BundleParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_handoff_write",
        "Rewrite the handoff note: where we are, what's next, traps to avoid.",
        {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "text": {
                    "description": "Where we are, what's next, and traps to avoid. Replaces the previous handoff.",
                    "type": "string",
                }
            },
            "required": ["text"],
            "title": "HandoffParams",
            "type": "object",
        },
        False,
    ),
    UpstreamTool(
        "craftanything",
        "core_plan_update",
        "Replace the plan with a numbered list of steps, each todo/doing/done/blocked with a short why.",
        {
            "$defs": {
                "PlanStep": {
                    "properties": {
                        "status": {"$ref": "#/$defs/StepStatus", "default": "todo"},
                        "title": {"type": "string"},
                        "why": {"type": ["string", "null"]},
                    },
                    "required": ["title"],
                    "type": "object",
                },
                "StepStatus": {
                    "enum": ["todo", "doing", "done", "blocked"],
                    "type": "string",
                },
            },
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "additionalProperties": False,
            "properties": {
                "based_on_revision": {
                    "default": None,
                    "description": "The revision your change is based on (from core_investigation_show); omit to overwrite.",
                    "format": "uint64",
                    "minimum": 0,
                    "type": ["integer", "null"],
                },
                "steps": {
                    "description": "The whole plan, in order (replaces the previous one).",
                    "items": {"$ref": "#/$defs/PlanStep"},
                    "type": "array",
                },
            },
            "required": ["steps"],
            "title": "PlanParams",
            "type": "object",
        },
        False,
    ),
)
