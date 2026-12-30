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