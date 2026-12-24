"""What the effectcraft tools do, from https://github.com/storytold/effectcraft/tree/v0.21.1."""

from .review import AppReview

REVIEWS = {
    "effectcraft_add_effect": AppReview(
        "destructive", "add_effect", "project", "adds an effect to a layer"
    ),
    "effectcraft_add_keyframe": AppReview(
        "destructive", "add_keyframe", "project", "adds keyframes to a property"
    ),
    "effectcraft_execute_command": AppReview(
        "destructive",
        "execute_command",
        "any command",
        "runs any command, rendering to files included",
    ),
    "effectcraft_get_comp": AppReview(
        "read", "get_comp", "open document", "nothing; the app marks it read-only"
    ),
    "effectcraft_get_layer": AppReview(
        "read", "get_layer", "open document", "nothing; the app marks it read-only"
    ),
    "effectcraft_get_property": AppReview(
        "read", "get_property", "open document", "nothing; the app marks it read-only"
    ),
    "effectcraft_list_commands": AppReview(
        "read", "list_commands", "app catalog", "nothing; the app marks it read-only"
    ),
    "effectcraft_open_project": AppReview(
        "destructive",
        "open_project",
        "read root",
        "replaces the open project of the session",
    ),
}
