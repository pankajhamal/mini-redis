from miniredis.database import MiniRedis

def test_set_and_get():
    db = MiniRedis()

    db.set("name", "Pankaj")

    assert db.get("name") == "Pankaj"

def test_get_missing_key():
    db = MiniRedis()

    assert db.get("unknown") is None

def test_delete():
    db = MiniRedis()

    db.set("name", "Pankaj")

    assert db.delete("name") == 1
    assert db.get("name") is None

def test_incr():
    db = MiniRedis()

    db.set("counter", 10)

    assert db.incr("counter") == 11

def test_lpop():
    db = MiniRedis()
    db.rpush("tasks", "task1", "task2", "task3")

    assert db.lpop("tasks") == "task1"
    assert db.lrange("tasks", 0, -1) == ["task2", "task3"]

def test_rpop():
    db = MiniRedis()
    db.rpush("tasks", "task1", "task2", "task3")

    assert db.rpop("tasks") == "task3"
    assert db.lrange("tasks", 0, -1) == ["task1", "task2"]


def test_pop_missing_key():
    db = MiniRedis()

    assert db.lpop("missing") is None
    assert db.rpop("missing") is None


def test_pop_last_element_removes_key():
    db = MiniRedis()
    db.rpush("tasks", "task1")

    assert db.lpop("tasks") == "task1"
    assert "tasks" not in db.storage

def test_lindex():
    db = MiniRedis()

    db.rpush("tasks", "task1", "task2", "task3")

    assert db.lindex("tasks", 0) == "task1"
    assert db.lindex("tasks", 1) == "task2"
    assert db.lindex("tasks", 2) == "task3"
    assert db.lindex("tasks", -1) == "task3"
    assert db.lindex("tasks", -2) == "task2"

    assert db.lindex("tasks", 10) is None
    assert db.lindex("missing", 0) is None

def test_lset():
    db = MiniRedis()
    db.rpush("tasks", "task1", "task2", "task3")

    assert db.lset("tasks", 1, "updated") == "OK"
    assert db.lrange("tasks", 0, -1) == [
        "task1", "updated", "task3"
    ]

    assert db.lset("tasks", -1, "last") == "OK"
    assert db.lindex("tasks", -1) == "last"

def test_lrem():
    db = MiniRedis()

    db.rpush("tasks", "task1", "task2", "task3", "task2")

    #Remove first matching element from left
    assert db.lrem("tasks", 1, "task2") == 1

    assert db.lrange("tasks", 0, -1) == [
        "task1", "task3", "task2"
    ]

    # Remove all matcing elements
    assert db.lrem("tasks", 0, "task2") == 1

    assert db.lrange("tasks", 0, -1) ==[
        "task1", "task3"
    ]