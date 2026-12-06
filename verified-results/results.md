# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T10:06:17.321485+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47636471211
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 51088abb52f5acfddfc3a64ed6de6114d5074a6f (atomic ledger/results publication)
**Ledger generation:** 3229 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.183 | 112.648 | 95.720 | +6.23% | +0.39% | 4.07x | 5.8 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 59.47 | 107.677 | 90.304 | +5.16% | +0.57% | 2.45x | 1.7 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1410.94 | 107.157 | 98.745 | +6.25% | +0.83% | 1.43x | 0.1 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | BCH/USD | 170.4 | 106.178 | 86.458 | +7.94% | +0.94% | 4.03x | 10.6 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | STRK/USD | 0.06714 | 102.212 | 77.681 | +5.68% | +1.91% | 3.27x | 34.2 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 95/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 44662.1 | 100.886 | 81.576 | +3.80% | +0.86% | 3.83x | 0.0 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XDG/USD | 0.0464125 | 98.030 | 84.330 | +4.32% | +0.85% | 1.95x | 1.8 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | UNI/USD | 3.8767 | 95.682 | 77.462 | +3.52% | +0.64% | 5.44x | 4.4 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | PEPE/USD | 3.165e-06 | 90.905 | 86.677 | +5.29% | +0.35% | 1.25x | 3.2 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BNB/USD | 442.52 | 89.731 | 78.235 | +4.18% | +0.59% | 1.86x | 1.4 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | HYPE/USD | 61.49 | 87.009 | 85.456 | +4.70% | +0.77% | 0.77x | 4.9 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TAO/USD | 150.4842 | 86.094 | 82.325 | +4.41% | +0.05% | 1.35x | 7.1 | 2026-12-06T10:06:09.553129+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 98.745 | 1410.94 | +0.83% | 1.43x |
| 2 | INJ/USD | 95.720 | 5.183 | +0.39% | 4.07x |
| 3 | SOL/USD | 90.304 | 59.47 | +0.57% | 2.45x |
| 4 | PEPE/USD | 86.677 | 3.165e-06 | +0.35% | 1.25x |
| 5 | BCH/USD | 86.458 | 170.4 | +0.94% | 4.03x |
| 6 | HYPE/USD | 85.456 | 61.49 | +0.77% | 0.77x |
| 7 | XDG/USD | 84.330 | 0.0464125 | +0.85% | 1.95x |
| 8 | TAO/USD | 82.325 | 150.4842 | +0.05% | 1.35x |
| 9 | XBT/USD | 81.576 | 44662.1 | +0.86% | 3.83x |
| 10 | BNB/USD | 78.235 | 442.52 | +0.59% | 1.86x |
| 11 | STRK/USD | 77.681 | 0.06714 | +1.91% | 3.27x |
| 12 | UNI/USD | 77.462 | 3.8767 | +0.64% | 5.44x |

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

- Persisted scans: 3229; predictions: 29709; observations: 1958349.
- Matured sampled outcomes across 1/6/24/48h: 83276; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 513 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47636471211 · **Generation:** 3229 · **Legacy run:** 47636471211
**Main quote time:** 2026-12-06T10:06:17.321485+00:00 · **Legacy report time:** 2026-12-06T10:06:43.704143+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.183 | 112.65 | +0.39% | 4.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 59.47 | 107.68 | +0.57% | 2.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1410.94 | 107.16 | +0.83% | 1.43x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | BCH/USD ⭐ | 170.4 | 106.18 | +0.94% | 4.03x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | STRK/USD ⭐ | 0.06714 | 102.21 | +1.91% | 3.27x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 44662.1 | 100.89 | +0.86% | 3.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XDG/USD ⭐ | 0.0464125 | 98.03 | +0.85% | 1.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | UNI/USD ⭐ | 3.8767 | 95.68 | +0.64% | 5.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | PEPE/USD ⭐ | 3.165e-06 | 90.90 | +0.35% | 1.25x | STRONG 90/100 | HIGH 62/100 | Watch |
| 10 | BNB/USD ⭐ | 442.52 | 89.73 | +0.59% | 1.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | HYPE/USD | 61.49 | 87.01 | +0.77% | 0.77x | STRONG 74/100 | HIGH 62/100 | Watch |
| 12 | TAO/USD | 150.4842 | 86.09 | +0.05% | 1.35x | STRONG 78/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.18 | 100.00 | +0.39% | 4.07x | 23377 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 59.47 | 100.00 | +0.57% | 2.45x | 75547 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 44684.7 | 100.00 | +0.86% | 3.83x | 292555 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0464401 | 100.00 | +0.85% | 1.95x | 24935 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD ⭐ | 0.0674 | 98.72 | +1.91% | 3.27x | 30453 | STRONG 99/100 | VERY_HIGH 77/100 | Watch |
| 6 | BNB/USD ⭐ | 442.65 | 98.35 | +0.59% | 1.86x | 13060 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | UNI/USD ⭐ | 3.8794 | 95.78 | +0.64% | 5.44x | 20982 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ETH/USD ⭐ | 1410.85 | 94.98 | +0.83% | 1.43x | 96032 | STRONG 100/100 | HIGH 55/100 | Watch |
| 9 | ARB/USD | 0.1056 | 91.74 | +1.24% | 15.86x | 5149 | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 10 | BCH/USD ⭐ | 170.4 | 90.88 | +0.94% | 4.03x | 8437 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | AAVE/USD | 79.13 | 87.12 | +0.35% | 4.37x | 9252 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 12 | PEPE/USD ⭐ | 3.159e-06 | 84.74 | +0.35% | 1.25x | 10499 | STRONG 87/100 | HIGH 62/100 | Watch |

**Same-run overlap:** INJ/USD, SOL/USD, ETH/USD, BCH/USD, STRK/USD, XBT/USD, XDG/USD, UNI/USD, PEPE/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
