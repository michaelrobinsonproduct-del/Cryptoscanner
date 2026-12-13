# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T01:25:36.867411+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49050462956
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1472f54803df72162c2c9dd0d2b36e5c698fcb2c (atomic ledger/results publication)
**Ledger generation:** 3956 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.78172 | 67.962 | 58.705 | +0.58% | +0.06% | 1.90x | 0.8 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LTC/USD | 40.2 | 66.080 | 58.839 | +0.90% | +0.25% | 1.60x | 5.0 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 723.63 | 60.216 | 63.278 | +1.35% | +0.01% | 0.69x | 2.3 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 57.41 | 54.528 | 58.052 | +0.56% | +0.21% | 0.54x | 1.7 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 47791.3 | 52.826 | 57.763 | +0.40% | +0.15% | 0.43x | 0.0 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | BNB/USD | 451.55 | 52.481 | 37.204 | +0.40% | +0.06% | 38.73x | 2.0 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 7 | HYPE/USD | 59.44 | 50.579 | 55.929 | +0.25% | -0.05% | 0.49x | 1.7 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1464.34 | 50.302 | 58.246 | +0.47% | +0.13% | 0.14x | 0.1 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XMR/USD | 347.09 | 47.773 | 47.068 | +0.75% | +0.10% | 1.02x | 26.3 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04728 | 44.374 | 39.229 | +0.90% | -0.32% | 1.67x | 2.1 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.4963 | 43.003 | 53.624 | +0.93% | -0.45% | 0.16x | 5.2 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PIEVERSE/USD | 4.7155 | 41.796 | 61.311 | +10.48% | -3.18% | 0.64x | 37.3 | 2026-12-13T01:25:29.232625+00:00 | Not calibrated | WEAK 11/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 63.278 | 723.63 | +0.01% | 0.69x |
| 2 | PIEVERSE/USD | 61.311 | 4.7155 | -3.18% | 0.64x |
| 3 | LTC/USD | 58.839 | 40.2 | +0.25% | 1.60x |
| 4 | XRP/USD | 58.705 | 0.78172 | +0.06% | 1.90x |
| 5 | ETH/USD | 58.246 | 1464.34 | +0.13% | 0.14x |
| 6 | SOL/USD | 58.052 | 57.41 | +0.21% | 0.54x |
| 7 | XBT/USD | 57.763 | 47791.3 | +0.15% | 0.43x |
| 8 | HYPE/USD | 55.929 | 59.44 | -0.05% | 0.49x |
| 9 | NEAR/USD | 53.624 | 2.4963 | -0.45% | 0.16x |
| 10 | XMR/USD | 47.068 | 347.09 | +0.10% | 1.02x |
| 11 | HBAR/USD | 39.229 | 0.04728 | -0.32% | 1.67x |
| 12 | BNB/USD | 37.204 | 451.55 | +0.06% | 38.73x |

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

- Persisted scans: 3956; predictions: 37700; observations: 2393868.
- Matured sampled outcomes across 1/6/24/48h: 109922; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 887 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49050462956 · **Generation:** 3956 · **Legacy run:** 49050462956
**Main quote time:** 2026-12-13T01:25:36.867411+00:00 · **Legacy report time:** 2026-12-13T01:26:21.981927+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78172 | 67.96 | +0.06% | 1.90x | STRONG 79/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 40.2 | 66.08 | +0.25% | 1.60x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 723.63 | 60.22 | +0.01% | 0.69x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD | 57.41 | 54.53 | +0.21% | 0.54x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD | 47791.3 | 52.83 | +0.15% | 0.43x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 6 | BNB/USD | 451.55 | 52.48 | +0.06% | 38.73x | STRONG 71/100 | HIGH 60/100 | Watch |
| 7 | HYPE/USD | 59.44 | 50.58 | -0.05% | 0.49x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ETH/USD | 1464.34 | 50.30 | +0.13% | 0.14x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 9 | XMR/USD | 347.09 | 47.77 | +0.10% | 1.02x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 10 | HBAR/USD | 0.04728 | 44.37 | -0.32% | 1.67x | WEAK 42/100 | HIGH 66/100 | Watch |
| 11 | NEAR/USD | 2.4963 | 43.00 | -0.45% | 0.16x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PIEVERSE/USD | 4.7155 | 41.80 | -3.18% | 0.64x | WEAK 11/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78167 | 61.41 | +0.06% | 1.90x | 15035 | STRONG 76/100 | HIGH 55/100 | Watch |
| 2 | LTC/USD ⭐ | 40.26 | 57.86 | +0.25% | 1.60x | 15314 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD | 3.8384 | 55.52 | +0.20% | 3.07x | 5561 | STRONG 83/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XRP/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
