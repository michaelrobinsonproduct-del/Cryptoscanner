# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T00:42:33.724319+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50560045515
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** db28026def5eff0a1e55043d91929bb4605fa99a (atomic ledger/results publication)
**Ledger generation:** 4732 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.536 | 89.442 | 65.043 | +3.36% | +1.88% | 4.12x | 5.4 | 2026-12-20T00:42:25.411815+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.439 | 62.291 | 51.413 | +0.64% | +0.64% | 1.77x | 3.3 | 2026-12-20T00:42:25.411815+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 66.84 | 59.665 | 57.937 | +0.53% | +0.59% | 0.88x | 1.5 | 2026-12-20T00:42:25.411815+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003435 | 51.758 | 34.269 | +0.35% | +0.50% | 12.81x | 2.9 | 2026-12-20T00:42:25.411815+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 5 | TAO/USD | 179.1836 | 48.697 | 55.095 | +0.38% | +0.17% | 0.28x | 5.1 | 2026-12-20T00:42:25.411815+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1568 | 44.112 | 38.727 | +1.95% | +0.19% | 1.44x | 12.8 | 2026-12-20T00:42:25.411815+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | DCR/USD | 7.667 | 37.703 | 35.848 | +0.75% | +0.10% | 1.13x | 1.3 | 2026-12-20T00:42:25.411815+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5987 | 36.963 | 35.632 | +0.60% | +0.29% | 0.99x | 3.3 | 2026-12-20T00:42:25.411815+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.002924 | 35.113 | 42.095 | +0.83% | +0.31% | 0.15x | 3.4 | 2026-12-20T00:42:25.411815+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 65.043 | 29.536 | +1.88% | 4.12x |
| 2 | HYPE/USD | 57.937 | 66.84 | +0.59% | 0.88x |
| 3 | TAO/USD | 55.095 | 179.1836 | +0.17% | 0.28x |
| 4 | NEAR/USD | 51.413 | 2.439 | +0.64% | 1.77x |
| 5 | PUMP/USD | 42.095 | 0.002924 | +0.31% | 0.15x |
| 6 | PONS/USD | 38.727 | 0.1568 | +0.19% | 1.44x |
| 7 | DCR/USD | 35.848 | 7.667 | +0.10% | 1.13x |
| 8 | DOT/USD | 35.632 | 0.5987 | +0.29% | 0.99x |
| 9 | PENGU/USD | 34.269 | 0.003435 | +0.50% | 12.81x |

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

- Persisted scans: 4732; predictions: 46637; observations: 2859375.
- Matured sampled outcomes across 1/6/24/48h: 137434; gap abstentions: 45146. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50560045515 · **Generation:** 4732 · **Legacy run:** 50560045515
**Main quote time:** 2026-12-20T00:42:33.724319+00:00 · **Legacy report time:** 2026-12-20T00:43:05.035160+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.536 | 89.44 | +1.88% | 4.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.439 | 62.29 | +0.64% | 1.77x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD | 66.84 | 59.67 | +0.59% | 0.88x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 4 | PENGU/USD | 0.003435 | 51.76 | +0.50% | 12.81x | STRONG 81/100 | HIGH 60/100 | Watch |
| 5 | TAO/USD | 179.1836 | 48.70 | +0.17% | 0.28x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 6 | PONS/USD ⭐ | 0.1568 | 44.11 | +0.19% | 1.44x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 7 | DCR/USD ⭐ | 7.667 | 37.70 | +0.10% | 1.13x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |
| 8 | DOT/USD | 0.5987 | 36.96 | +0.29% | 0.99x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 9 | PUMP/USD | 0.002924 | 35.11 | +0.31% | 0.15x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.546 | 84.96 | +1.88% | 4.12x | 6635 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.4384 | 55.60 | +0.64% | 1.77x | 9633 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 3 | PONS/USD ⭐ | 0.157 | 52.44 | +0.19% | 1.44x | 4944 | STRONG 71/100 | HIGH 67/100 | Watch |
| 4 | VET/USD | 0.004685 | 51.91 | +1.92% | 2.10x | 1075 | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 5 | DCR/USD ⭐ | 7.667 | 44.98 | +0.10% | 1.13x | 2921 | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** VVV/USD, NEAR/USD, PONS/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
