"""What each app tool does, from the app's own documentation (CONN-CRAFT-SUITE-API-APPS-R026).

One line per tool that its app does not mark destructive: the effect the
connector states, the called method, what the call reaches and what it changes.
A tool is a read only when the documentation of the app or the hint in its
published source says that it changes nothing. In doubt it asks. ``SOURCES``
names the release that was read; another release needs a new reading.
"""

from __future__ import annotations

from craft_suite_api.app_catalog import app_catalog
from craft_suite_api.app_command_build import catalog_command_tools
from craft_suite_api.surface.app_reviews.anicraft import REVIEWS as _ANICRAFT
from craft_suite_api.surface.app_reviews.cadcraft import REVIEWS as _CADCRAFT
from craft_suite_api.surface.app_reviews.craftanything import REVIEWS as _CRAFTANYTHING
from craft_suite_api.surface.app_reviews.deckcraft import REVIEWS as _DECKCRAFT
from craft_suite_api.surface.app_reviews.designcraft import REVIEWS as _DESIGNCRAFT
from craft_suite_api.surface.app_reviews.effectcraft import REVIEWS as _EFFECTCRAFT
from craft_suite_api.surface.app_reviews.figcraft import REVIEWS as _FIGCRAFT
from craft_suite_api.surface.app_reviews.filmcraft import REVIEWS as _FILMCRAFT
from craft_suite_api.surface.app_reviews.gridcraft import REVIEWS as _GRIDCRAFT
from craft_suite_api.surface.app_reviews.lightcraft import REVIEWS as _LIGHTCRAFT
from craft_suite_api.surface.app_reviews.mailcraft import REVIEWS as _MAILCRAFT
from craft_suite_api.surface.app_reviews.materialcraft import REVIEWS as _MATERIALCRAFT
from craft_suite_api.surface.app_reviews.pdfcraft import REVIEWS as _PDFCRAFT
from craft_suite_api.surface.app_reviews.photocraft import REVIEWS as _PHOTOCRAFT
from craft_suite_api.surface.app_reviews.solidcraft import REVIEWS as _SOLIDCRAFT
from craft_suite_api.surface.app_reviews.soundcraft import REVIEWS as _SOUNDCRAFT
from craft_suite_api.surface.app_reviews.texturecraft import REVIEWS as _TEXTURECRAFT
from craft_suite_api.surface.app_reviews.vectorcraft import REVIEWS as _VECTORCRAFT
from craft_suite_api.surface.app_reviews.wordcraft import REVIEWS as _WORDCRAFT
from craft_suite_api.upstreams import APPS, NAMESPACES

__all__ = ["EFFECTS", "REVIEWS", "SOURCES"]

#: The release of each app whose documentation was read.
SOURCES = {
    "anicraft": "https://github.com/storytold/anicraft/tree/v0.2.1",
    "cadcraft": "https://github.com/storytold/cadcraft/tree/v0.17.1",
    "craft-anything": "https://github.com/storytold/craft-anything/tree/v0.6.1",
    "deckcraft": "https://github.com/storytold/deckcraft/tree/v0.15.1",
    "designcraft": "https://github.com/storytold/designcraft/tree/v0.17.2",
    "effectcraft": "https://github.com/storytold/effectcraft/tree/v0.21.1",
    "figcraft": "https://github.com/storytold/figcraft/tree/v0.15.1",
    "filmcraft": "https://github.com/storytold/filmcraft/tree/v0.17.1",
    "gridcraft": "https://github.com/storytold/gridcraft/tree/v0.16.1",
    "lightcraft": "https://github.com/storytold/lightcraft/tree/v0.18.1",
    "mailcraft": "https://github.com/UCS-Care-Group/mailcraft/tree/v0.15.0",
    "materialcraft": "https://github.com/storytold/materialcraft/tree/v0.1.2",
    "pdfcraft": "https://github.com/storytold/pdfcraft/tree/v0.18.2",
    "photocraft": "https://github.com/storytold/photocraft/tree/v0.20.2",
    "solidcraft": "https://github.com/tangency-labs/solidcraft/tree/v0.40.0-rc.2",
    "soundcraft": "https://github.com/storytold/soundcraft/tree/v0.17.1",
    "texturecraft": "https://github.com/storytold/texturecraft/tree/v0.3.2",
    "vectorcraft": "https://github.com/storytold/vectorcraft/tree/v0.21.1",
    "wordcraft": "https://github.com/storytold/wordcraft/tree/v0.15.2",
}

REVIEWS = {
    **_ANICRAFT,
    **_CADCRAFT,
    **_CRAFTANYTHING,
    **_DECKCRAFT,
    **_DESIGNCRAFT,
    **_EFFECTCRAFT,
    **_FIGCRAFT,
    **_FILMCRAFT,
    **_GRIDCRAFT,
    **_LIGHTCRAFT,
    **_MAILCRAFT,
    **_MATERIALCRAFT,
    **_PDFCRAFT,
    **_PHOTOCRAFT,
    **_SOLIDCRAFT,
    **_SOUNDCRAFT,
    **_TEXTURECRAFT,
    **_VECTORCRAFT,
    **_WORDCRAFT,
}


def _effects() -> dict[str, str]:
    """The effect of every tool of every app; what no line of evidence covers asks."""
    effects = {}
    for app in APPS:
        namespace = NAMESPACES.get(app, app)
        names = [f"{namespace}_{tool.name}" for tool in app_catalog(app).tools]
        for name in (*names, *catalog_command_tools(app)):
            review = REVIEWS.get(name)
            effects[name] = review.effect if review else "destructive"
    return effects


#: The effect of each app tool, part of the effect table of the connector.
EFFECTS = _effects()
