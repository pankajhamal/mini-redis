# from miniredis.database import MiniRedis

# db = MiniRedis()

# # SET
# assert db.set("name", "Pankaj") == "OK"

# # GET
# assert db.get("name") == "Pankaj"

# # EXISTS
# assert db.exists("name") == 1
# assert db.exists("unknown") == 0

# # INCR
# db.set("counter", 10)
# assert db.incr("counter") == 11
# assert db.incr("counter") == 12

# # DECR
# assert db.decr("counter") == 11

# # DEL
# assert db.delete("name", "counter") == 2

# # Missing Key
# assert db.get("name") is None

# print("all tests passed !")