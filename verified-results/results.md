# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T15:16:15.159403+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49828853461
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e6c0db2f6f2a10133bd25c357e7026901c3db9e9 (atomic ledger/results publication)
**Ledger generation:** 4394 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1003 | 88.605 | 67.563 | +4.05% | +1.21% | 3.29x | 10.0 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 23.862 | 78.237 | 73.665 | +3.67% | -0.17% | 1.54x | 6.7 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BASED/USD | 0.0521 | 76.377 | 68.351 | +5.40% | +1.07% | 1.27x | 11.5 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8046 | 67.832 | 71.986 | +6.15% | +0.22% | 0.47x | 12.4 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.54e-06 | 67.803 | 58.955 | +2.40% | +0.08% | 1.84x | 5.7 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TAO/USD | 148.5296 | 67.097 | 71.048 | +2.85% | -0.03% | 0.62x | 7.8 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SENT/USD | 0.024026 | 64.659 | 70.573 | +5.95% | +0.24% | 0.29x | 3.8 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | XMR/USD | 354.15 | 61.959 | 62.722 | +1.39% | +0.03% | 0.91x | 4.0 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ZBCN/USD | 0.001493 | 55.297 | 61.658 | +7.10% | -0.67% | 0.70x | 33.6 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | POL/USD | 0.05748 | 49.938 | 38.810 | +1.45% | +0.49% | 1.87x | 8.7 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 11 | FARTCOIN/USD | 0.0598 | 49.221 | 51.504 | +2.82% | +0.18% | 0.68x | 13.4 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | TRX/USD | 0.279797 | 44.158 | 41.639 | +0.38% | -0.05% | 1.28x | 2.0 | 2026-12-16T15:16:07.890965+00:00 | Not calibrated | WEAK 32/100 | HIGH 61/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 73.665 | 23.862 | -0.17% | 1.54x |
| 2 | TRUMP/USD | 71.986 | 0.8046 | +0.22% | 0.47x |
| 3 | TAO/USD | 71.048 | 148.5296 | -0.03% | 0.62x |
| 4 | SENT/USD | 70.573 | 0.024026 | +0.24% | 0.29x |
| 5 | BASED/USD | 68.351 | 0.0521 | +1.07% | 1.27x |
| 6 | ENA/USD | 67.563 | 0.1003 | +1.21% | 3.29x |
| 7 | XMR/USD | 62.722 | 354.15 | +0.03% | 0.91x |
| 8 | ZBCN/USD | 61.658 | 0.001493 | -0.67% | 0.70x |
| 9 | PEPE/USD | 58.955 | 3.54e-06 | +0.08% | 1.84x |
| 10 | FARTCOIN/USD | 51.504 | 0.0598 | +0.18% | 0.68x |
| 11 | TRX/USD | 41.639 | 0.279797 | -0.05% | 1.28x |
| 12 | POL/USD | 38.810 | 0.05748 | +0.49% | 1.87x |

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

- Persisted scans: 4394; predictions: 42621; observations: 2656447.
- Matured sampled outcomes across 1/6/24/48h: 125309; gap abstentions: 39967. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49828853461 · **Generation:** 4394 · **Legacy run:** 49828853461
**Main quote time:** 2026-12-16T15:16:15.159403+00:00 · **Legacy report time:** 2026-12-16T15:16:50.554562+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1003 | 88.61 | +1.21% | 3.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 23.862 | 78.24 | -0.17% | 1.54x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 3 | BASED/USD ⭐ | 0.0521 | 76.38 | +1.07% | 1.27x | STRONG 78/100 | HIGH 66/100 | Watch |
| 4 | TRUMP/USD | 0.8046 | 67.83 | +0.22% | 0.47x | MODERATE 59/100 | VERY_HIGH 81/100 | Watch |
| 5 | PEPE/USD ⭐ | 3.54e-06 | 67.80 | +0.08% | 1.84x | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | TAO/USD | 148.5296 | 67.10 | -0.03% | 0.62x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | SENT/USD | 0.024026 | 64.66 | +0.24% | 0.29x | MODERATE 62/100 | VERY_HIGH 82/100 | Watch |
| 8 | XMR/USD | 354.15 | 61.96 | +0.03% | 0.91x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 9 | ZBCN/USD | 0.001493 | 55.30 | -0.67% | 0.70x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 10 | POL/USD | 0.05748 | 49.94 | +0.49% | 1.87x | STRONG 70/100 | HIGH 60/100 | Watch |
| 11 | FARTCOIN/USD | 0.0598 | 49.22 | +0.18% | 0.68x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 12 | TRX/USD | 0.279797 | 44.16 | -0.05% | 1.28x | WEAK 32/100 | HIGH 61/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1002 | 89.46 | +1.21% | 3.29x | 4548 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | BASED/USD ⭐ | 0.05209 | 78.06 | +1.07% | 1.27x | 5097 | STRONG 79/100 | HIGH 66/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.535e-06 | 65.36 | +0.08% | 1.84x | 4470 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD, BASED/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
