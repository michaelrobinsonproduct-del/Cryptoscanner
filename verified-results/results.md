# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T15:33:52.435818+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51096264206
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e21288c038ae3ccd2d4f547cccabd41ba11b2b1b (atomic ledger/results publication)
**Ledger generation:** 5035 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 590; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10287 | 113.365 | 95.615 | +6.72% | +0.55% | 5.12x | 8.8 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ONDO/USD | 0.15173 | 71.217 | 67.945 | +2.74% | +0.23% | 1.21x | 12.5 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 3 | LTC/USD | 42.1 | 69.027 | 54.622 | +1.06% | -0.12% | 5.24x | 4.8 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4495 | 67.538 | 48.139 | +2.14% | +0.88% | 5.76x | 6.2 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 5 | TRX/USD | 0.278965 | 65.810 | 50.764 | +0.55% | +0.01% | 4.63x | 0.0 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 45461.9 | 63.237 | 62.154 | +1.03% | -0.11% | 1.17x | 0.1 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.73492 | 63.058 | 61.415 | +4.32% | +0.16% | 1.08x | 24.5 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | FET/USD | 0.0796 | 49.079 | 33.449 | +0.76% | +0.13% | 2.91x | 12.6 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 9 | CC/USD | 0.08172 | 47.900 | 48.610 | +1.82% | -0.58% | 1.22x | 6.1 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | CAP/USD | 0.097232 | 43.620 | 42.685 | +1.81% | -0.10% | 1.15x | 6.2 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | DCR/USD | 7.46 | 39.442 | 44.257 | +2.19% | +0.13% | 0.45x | 4.0 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | ENSO/USD | 0.3228 | 34.897 | 28.537 | +0.31% | +0.62% | 1.32x | 9.3 | 2026-12-22T15:33:43.092351+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.615 | 0.10287 | +0.55% | 5.12x |
| 2 | ONDO/USD | 67.945 | 0.15173 | +0.23% | 1.21x |
| 3 | XBT/USD | 62.154 | 45461.9 | -0.11% | 1.17x |
| 4 | DGAI/USD | 61.415 | 0.73492 | +0.16% | 1.08x |
| 5 | LTC/USD | 54.622 | 42.1 | -0.12% | 5.24x |
| 6 | TRX/USD | 50.764 | 0.278965 | +0.01% | 4.63x |
| 7 | CC/USD | 48.610 | 0.08172 | -0.58% | 1.22x |
| 8 | PEARL/USD | 48.139 | 1.4495 | +0.88% | 5.76x |
| 9 | DCR/USD | 44.257 | 7.46 | +0.13% | 0.45x |
| 10 | CAP/USD | 42.685 | 0.097232 | -0.10% | 1.15x |
| 11 | FET/USD | 33.449 | 0.0796 | +0.13% | 2.91x |
| 12 | ENSO/USD | 28.537 | 0.3228 | +0.62% | 1.32x |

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

- Persisted scans: 5035; predictions: 49065; observations: 3041620.
- Matured sampled outcomes across 1/6/24/48h: 143503; gap abstentions: 49017. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1002 (sampled only; not a success-rate estimate).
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

**Writer:** 51096264206 · **Generation:** 5035 · **Legacy run:** 51096264206
**Main quote time:** 2026-12-22T15:33:52.435818+00:00 · **Legacy report time:** 2026-12-22T15:34:47.099162+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10287 | 113.36 | +0.55% | 5.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.15173 | 71.22 | +0.23% | 1.21x | STRONG 76/100 | HIGH 68/100 | Watch |
| 3 | LTC/USD | 42.1 | 69.03 | -0.12% | 5.24x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.4495 | 67.54 | +0.88% | 5.76x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 5 | TRX/USD | 0.278965 | 65.81 | +0.01% | 4.63x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 45461.9 | 63.24 | -0.11% | 1.17x | WEAK 42/100 | HIGH 68/100 | Watch |
| 7 | DGAI/USD ⭐ | 0.73492 | 63.06 | +0.16% | 1.08x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 8 | FET/USD | 0.0796 | 49.08 | +0.13% | 2.91x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 9 | CC/USD | 0.08172 | 47.90 | -0.58% | 1.22x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | CAP/USD | 0.097232 | 43.62 | -0.10% | 1.15x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | DCR/USD | 7.46 | 39.44 | +0.13% | 0.45x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 12 | ENSO/USD | 0.3228 | 34.90 | +0.62% | 1.32x | MODERATE 62/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10274 | 96.03 | +0.55% | 5.12x | 13680 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | GEN/USD | 0.03282 | 85.25 | +1.92% | 2.29x | 10247 | STRONG 83/100 | VERY_HIGH 77/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.73303 | 78.86 | +0.16% | 1.08x | 41979 | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |
| 4 | ONDO/USD ⭐ | 0.15173 | 71.44 | +0.23% | 1.21x | 25232 | STRONG 76/100 | HIGH 68/100 | Watch |
| 5 | PEARL/USD ⭐ | 1.4518 | 66.62 | +0.88% | 5.76x | 6810 | STRONG 98/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, ONDO/USD, PEARL/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
