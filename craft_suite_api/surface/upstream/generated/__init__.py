"""The generated app command tools, in served order."""

from .anicraft import UPSTREAM_TOOLS as _ANICRAFT
from .cadcraft import UPSTREAM_TOOLS as _CADCRAFT
from .designcraft import UPSTREAM_TOOLS as _DESIGNCRAFT
from .effectcraft import UPSTREAM_TOOLS as _EFFECTCRAFT
from .figcraft import UPSTREAM_TOOLS as _FIGCRAFT
from .filmcraft import UPSTREAM_TOOLS as _FILMCRAFT
from .lightcraft import UPSTREAM_TOOLS as _LIGHTCRAFT
from .photocraft import UPSTREAM_TOOLS as _PHOTOCRAFT
from .soundcraft import UPSTREAM_TOOLS as _SOUNDCRAFT
from .vectorcraft import UPSTREAM_TOOLS as _VECTORCRAFT
from .wordcraft import UPSTREAM_TOOLS as _WORDCRAFT

UPSTREAM_TOOLS = (
    _ANICRAFT
    + _CADCRAFT
    + _DESIGNCRAFT
    + _EFFECTCRAFT
    + _FIGCRAFT
    + _FILMCRAFT
    + _LIGHTCRAFT
    + _PHOTOCRAFT
    + _SOUNDCRAFT
    + _VECTORCRAFT
    + _WORDCRAFT
)
