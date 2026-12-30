from miniredis import MiniRedis
import pytest

def test_string_life_cycle():
    db = MiniRedis()

    #Create
    assert db.set("username", "Pankaj") == "OK"

    #Read
    assert db.get("username") == "Pankaj"

    #Update
    assert db.set("username", "Sanjita") == "OK"
    assert db.get("username") == "Sanjita"

    #Existance
    assert db.exists("username") == 1

    #Delete
    assert db.delete("username") == 1

    #Verify Delete
    assert db.get("username") is None
    assert db.exists("username") == 0 


def test_list_lifecycle():
    db = MiniRedis()

    # Create list
    assert db.rpush("tasks", "task1", "task2") == 2

    # Insert at left
    assert db.lpush("tasks", "task0") == 3

    # Retrieve
    assert db.lrange("tasks", 0, -1) == [
        "task0",
        "task1",
        "task2"
    ]

    # Remove from left
    assert db.lpop("tasks") == "task0"

    # Remove remaining items
    assert db.rpop("tasks") == "task2"
    assert db.rpop("tasks") == "task1"

    # Empty lists should remove their keys
    assert db.exists("tasks") == 0
    assert db.llen("tasks") == 0


def test_type_validation_across_commands():
    db = MiniRedis()

    db.set("username", "Pankaj")

    with pytest.raises(TypeError, match="WRONGTYPE"):
        db.lpush("username", "task1")

    db.rpush("tasks", "task1")

    with pytest.raises(TypeError, match="WRONGTYPE"):
        db.get("tasks")


import time


def test_expiration_lifecycle():
    db = MiniRedis()

    db.set("session", "user123")
    assert db.expire("session", 100) == 1
    assert db.ttl("session") >= 0

    # Replace the value: previous expiration should disappear
    db.set("session", "new_user")

    assert db.get("session") == "new_user"
    assert db.ttl("session") == -1

    # Apply expiration again
    db.expiry["session"] = time.time() - 1

    # Access should purge the expired key
    assert db.get("session") is None
    assert db.ttl("session") == -2

    assert "session" not in db.storage
    assert "session" not in db.expiry


def test_multiple_keys_expiration_isolation():
    db = MiniRedis()

    db.set("key1", "value1")
    db.set("key2", "value2")
    db.set("key3", "value3")

    db.expiry["key1"] = time.time() - 1
    db.expiry["key2"] = time.time() + 100

    assert db.get("key1") is None
    assert db.get("key2") == "value2"
    assert db.get("key3") == "value3"

    assert db.ttl("key1") == -2
    assert db.ttl("key2") >= 0
    assert db.ttl("key3") == -1


def test_incr_preserves_expiration():
    db = MiniRedis()

    db.set("counter", 10)
    db.expire("counter", 100)

    original_expiry = db.expiry["counter"]

    assert db.incr("counter") == 11

    assert db.get("counter") == "11"
    assert db.expiry["counter"] == original_expiry
