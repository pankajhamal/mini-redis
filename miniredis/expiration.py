import time


class ExpirationCommands:

    def expire(self, key, seconds):
        if self._get_value(key) is None:
            return 0

        if seconds <= 0:
            self._delete_key(key)
            return 1

        self.expiry[key] = time.time() + seconds

        return 1

    def ttl(self, key):
        self._purge_expired(key)

        if key not in self.storage:
            return -2

        if key not in self.expiry:
            return -1

        remaining = self.expiry[key] - time.time()

        return int(remaining)