class ListCommands:

    def lpush(self, key, *values):
        items = self._get_value(key, list)

        if items is None:
            items = []
            self.storage[key] = items

        for value in values:
            items.insert(0, str(value))

        return len(items)

    def rpush(self, key, *values):
        items = self._get_value(key, list)

        if items is None:
            items = []
            self.storage[key] = items

        for value in values:
            items.append(str(value))

        return len(items)

    def lpop(self, key):
        items = self._get_value(key, list)

        if items is None:
            return None

        if not items:
            return None

        value = items.pop(0)

        if not items:
            self._delete_key(key)

        return value

    def rpop(self, key):
        items = self._get_value(key, list)

        if items is None:
            return None

        if not items:
            return None

        value = items.pop()

        if not items:
            self._delete_key(key)

        return value

    def llen(self, key):
        items = self._get_value(key, list)

        if items is None:
            return 0

        return len(items)

    def lrange(self, key, start, stop):
        items = self._get_value(key, list)

        if items is None:
            return []

        return items[start:stop + 1 if stop != -1 else None]

    def lindex(self, key, index):
        items = self._get_value(key, list)

        if items is None:
            return None

        if index < -len(items) or index >= len(items):
            return None

        return items[index]

    def lset(self, key, index, value):
        items = self._get_value(key, list)

        if items is None:
            raise KeyError("ERR no such key")

        if index < -len(items) or index >= len(items):
            raise IndexError("ERR index out of range")

        items[index] = str(value)

        return "OK"

    def lrem(self, key, count, value):
        items = self._get_value(key, list)

        if items is None:
            return 0

        removed = 0

        if count == 0:
            original_length = len(items)
            items[:] = [item for item in items if item != value]
            removed = original_length - len(items)

        elif count > 0:
            index = 0

            while index < len(items) and removed < count:
                if items[index] == value:
                    del items[index]
                    removed += 1
                else:
                    index += 1

        else:
            index = len(items) - 1

            while index >= 0 and removed < abs(count):
                if items[index] == value:
                    del items[index]
                    removed += 1

                index -= 1

        if not items:
            self._delete_key(key)

        return removed