# AgentReceipt — proof before outcome for AI trading agents

Every AI trading bot claims it called the move. Almost none can prove the
call existed before the move happened. AgentReceipt fixes that one thing:
the agent commits a hashed paper signal **before** its outcome window,
the manifest is anchored on Arweave permanent storage, and scoring after
the window is honest — including negative results and "flat" decisions.

## What it does
1. `commit(signal)` — signal = agent, pair, direction (long/short/flat),
   plain-English reason, horizon. Returns a SHA-256 hash + timestamp.
2. `verify(record)` — anyone can recompute the hash; editing direction or
   reason after the fact breaks it (test proves this).
3. `score(record, entry, exit)` — paper return % for the committed
   direction. No cherry-picking: flat scores 0, wrong long scores negative.

Paper signals only. No exchange account, no deposit, no real orders, no
profit claim. This is an accountability layer for AI agent economies —
the receipt comes before the result.

## How to run
```bash
python3 agent_receipt.py        # demo commit + verify + score
python3 test_agent_receipt.py   # PASS
```

## Track fit (Decentralize AI, MEXC)
AI-powered trading + AI agent economies: as agents start moving money,
exchanges and users need a public track record that cannot be backdated.
Arweave anchoring makes the manifest permanent; the same pattern powered
ModelProof (Round 1 Arweave winner) applied to model files.
