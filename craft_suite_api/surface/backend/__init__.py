"""The backend tag contracts and links, in served order."""

from .contracts_01 import CONTRACTS as _CONTRACTS_01
from .contracts_02 import CONTRACTS as _CONTRACTS_02
from .contracts_03 import CONTRACTS as _CONTRACTS_03
from .contracts_04 import CONTRACTS as _CONTRACTS_04
from .contracts_05 import CONTRACTS as _CONTRACTS_05
from .contracts_06 import CONTRACTS as _CONTRACTS_06
from .contracts_07 import CONTRACTS as _CONTRACTS_07
from .links_01 import LINKS as _LINKS_01
from .links_02 import LINKS as _LINKS_02
from .links_03 import LINKS as _LINKS_03

BACKEND_CONTRACTS = (
    _CONTRACTS_01
    + _CONTRACTS_02
    + _CONTRACTS_03
    + _CONTRACTS_04
    + _CONTRACTS_05
    + _CONTRACTS_06
    + _CONTRACTS_07
)
BACKEND_LINKS = _LINKS_01 + _LINKS_02 + _LINKS_03
