from .core import Core
from .strings import StringCommands
from .lists import ListCommands
from .expiration import ExpirationCommands


class MiniRedis(
    Core,
    StringCommands,
    ListCommands,
    ExpirationCommands
):
    pass