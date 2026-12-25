from agent_receipt import commit, verify, score
r = commit({"agent": "a", "pair": "ETH/USDT", "direction": "long", "reason": "test", "horizon_hours": 4}, now=1700000000)
assert verify(r)
tampered = dict(r); tampered["signal"] = dict(r["signal"], direction="short")
assert not verify(tampered)
assert score(r, 100, 110) == 10.0
print("PASS")
