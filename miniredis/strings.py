class StringCommands:

    def set(self, key, value):
        self.storage[key] = str(value)
        self.expiry.pop(key, None)
        return "OK"

    def get(self, key):
        return self._get_value(key, str)

    def delete(self, *keys):
        deleted = 0

        for key in keys:
            if self._delete_key(key):
                deleted += 1

        return deleted

    def exists(self, *keys):
        count = 0

        for key in keys:
            if self._get_value(key) is not None:
                count += 1

        return count

    def incr(self, key):
        value = self._get_value(key, str)

        if value is None:
            value = "0"

        try:
            number = int(value)
        except ValueError:
            raise ValueError("ERR value is not integer")

        number += 1
        self.storage[key] = str(number)

        return number

    def decr(self, key):
        value = self._get_value(key, str)

        if value is None:
            value = "0"

        try:
            number = int(value)
        except ValueError:
            raise ValueError("ERR value is not an integer")

        number -= 1
        self.storage[key] = str(number)

        return number

    def append(self, key, value):
        existing_value = self._get_value(key, str)

        if existing_value is None:
            existing_value = ""

        new_value = existing_value + value
        self.storage[key] = new_value

        return len(new_value)