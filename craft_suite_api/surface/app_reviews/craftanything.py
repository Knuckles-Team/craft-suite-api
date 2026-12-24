"""What the craft-anything tools do, from https://github.com/storytold/craft-anything/tree/v0.6.1."""

from .review import AppReview

REVIEWS = {
    "craftanything_core_brief_write": AppReview(
        "destructive",
        "core_brief_write",
        "project files",
        "replaces the brief of the investigation",
    ),
    "craftanything_core_evidence_browse": AppReview(
        "destructive",
        "core_evidence_browse",
        "session evidence",
        "documented as a view, but its effect class is not published",
    ),
    "craftanything_core_evidence_show": AppReview(
        "read",
        "core_evidence_show",
        "session evidence",
        "nothing; the app marks it read-only",
    ),
    "craftanything_core_handoff_write": AppReview(
        "destructive",
        "core_handoff_write",
        "project files",
        "rewrites the handoff note",
    ),
    "craftanything_core_plan_update": AppReview(
        "destructive", "core_plan_update", "project files", "replaces the plan"
    ),
    "craftanything_core_report_save": AppReview(
        "destructive",
        "core_report_save",
        "files",
        "writes a report to an absolute path",
    ),
    "craftanything_core_report_write": AppReview(
        "destructive", "core_report_write", "files", "writes the report files"
    ),
    "craftanything_core_targets_list": AppReview(
        "read",
        "core_targets_list",
        "session evidence",
        "nothing; the app marks it read-only",
    ),
    "craftanything_core_unknowns_show": AppReview(
        "read",
        "core_unknowns_show",
        "session evidence",
        "nothing; the app marks it read-only",
    ),
}
