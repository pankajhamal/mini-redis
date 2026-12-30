# from miniredis import MiniRedis
# import time

# db = MiniRedis()

# # SET

# print(db.set("name", "Pankaj"))

# # APPEND
# db.append("name", "Hamal")

# # GET
# print(db.get("name"))

# # GET notexistent key
# print(db.get("age"))

# # DELETE
# print(db.delete("name"))

# # GET after deletion
# print(db.get("name"))


# print(db.set("balance", 5000))
# print(db.set("balance", 8000))
# print(db.get("balance"))


# db.set("name", "Pankaj")
# db.set("language", "Python")

# print(db.exists("name"))
# print(db.exists("age"))
# print(db.exists("name", "language"))

# db.set("visits", 10)
# db.incr("visits")
# db.incr("visits")

# print(db.get("visits"))

# #If the key doesn't exists redis initializes it before incrementing.
# db.incr("counter")
# print(db.get("counter"))

# db.set("a", 10)
# db.set("b", 20)
# db.set("c", 30)

# #Returns the number of keys deleted, not the actual arguments supplied.
# print(db.delete("a", "b", "unknown"))


# db.set("session", "abc123")
# db.expire("session", 60)
# time.sleep(2)
# db.set("session", "xyz789")

# print(db.ttl("session"))

# #REDIS LIST
# print(db.lpush("tasks", "task1"))
# print(db.lpush("tasks", "task2"))
# print(db.lpush("tasks", "task3"))
# print(db.lpush("tasks", "task4"))

# print(db.storage)