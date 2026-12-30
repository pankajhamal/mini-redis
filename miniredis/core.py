import time


class Core:
    def __init__(self):
        self.storage = {}
        self.expiry = {}

    def _purge_expired(self, key):
        if key not in self.expiry:
            return

        if time.time() >= self.expiry[key]:
            self.storage.pop(key, None)
            self.expiry.pop(key, None)

    def _get_value(self, key, expected_type=None):
        self._purge_expired(key)

        if key not in self.storage:
            return None

        value = self.storage[key]

        if expected_type is not None:
            if not isinstance(value, expected_type):
                raise TypeError("WRONGTYPE Operation against a key holding the wrong kind of value")

        return value

    def _delete_key(self, key):
        self._purge_expired(key)

        existed = key in self.storage

        self.storage.pop(key, None)
        self.expiry.pop(key, None)

        return existed