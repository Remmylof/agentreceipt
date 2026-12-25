"""AgentReceipt: proof-before-outcome ledger for AI trading agents.

Paper signals only. No exchange account, no deposit, no real orders,
no profit claim. A signal is hashed and timestamped BEFORE its outcome
window, so results cannot be cherry-picked or backdated afterwards.
The hash manifest is designed to be anchored on Arweave (permanent storage).
"""
import hashlib, json, time

def signal_hash(signal):
    blob = json.dumps(signal, sort_keys=True).encode()
    return hashlib.sha256(blob).hexdigest()

def commit(signal, now=None):
    """signal: {agent, pair, direction: long|short|flat, reason, horizon_hours}"""
    if signal["direction"] not in ("long", "short", "flat"):
        raise ValueError("direction must be long, short or flat")
    record = {"signal": signal, "committed_at": int(now or time.time())}
    record["hash"] = signal_hash(record)
    return record

def verify(record):
    body = {"signal": record["signal"], "committed_at": record["committed_at"]}
    return signal_hash(body) == record["hash"]

def score(record, entry_price, exit_price):
    """Paper return in % for the committed direction. Honest, can be negative."""
    move = (exit_price - entry_price) / entry_price * 100
    d = record["signal"]["direction"]
    return move if d == "long" else -move if d == "short" else 0.0

if __name__ == "__main__":
    r = commit({"agent": "demo", "pair": "BTC/USDT", "direction": "flat",
                "reason": "no clear setup, staying out is a decision", "horizon_hours": 24},
               now=1700000000)
    print(json.dumps(r, indent=2))
    print("verify", verify(r), "paper score %", score(r, 100, 110))
