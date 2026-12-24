"""What the materialcraft tools do, from https://github.com/storytold/materialcraft/tree/v0.1.2."""

from .review import AppReview

REVIEWS = {
    "materialcraft_command_batch": AppReview(
        "destructive",
        "command_batch",
        "any command",
        "runs several commands of any kind",
    ),
    "materialcraft_command_list": AppReview(
        "read",
        "command_list",
        "app catalog",
        "nothing; tool description: lists the commands",
    ),
    "materialcraft_command_run": AppReview(
        "destructive", "command_run", "any command", "runs any command, saving included"
    ),
    "materialcraft_graph_new": AppReview(
        "destructive", "graph_new", "package", "adds a graph to the package"
    ),
    "materialcraft_library_list": AppReview(
        "read",
        "library_list",
        "app catalog",
        "nothing; tool description: lists the node library",
    ),
    "materialcraft_node_add": AppReview(
        "destructive", "node_add", "package", "adds a node to the graph"
    ),
    "materialcraft_outputs_export": AppReview(
        "destructive",
        "outputs_export",
        "write root",
        "writes the texture files of a graph",
    ),
    "materialcraft_package_open": AppReview(
        "destructive",
        "package_open",
        "read root",
        "replaces the open package of the session",
    ),
    "materialcraft_view_render": AppReview(
        "destructive",
        "view_render",
        "session",
        "returns a picture; the app publishes no statement that it only reads",
    ),
}
