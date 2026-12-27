# A journal that tells you your expensive habit

![5 pages: a trading journal](cover.png)

You write one line per trade. It shows which habit costs you the most.

## Run it

You need Python. Nothing else to install, no account, no key.

```
$ python read.py

9 trades, 3 won. Result: -$3,313

YOUR HABITS, the most expensive first
  1. No "I am wrong if": 6 trades: -$3,531
  2. You keep losers 68 days and winners 12 days: -$3,531
  3. No reason written: 3 trades: -$2,665
  4. You bought more while you were losing: 3 times (SOL): -$2,665
  5. Bigger bet right after a loss: 1 time: -$970

Pick only number 1. Write one rule against it. Read it before the next trade.
```

The example trades use real closing prices.

## Your turn

1. Open [`journal.csv`](journal.csv) in Excel or any editor
2. One line per trade. **why** and **wrong_if** before you buy, never after
3. Every Sunday: `python read.py journal.csv`

| Column | Example |
|---|---|
| buy_date | 2026-04-07 |
| coin | BTC |
| why | above the 50-day line |
| wrong_if | closes under 66000 |
| dollars | 1000 |
| buy_price | 71924 |
| sell_date | empty while you hold it |
| sell_price | today's price while you hold it |

## Ask Claude about it

```text
Read journal.csv like a stranger.
Which one habit cost me the most? Prove it with the dates.
How much would I have if I had not done it?
Then write one rule against it, 12 words at most.
```

Made with Claude Code by [@EnthusiastXBT](https://x.com/EnthusiastXBT).
