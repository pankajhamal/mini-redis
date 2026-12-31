import pytest
from miniredis import MiniRedis, CommandDispatcher

def test_dispatch_set_and_get():
    db = MiniRedis()
    dispatcher = CommandDispatcher(db)

    assert dispatcher.execute("SET", "name", "Pankaj") == "OK"
    assert dispatcher.execute("GET", "name") == "Pankaj"

def test_dispatch_incr():
    db = MiniRedis()
    dispatcher = CommandDispatcher(db)

    dispatcher.execute("SET", "counter", "10")
    assert dispatcher.execute("INCR", "counter") == 11

def test_dispatch_list_command():
    db = MiniRedis()
    dispatcher = CommandDispatcher(db)

    dispatcher.execute("RPUSH", "tasks", "task1", "task2")

    assert dispatcher.execute("LLEN", "tasks") == 2
    assert dispatcher.execute("LINDEX", "tasks", "0") == "task1"

def test_dispatch_expiration():
    db = MiniRedis()
    dispatcher = CommandDispatcher(db)

    dispatcher.execute("SET", "session", "abc")

    assert dispatcher.execute("EXPIRE", "session", "1000") ==1 
    assert dispatcher.execute("TTL", "session") >= 0

def test_dispatch_delete():
    db = MiniRedis()
    dispatcher = CommandDispatcher(db)

    dispatcher.execute("SET", "username", "Pankaj")

    assert dispatcher.execute("DEL", "username") == 1
    assert dispatcher.execute("GET", "username") is None

def test_unknown_command():
    db = MiniRedis()
    dispatcher = CommandDispatcher(db)

    with pytest.raises(ValueError, match="Err unknow command"):
        dispatcher.execute("UNKNOWN", "key")