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
