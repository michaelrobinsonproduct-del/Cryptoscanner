# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T14:04:23.275195+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48796731162
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c2c38d57d9721507c8fbd921e20edc48af5eb79f (atomic ledger/results publication)
**Ledger generation:** 3799 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3282 | 81.556 | 74.923 | +8.00% | +0.55% | 1.39x | 21.4 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 2 | LTC/USD | 37.11 | 81.467 | 73.287 | +3.00% | +0.13% | 1.75x | 5.4 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SENT/USD | 0.0254 | 79.222 | 71.550 | +9.44% | +0.39% | 1.57x | 8.7 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | FIGHT/USD | 0.03438 | 61.990 | 57.504 | +9.70% | +0.41% | 1.25x | 43.6 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | GBP/USD | 1.29417 | 55.819 | 56.918 | +0.29% | -0.01% | 0.89x | 0.2 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | AUD/USD | 0.65227 | 53.952 | 39.197 | +0.50% | -0.05% | 8.37x | 2.5 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XLM/USD | 0.117982 | 50.131 | 53.442 | +0.59% | -0.58% | 0.96x | 1.2 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | XAUT/USD | 3700.5 | 44.531 | 42.787 | +1.19% | -0.08% | 1.22x | 0.3 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | PAXG/USD | 3697.05 | 43.383 | 44.595 | +1.33% | +0.01% | 0.87x | 3.2 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5489 | 42.758 | 51.540 | +2.96% | -0.49% | 0.37x | 5.5 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.06942 | 42.542 | 40.200 | +1.30% | -0.82% | 1.64x | 5.8 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 12 | TRUST/USD | 0.07837 | 41.324 | 56.274 | +4.73% | -1.40% | 0.20x | 30.7 | 2026-12-11T14:04:15.061736+00:00 | Not calibrated | WEAK 16/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 74.923 | 0.3282 | +0.55% | 1.39x |
| 2 | LTC/USD | 73.287 | 37.11 | +0.13% | 1.75x |
| 3 | SENT/USD | 71.550 | 0.0254 | +0.39% | 1.57x |
| 4 | FIGHT/USD | 57.504 | 0.03438 | +0.41% | 1.25x |
| 5 | GBP/USD | 56.918 | 1.29417 | -0.01% | 0.89x |
| 6 | TRUST/USD | 56.274 | 0.07837 | -1.40% | 0.20x |
| 7 | XLM/USD | 53.442 | 0.117982 | -0.58% | 0.96x |
| 8 | DOT/USD | 51.540 | 0.5489 | -0.49% | 0.37x |
| 9 | PAXG/USD | 44.595 | 3697.05 | +0.01% | 0.87x |
| 10 | XAUT/USD | 42.787 | 3700.5 | -0.08% | 1.22x |
| 11 | CC/USD | 40.200 | 0.06942 | -0.82% | 1.64x |
| 12 | AUD/USD | 39.197 | 0.65227 | -0.05% | 8.37x |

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

- Persisted scans: 3799; predictions: 35839; observations: 2299551.
- Matured sampled outcomes across 1/6/24/48h: 102512; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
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

**Writer:** 48796731162 · **Generation:** 3799 · **Legacy run:** 48796731162
**Main quote time:** 2026-12-11T14:04:23.275195+00:00 · **Legacy report time:** 2026-12-11T14:05:00.414802+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3282 | 81.56 | +0.55% | 1.39x | STRONG 86/100 | HIGH 67/100 | Watch |
| 2 | LTC/USD ⭐ | 37.11 | 81.47 | +0.13% | 1.75x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | SENT/USD ⭐ | 0.0254 | 79.22 | +0.39% | 1.57x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 4 | FIGHT/USD ⭐ | 0.03438 | 61.99 | +0.41% | 1.25x | MODERATE 61/100 | EXTREME 89/100 | Do nothing |
| 5 | GBP/USD | 1.29417 | 55.82 | -0.01% | 0.89x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 6 | AUD/USD | 0.65227 | 53.95 | -0.05% | 8.37x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 7 | XLM/USD | 0.117982 | 50.13 | -0.58% | 0.96x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 8 | XAUT/USD | 3700.5 | 44.53 | -0.08% | 1.22x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | PAXG/USD | 3697.05 | 43.38 | +0.01% | 0.87x | WEAK 42/100 | HIGH 62/100 | Watch |
| 10 | DOT/USD | 0.5489 | 42.76 | -0.49% | 0.37x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | CC/USD | 0.06942 | 42.54 | -0.82% | 1.64x | WEAK 41/100 | HIGH 66/100 | Watch |
| 12 | TRUST/USD | 0.07837 | 41.32 | -1.40% | 0.20x | WEAK 16/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 37.11 | 80.59 | +0.13% | 1.75x | 15462 | STRONG 85/100 | HIGH 55/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.3269 | 79.63 | +0.55% | 1.39x | 3272 | STRONG 80/100 | HIGH 67/100 | Watch |
| 3 | FIGHT/USD ⭐ | 0.03458 | 74.80 | +0.41% | 1.25x | 3780 | STRONG 72/100 | VERY_HIGH 79/100 | Watch |
| 4 | SENT/USD ⭐ | 0.025435 | 73.99 | +0.39% | 1.57x | 4237 | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 5 | TON/USD | 0.766 | 65.53 | +0.39% | 7.53x | 2133 | STRONG 83/100 | HIGH 66/100 | Watch |

**Same-run overlap:** GRASS/USD, LTC/USD, SENT/USD, FIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
