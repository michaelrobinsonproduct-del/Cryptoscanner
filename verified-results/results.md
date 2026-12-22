# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T14:33:35.390652+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51082657861
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5cd596f1f29addefe57d2c3c03d0a724d7b6833e (atomic ledger/results publication)
**Ledger generation:** 5029 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10208 | 82.141 | 93.382 | +5.90% | -0.63% | 0.19x | 5.9 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15287 | 70.375 | 74.689 | +3.51% | -0.72% | 0.93x | 9.8 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 45333 | 67.374 | 60.203 | +0.74% | -0.23% | 1.83x | 0.0 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 42.19 | 66.294 | 55.453 | +1.27% | -0.33% | 2.25x | 4.7 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRX/USD | 0.278784 | 65.522 | 49.879 | +0.48% | +0.13% | 6.09x | 0.7 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 65.69 | 59.498 | 59.824 | +0.80% | -0.14% | 1.04x | 1.5 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DCR/USD | 7.454 | 58.614 | 43.008 | +2.11% | +0.12% | 5.87x | 5.4 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 8 | BLESS/USD | 0.009419 | 56.453 | 54.356 | +4.41% | +0.99% | 0.72x | 14.9 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | GEN/USD | 0.0318 | 54.862 | 53.688 | +3.99% | +0.06% | 1.09x | 22.1 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | CC/USD | 0.08151 | 54.050 | 47.618 | +1.56% | +0.00% | 1.64x | 3.7 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 11 | BCH/USD | 177.55 | 51.372 | 36.907 | +0.62% | -0.11% | 3.18x | 7.3 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 12 | WLD/USD | 0.244 | 51.232 | 49.719 | +2.05% | +0.16% | 1.07x | 8.2 | 2026-12-22T14:33:29.085184+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.382 | 0.10208 | -0.63% | 0.19x |
| 2 | ONDO/USD | 74.689 | 0.15287 | -0.72% | 0.93x |
| 3 | XBT/USD | 60.203 | 45333 | -0.23% | 1.83x |
| 4 | HYPE/USD | 59.824 | 65.69 | -0.14% | 1.04x |
| 5 | LTC/USD | 55.453 | 42.19 | -0.33% | 2.25x |
| 6 | BLESS/USD | 54.356 | 0.009419 | +0.99% | 0.72x |
| 7 | GEN/USD | 53.688 | 0.0318 | +0.06% | 1.09x |
| 8 | TRX/USD | 49.879 | 0.278784 | +0.13% | 6.09x |
| 9 | WLD/USD | 49.719 | 0.244 | +0.16% | 1.07x |
| 10 | CC/USD | 47.618 | 0.08151 | +0.00% | 1.64x |
| 11 | DCR/USD | 43.008 | 7.454 | +0.12% | 5.87x |
| 12 | BCH/USD | 36.907 | 177.55 | -0.11% | 3.18x |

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

- Persisted scans: 5029; predictions: 48993; observations: 3038083.
- Matured sampled outcomes across 1/6/24/48h: 143351; gap abstentions: 48974. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1001 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51082657861 · **Generation:** 5029 · **Legacy run:** 51082657861
**Main quote time:** 2026-12-22T14:33:35.390652+00:00 · **Legacy report time:** 2026-12-22T14:34:27.222156+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10208 | 82.14 | -0.63% | 0.19x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 2 | ONDO/USD | 0.15287 | 70.38 | -0.72% | 0.93x | WEAK 40/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD | 45333 | 67.37 | -0.23% | 1.83x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD | 42.19 | 66.29 | -0.33% | 2.25x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | TRX/USD | 0.278784 | 65.52 | +0.13% | 6.09x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 65.69 | 59.50 | -0.14% | 1.04x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | DCR/USD ⭐ | 7.454 | 58.61 | +0.12% | 5.87x | STRONG 84/100 | HIGH 67/100 | Watch |
| 8 | BLESS/USD | 0.009419 | 56.45 | +0.99% | 0.72x | MODERATE 53/100 | EXTREME 88/100 | Do nothing |
| 9 | GEN/USD ⭐ | 0.0318 | 54.86 | +0.06% | 1.09x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 10 | CC/USD | 0.08151 | 54.05 | +0.00% | 1.64x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 11 | BCH/USD | 177.55 | 51.37 | -0.11% | 3.18x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 12 | WLD/USD | 0.244 | 51.23 | +0.16% | 1.07x | MODERATE 51/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD ⭐ | 0.03166 | 68.98 | +0.06% | 1.09x | 9924 | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |
| 2 | DCR/USD ⭐ | 7.464 | 62.16 | +0.12% | 5.87x | 2982 | STRONG 86/100 | HIGH 67/100 | Watch |

**Same-run overlap:** DCR/USD, GEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
