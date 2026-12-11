"""The app registry and app functionality contracts and links, in served order."""

from .contracts_01 import ACTIVATE_CONTRACTS as ACTIVATE_CONTRACTS
from .contracts_02 import APP_CONTRACTS as _APP_CONTRACTS_02
from .contracts_03 import APP_CONTRACTS as _APP_CONTRACTS_03
from .links_01 import ACTIVATE_LINKS as ACTIVATE_LINKS
from .links_02 import APP_LINKS as _APP_LINKS_02
from .links_03 import APP_LINKS as _APP_LINKS_03
from .links_04 import APP_LINKS as _APP_LINKS_04

APP_CONTRACTS = _APP_CONTRACTS_02 + _APP_CONTRACTS_03
APP_LINKS = _APP_LINKS_02 + _APP_LINKS_03 + _APP_LINKS_04
