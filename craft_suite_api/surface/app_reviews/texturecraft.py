"""What the texturecraft tools do, from https://github.com/storytold/texturecraft/tree/v0.3.2."""

from .review import AppReview

REVIEWS = {
    "texturecraft_bake": AppReview(
        "destructive", "bake", "project", "computes and replaces the baked maps"
    ),
    "texturecraft_command_batch": AppReview(
        "destructive",
        "command_batch",
        "any command",
        "runs several commands of any kind",
    ),
    "texturecraft_command_list": AppReview(
        "read",
        "command_list",
        "app catalog",
        "nothing; tool description: lists the commands",
    ),
    "texturecraft_command_run": AppReview(
        "destructive", "command_run", "any command", "runs any command, saving included"
    ),
    "texturecraft_mesh_import": AppReview(
        "destructive",
        "mesh_import",
        "read root",
        "replaces the open project with a new one from a mesh",
    ),
    "texturecraft_project_new": AppReview(
        "destructive", "project_new", "session", "replaces the open project"
    ),
    "texturecraft_project_open": AppReview(
        "destructive", "project_open", "read root", "replaces the open project"
    ),
    "texturecraft_textures_export": AppReview(
        "destructive", "textures_export", "write root", "writes texture files"
    ),
    "texturecraft_viewport_render": AppReview(
        "destructive",
        "viewport_render",
        "session",
        "returns a picture; the app publishes no statement that it only reads",
    ),
}
