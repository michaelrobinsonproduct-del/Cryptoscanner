# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T12:25:58.772743+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48781283399
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3a93dbd378eb03426b711e8e2c1c1e46eadebec3 (atomic ledger/results publication)
**Ledger generation:** 3792 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AKE/USD | 0.00057518 | 87.763 | 65.154 | +8.01% | +1.52% | 4.76x | 23.3 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | XLM/USD | 0.120428 | 80.247 | 69.891 | +2.67% | -0.27% | 2.17x | 4.4 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 4.6606 | 78.502 | 66.891 | +6.37% | -0.68% | 12.17x | 21.4 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | GBP/USD | 1.29563 | 72.610 | 57.633 | +0.40% | -0.00% | 3.89x | 0.4 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CAP/USD | 0.105267 | 70.816 | 71.012 | +4.94% | +0.71% | 0.62x | 6.1 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.631 | 66.822 | 55.653 | +0.47% | -0.19% | 2.21x | 5.3 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SENT/USD | 0.024532 | 66.150 | 66.599 | +5.70% | +0.04% | 0.93x | 8.6 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | LTC/USD | 36.52 | 65.737 | 63.151 | +1.36% | +0.36% | 1.08x | 2.7 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0961 | 60.348 | 60.105 | +3.44% | -0.10% | 1.08x | 10.4 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5762 | 59.556 | 61.498 | +1.05% | -0.24% | 0.93x | 1.7 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 11 | TAO/USD | 145.1294 | 59.505 | 45.983 | +0.32% | +0.13% | 2.29x | 7.2 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XAUT/USD | 3708.3 | 59.494 | 44.885 | +1.40% | -0.08% | 2.61x | 0.3 | 2026-12-11T12:25:51.584108+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 71.012 | 0.105267 | +0.71% | 0.62x |
| 2 | XLM/USD | 69.891 | 0.120428 | -0.27% | 2.17x |
| 3 | PIEVERSE/USD | 66.891 | 4.6606 | -0.68% | 12.17x |
| 4 | SENT/USD | 66.599 | 0.024532 | +0.04% | 0.93x |
| 5 | AKE/USD | 65.154 | 0.00057518 | +1.52% | 4.76x |
| 6 | LTC/USD | 63.151 | 36.52 | +0.36% | 1.08x |
| 7 | SUI/USD | 61.498 | 0.5762 | -0.24% | 0.93x |
| 8 | ENA/USD | 60.105 | 0.0961 | -0.10% | 1.08x |
| 9 | GBP/USD | 57.633 | 1.29563 | -0.00% | 3.89x |
| 10 | NEAR/USD | 55.653 | 2.631 | -0.19% | 2.21x |
| 11 | TAO/USD | 45.983 | 145.1294 | +0.13% | 2.29x |
| 12 | XAUT/USD | 44.885 | 3708.3 | -0.08% | 2.61x |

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

- Persisted scans: 3792; predictions: 35755; observations: 2295375.
- Matured sampled outcomes across 1/6/24/48h: 102157; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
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

**Writer:** 48781283399 · **Generation:** 3792 · **Legacy run:** 48781283399
**Main quote time:** 2026-12-11T12:25:58.772743+00:00 · **Legacy report time:** 2026-12-11T12:26:45.682795+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00057518 | 87.76 | +1.52% | 4.76x | STRONG 99/100 | VERY_HIGH 72/100 | Watch |
| 2 | XLM/USD | 0.120428 | 80.25 | -0.27% | 2.17x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | PIEVERSE/USD | 4.6606 | 78.50 | -0.68% | 12.17x | MODERATE 59/100 | VERY_HIGH 78/100 | Watch |
| 4 | GBP/USD | 1.29563 | 72.61 | -0.00% | 3.89x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | CAP/USD | 0.105267 | 70.82 | +0.71% | 0.62x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 6 | NEAR/USD | 2.631 | 66.82 | -0.19% | 2.21x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | SENT/USD | 0.024532 | 66.15 | +0.04% | 0.93x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 8 | LTC/USD ⭐ | 36.52 | 65.74 | +0.36% | 1.08x | STRONG 78/100 | HIGH 62/100 | Watch |
| 9 | ENA/USD | 0.0961 | 60.35 | -0.10% | 1.08x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 10 | SUI/USD | 0.5762 | 59.56 | -0.24% | 0.93x | WEAK 35/100 | HIGH 68/100 | Watch |
| 11 | TAO/USD | 145.1294 | 59.51 | +0.13% | 2.29x | STRONG 75/100 | HIGH 55/100 | Watch |
| 12 | XAUT/USD | 3708.3 | 59.49 | -0.08% | 2.61x | MODERATE 60/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00057535 | 83.64 | +1.52% | 4.76x | 4211 | STRONG 92/100 | VERY_HIGH 82/100 | Watch |
| 2 | DOT/USD | 0.5492 | 73.22 | +0.46% | 1.93x | 11385 | STRONG 82/100 | HIGH 60/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 36.58 | 66.24 | +0.36% | 1.08x | 15444 | STRONG 78/100 | HIGH 62/100 | Watch |

**Same-run overlap:** AKE/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
