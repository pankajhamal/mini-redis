
class CommandDispatcher:

    def __init__(self, database):
        self.database = database

        # Map supported commands to database methods
        self.commands = {
            "SET": database.set,
            "GET": database.get,
            "DEL": database.delete,
            "EXISTS": database.exists,
            "INCR": database.incr,
            "DECR": database.decr,
            "APPEND": database.append,

            "LPUSH": database.lpush,
            "RPUSH": database.rpush,
            "LPOP": database.lpop,
            "RPOP": database.rpop,
            "LLEN": database.llen,
            "LRANGE": database.lrange,
            "LINDEX": database.lindex,
            "LSET": database.lset,
            "LREM": database.lrem,

            "EXPIRE": database.expire,
            "TTL": database.ttl,
        }

    def execute(self, command, *args):
        command = command.upper()

        handler = self.commands.get(command)

        if handler is None:
            raise ValueError(f"Err unknow command '{command}'")

        # Convert numberic arguments into integers
        integer_arguments = {
            "EXPIRE": (1,),
            "LRANGE": (1,2),
            "LINDEX": (1,),
            "LSET": (1,),
            "LREM": (1,), 
        }

        converted_arguments = list(args)

        for index in integer_arguments.get(command, ()):
            converted_arguments[index] = int(converted_arguments[index])

        return handler(*converted_arguments)