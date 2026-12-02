# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T18:18:29.302428+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46937279590
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 353a7924041afb3eaed890da86b9d3aa7e9a5666 (atomic ledger/results publication)
**Ledger generation:** 2762 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.10081 | 75.247 | 64.182 | +9.02% | +0.47% | 1.87x | 35.8 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 2 | SPACE/USD | 0.00671 | 68.802 | 65.534 | +9.68% | +1.01% | 0.82x | 22.4 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1204 | 68.734 | 55.193 | +4.06% | +0.08% | 2.31x | 8.3 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 4 | TAO/USD | 183.5377 | 67.808 | 54.748 | +1.05% | -0.39% | 5.29x | 4.3 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | MON/USD | 0.00884 | 61.560 | 56.308 | +2.55% | +0.68% | 1.18x | 11.3 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 6 | QNT/USD | 145.75 | 58.198 | 48.225 | +1.64% | -1.01% | 4.65x | 4.8 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | MODERATE 59/100 | HIGH 65/100 | Watch | WATCH |
| 7 | SENT/USD | 0.026838 | 56.676 | 60.867 | +4.65% | -0.00% | 0.58x | 6.3 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | WEAK 33/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1667.39 | 51.060 | 57.388 | +0.35% | -0.08% | 0.41x | 0.1 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PENGU/USD | 0.004454 | 45.733 | 34.740 | +0.70% | -0.80% | 33.84x | 4.5 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 10 | TRX/USD | 0.291203 | 44.569 | 47.276 | +1.02% | -0.01% | 0.74x | 0.0 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | LINK/USD | 8.95207 | 39.629 | 49.850 | +0.52% | -0.13% | 0.04x | 2.5 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3641.9 | 33.581 | 43.098 | +1.47% | +0.02% | 0.04x | 0.3 | 2026-12-02T18:18:20.431994+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SPACE/USD | 65.534 | 0.00671 | +1.01% | 0.82x |
| 2 | USELESS/USD | 64.182 | 0.10081 | +0.47% | 1.87x |
| 3 | SENT/USD | 60.867 | 0.026838 | -0.00% | 0.58x |
| 4 | ETH/USD | 57.388 | 1667.39 | -0.08% | 0.41x |
| 5 | MON/USD | 56.308 | 0.00884 | +0.68% | 1.18x |
| 6 | PONS/USD | 55.193 | 0.1204 | +0.08% | 2.31x |
| 7 | TAO/USD | 54.748 | 183.5377 | -0.39% | 5.29x |
| 8 | LINK/USD | 49.850 | 8.95207 | -0.13% | 0.04x |
| 9 | QNT/USD | 48.225 | 145.75 | -1.01% | 4.65x |
| 10 | TRX/USD | 47.276 | 0.291203 | -0.01% | 0.74x |
| 11 | XAUT/USD | 43.098 | 3641.9 | +0.02% | 0.04x |
| 12 | PENGU/USD | 34.740 | 0.004454 | -0.80% | 33.84x |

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

- Persisted scans: 2762; predictions: 25210; observations: 1674909.
- Matured sampled outcomes across 1/6/24/48h: 69434; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 330 (sampled only; not a success-rate estimate).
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

**Writer:** 46937279590 · **Generation:** 2762 · **Legacy run:** 46937279590
**Main quote time:** 2026-12-02T18:18:29.302428+00:00 · **Legacy report time:** 2026-12-02T18:19:25.770490+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.10081 | 75.25 | +0.47% | 1.87x | STRONG 78/100 | HIGH 67/100 | Consider small entry |
| 2 | SPACE/USD | 0.00671 | 68.80 | +1.01% | 0.82x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 3 | PONS/USD ⭐ | 0.1204 | 68.73 | +0.08% | 2.31x | STRONG 89/100 | HIGH 67/100 | Watch |
| 4 | TAO/USD | 183.5377 | 67.81 | -0.39% | 5.29x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | MON/USD ⭐ | 0.00884 | 61.56 | +0.68% | 1.18x | STRONG 71/100 | HIGH 68/100 | Watch |
| 6 | QNT/USD | 145.75 | 58.20 | -1.01% | 4.65x | MODERATE 59/100 | HIGH 65/100 | Watch |
| 7 | SENT/USD | 0.026838 | 56.68 | -0.00% | 0.58x | WEAK 33/100 | EXTREME 88/100 | Do nothing |
| 8 | ETH/USD | 1667.39 | 51.06 | -0.08% | 0.41x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PENGU/USD | 0.004454 | 45.73 | -0.80% | 33.84x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 10 | TRX/USD | 0.291203 | 44.57 | -0.01% | 0.74x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | LINK/USD | 8.95207 | 39.63 | -0.13% | 0.04x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XAUT/USD | 3641.9 | 33.58 | +0.02% | 0.04x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.10116 | 79.17 | +0.47% | 1.87x | 3511 | STRONG 85/100 | HIGH 67/100 | Consider small entry |
| 2 | PONS/USD ⭐ | 0.1205 | 70.18 | +0.08% | 2.31x | 1935 | STRONG 90/100 | HIGH 67/100 | Watch |
| 3 | MON/USD ⭐ | 0.00886 | 66.67 | +0.68% | 1.18x | 14365 | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** USELESS/USD, PONS/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
