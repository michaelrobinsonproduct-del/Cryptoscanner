# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T18:20:09.685898+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49612404099
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f038bd3a1720024e5173477abaf05ed516b03192 (atomic ledger/results publication)
**Ledger generation:** 4278 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.82 | 109.335 | 85.971 | +4.76% | +1.67% | 11.77x | 4.7 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.09719 | 98.987 | 94.333 | +6.80% | -1.24% | 2.09x | 11.3 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | LIGHTER/USD | 2.176 | 95.421 | 65.026 | +9.35% | +3.08% | 2.96x | 23.1 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | STRONG 93/100 | EXTREME 89/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1410.86 | 86.807 | 68.777 | +1.97% | +0.61% | 4.59x | 0.1 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ADA/USD | 0.12153 | 84.123 | 66.733 | +3.25% | +0.48% | 3.18x | 6.1 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.75475 | 79.942 | 63.733 | +1.26% | +0.24% | 3.36x | 0.1 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | STRK/USD | 0.04443 | 79.782 | 69.553 | +4.96% | +0.32% | 1.86x | 22.6 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Consider small entry | WATCH |
| 8 | FARTCOIN/USD | 0.05752 | 79.438 | 64.229 | +5.52% | +2.71% | 1.16x | 24.4 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | SOL/USD | 56.11 | 74.695 | 57.368 | +0.47% | +0.47% | 8.80x | 1.8 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | QNT/USD | 114.58 | 66.807 | 66.667 | +3.05% | +0.28% | 0.87x | 5.2 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 11 | MORPHO/USD | 1.29931 | 66.762 | 42.783 | +1.62% | +1.80% | 13.37x | 0.1 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Watch | WATCH |
| 12 | LINK/USD | 7.05926 | 65.503 | 68.112 | +2.46% | +0.52% | 0.48x | 8.2 | 2026-12-15T18:20:01.796915+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.333 | 0.09719 | -1.24% | 2.09x |
| 2 | HYPE/USD | 85.971 | 63.82 | +1.67% | 11.77x |
| 3 | STRK/USD | 69.553 | 0.04443 | +0.32% | 1.86x |
| 4 | ETH/USD | 68.777 | 1410.86 | +0.61% | 4.59x |
| 5 | LINK/USD | 68.112 | 7.05926 | +0.52% | 0.48x |
| 6 | ADA/USD | 66.733 | 0.12153 | +0.48% | 3.18x |
| 7 | QNT/USD | 66.667 | 114.58 | +0.28% | 0.87x |
| 8 | LIGHTER/USD | 65.026 | 2.176 | +3.08% | 2.96x |
| 9 | FARTCOIN/USD | 64.229 | 0.05752 | +2.71% | 1.16x |
| 10 | XRP/USD | 63.733 | 0.75475 | +0.24% | 3.36x |
| 11 | SOL/USD | 57.368 | 56.11 | +0.47% | 8.80x |
| 12 | MORPHO/USD | 42.783 | 1.29931 | +1.80% | 13.37x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 4278; predictions: 41248; observations: 2587153.
- Matured sampled outcomes across 1/6/24/48h: 122141; gap abstentions: 38099. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49612404099 · **Generation:** 4278 · **Legacy run:** 49612404099
**Main quote time:** 2026-12-15T18:20:09.685898+00:00 · **Legacy report time:** 2026-12-15T18:20:41.411299+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.82 | 109.34 | +1.67% | 11.77x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.09719 | 98.99 | -1.24% | 2.09x | STRONG 74/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | LIGHTER/USD | 2.176 | 95.42 | +3.08% | 2.96x | STRONG 93/100 | EXTREME 89/100 | Do nothing |
| 4 | ETH/USD ⭐ | 1410.86 | 86.81 | +0.61% | 4.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.12153 | 84.12 | +0.48% | 3.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD | 0.75475 | 79.94 | +0.24% | 3.36x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | STRK/USD ⭐ | 0.04443 | 79.78 | +0.32% | 1.86x | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 8 | FARTCOIN/USD ⭐ | 0.05752 | 79.44 | +2.71% | 1.16x | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 9 | SOL/USD | 56.11 | 74.70 | +0.47% | 8.80x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 10 | QNT/USD | 114.58 | 66.81 | +0.28% | 0.87x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 11 | MORPHO/USD | 1.29931 | 66.76 | +1.80% | 13.37x | STRONG 88/100 | HIGH 67/100 | Watch |
| 12 | LINK/USD | 7.05926 | 65.50 | +0.52% | 0.48x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.98 | 98.02 | +1.67% | 11.77x | 16755 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.12159 | 84.93 | +0.48% | 3.18x | 7464 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD ⭐ | 0.04443 | 84.04 | +0.32% | 1.86x | 10581 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 4 | FARTCOIN/USD ⭐ | 0.05734 | 83.30 | +2.71% | 1.16x | 2708 | STRONG 77/100 | VERY_HIGH 74/100 | Watch |
| 5 | ETH/USD ⭐ | 1411.56 | 82.56 | +0.61% | 4.59x | 48658 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | UNI/USD | 3.9032 | 79.33 | +0.64% | 40.05x | 9187 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | ZBCN/USD | 0.001421 | 78.41 | +2.01% | 1.31x | 4242 | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** HYPE/USD, ETH/USD, ADA/USD, STRK/USD, FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
