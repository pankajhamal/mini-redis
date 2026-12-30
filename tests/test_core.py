from miniredis import MiniRedis

def test_delete_key_removes_storage_and_expiry():
    db = MiniRedis()

    db.set("name", "Pankaj")
    db.expiry["name"] = 9999999999

    assert db._delete_key("name") is True
    assert "name" not in db.storage
    assert "name" not in db.expiry

def test_delete_key_returns_false_for_missing_key():
    db = MiniRedis()

    assert db._delete_key("missing") is False

def test_get_value_validates_type():
    db = MiniRedis()

    db.set("name", "Pankaj")

    assert db._get_value("name", str) == "Pankaj"

def test_get_value_raises_wrong_type():
    db = MiniRedis()

    db.lpush("tasks", "task1")

    try:
        db._get_value("tasks", str)
        assert False, "Expected TypeError"
    except TypeError:
        pass

def test_expired_key_is_purged():
    db = MiniRedis()

    db.set("name", "Pankaj")
    db.expiry["name"] = 0

    assert db._get_value("name") is None
    assert "name" not in db.storage
    assert "name" not in db.expiry