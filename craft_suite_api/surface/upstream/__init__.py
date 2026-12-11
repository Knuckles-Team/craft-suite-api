"""The declared upstream app tools, in served order."""

from .anicraft import UPSTREAM_TOOLS as _ANICRAFT
from .cadcraft import UPSTREAM_TOOLS as _CADCRAFT
from .craftanything_01 import UPSTREAM_TOOLS as _CRAFTANYTHING_01
from .craftanything_02 import UPSTREAM_TOOLS as _CRAFTANYTHING_02
from .deckcraft import UPSTREAM_TOOLS as _DECKCRAFT
from .designcraft import UPSTREAM_TOOLS as _DESIGNCRAFT
from .effectcraft import UPSTREAM_TOOLS as _EFFECTCRAFT
from .figcraft_01 import UPSTREAM_TOOLS as _FIGCRAFT_01
from .figcraft_02 import UPSTREAM_TOOLS as _FIGCRAFT_02
from .filmcraft import UPSTREAM_TOOLS as _FILMCRAFT
from .generated import UPSTREAM_TOOLS as _GENERATED
from .gridcraft import UPSTREAM_TOOLS as _GRIDCRAFT
from .lightcraft import UPSTREAM_TOOLS as _LIGHTCRAFT
from .mailcraft import UPSTREAM_TOOLS as _MAILCRAFT
from .materialcraft import UPSTREAM_TOOLS as _MATERIALCRAFT
from .pdfcraft_01 import UPSTREAM_TOOLS as _PDFCRAFT_01
from .pdfcraft_02 import UPSTREAM_TOOLS as _PDFCRAFT_02
from .photocraft import UPSTREAM_TOOLS as _PHOTOCRAFT
from .solidcraft import UPSTREAM_TOOLS as _SOLIDCRAFT
from .soundcraft import UPSTREAM_TOOLS as _SOUNDCRAFT
from .texturecraft import UPSTREAM_TOOLS as _TEXTURECRAFT
from .vectorcraft_01 import UPSTREAM_TOOLS as _VECTORCRAFT_01
from .vectorcraft_02 import UPSTREAM_TOOLS as _VECTORCRAFT_02
from .wordcraft import UPSTREAM_TOOLS as _WORDCRAFT

UPSTREAM_TOOLS = (
    _ANICRAFT
    + _CADCRAFT
    + _CRAFTANYTHING_01
    + _CRAFTANYTHING_02
    + _DECKCRAFT
    + _DESIGNCRAFT
    + _EFFECTCRAFT
    + _FIGCRAFT_01
    + _FIGCRAFT_02
    + _FILMCRAFT
    + _GRIDCRAFT
    + _LIGHTCRAFT
    + _MAILCRAFT
    + _MATERIALCRAFT
    + _PDFCRAFT_01
    + _PDFCRAFT_02
    + _PHOTOCRAFT
    + _SOLIDCRAFT
    + _SOUNDCRAFT
    + _TEXTURECRAFT
    + _VECTORCRAFT_01
    + _VECTORCRAFT_02
    + _WORDCRAFT
    + _GENERATED
)
