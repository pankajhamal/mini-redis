from miniredis import MiniRedis

def test_get_missing_key():
    db = MiniRedis()

    assert db.get("missing") is None

def test_delete_missing_key():
    db = MiniRedis()

    assert db.delete("missing") == 0

def test_exists_missing_key():
    db = MiniRedis()

    assert db.exists("missing") == 0

def test_incr_missing_key():
    db = MiniRedis()

    assert db.incr("counter") == 1
    assert db.get("counter") == "1"


def test_decr_missing_key():
    db = MiniRedis()

    assert db.decr("counter") == -1
    assert db.get("counter") == "-1"
