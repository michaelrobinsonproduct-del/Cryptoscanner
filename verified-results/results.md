# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T06:49:47.347922+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47283688810
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2e1c4da8ca0467c381ac6756047957b285661c97 (atomic ledger/results publication)
**Ledger generation:** 2964 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09943 | 108.859 | 86.610 | +5.81% | +3.51% | 1.47x | 18.1 | 2026-12-04T06:49:41.623740+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8253 | 75.218 | 42.105 | +0.83% | +3.62% | 3.08x | 12.1 | 2026-12-04T06:49:41.623740+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 3 | CT/USD | 0.1484 | 73.575 | 57.707 | +4.65% | +1.57% | 1.80x | 13.6 | 2026-12-04T06:49:41.623740+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | WIF/USD | 0.1391 | 72.037 | 42.730 | +3.04% | +2.86% | 3.22x | 21.6 | 2026-12-04T06:49:41.623740+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | SPX/USD | 0.268 | 55.964 | 36.384 | +0.75% | +1.81% | 2.05x | 7.5 | 2026-12-04T06:49:41.623740+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.5824 | 52.666 | 49.544 | +1.69% | +0.52% | 1.05x | 15.8 | 2026-12-04T06:49:41.623740+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 7 | TRIA/USD | 0.00259 | 49.831 | 43.615 | +3.23% | +2.57% | 0.34x | 19.4 | 2026-12-04T06:49:41.623740+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | KNTQ/USD | 0.21046 | 41.631 | 38.780 | +0.69% | +1.44% | 0.57x | 0.5 | 2026-12-04T06:49:41.623740+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | DCR/USD | 9.833 | 33.964 | 32.894 | +0.32% | +0.38% | 0.92x | 1.0 | 2026-12-04T06:49:41.623740+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | SPACE/USD | 0.006136 | 30.154 | 29.122 | +0.34% | +1.37% | 0.42x | 9.8 | 2026-12-04T06:49:41.623740+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | CAP/USD | 0.09029 | 23.797 | 32.230 | +0.27% | +0.22% | 0.05x | 5.2 | 2026-12-04T06:49:41.623740+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 86.610 | 0.09943 | +3.51% | 1.47x |
| 2 | CT/USD | 57.707 | 0.1484 | +1.57% | 1.80x |
| 3 | PEARL/USD | 49.544 | 1.5824 | +0.52% | 1.05x |
| 4 | TRIA/USD | 43.615 | 0.00259 | +2.57% | 0.34x |
| 5 | WIF/USD | 42.730 | 0.1391 | +2.86% | 3.22x |
| 6 | TRUMP/USD | 42.105 | 0.8253 | +3.62% | 3.08x |
| 7 | KNTQ/USD | 38.780 | 0.21046 | +1.44% | 0.57x |
| 8 | SPX/USD | 36.384 | 0.268 | +1.81% | 2.05x |
| 9 | DCR/USD | 32.894 | 9.833 | +0.38% | 0.92x |
| 10 | CAP/USD | 32.230 | 0.09029 | +0.22% | 0.05x |
| 11 | SPACE/USD | 29.122 | 0.006136 | +1.37% | 0.42x |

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

- Persisted scans: 2964; predictions: 27091; observations: 1798037.
- Matured sampled outcomes across 1/6/24/48h: 74590; gap abstentions: 29538. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47283688810 · **Generation:** 2964 · **Legacy run:** 47283688810
**Main quote time:** 2026-12-04T06:49:47.347922+00:00 · **Legacy report time:** 2026-12-04T06:50:50.391465+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09943 | 108.86 | +3.51% | 1.47x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.8253 | 75.22 | +3.62% | 3.08x | STRONG 98/100 | VERY_HIGH 71/100 | Watch |
| 3 | CT/USD ⭐ | 0.1484 | 73.58 | +1.57% | 1.80x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 4 | WIF/USD ⭐ | 0.1391 | 72.04 | +2.86% | 3.22x | STRONG 91/100 | VERY_HIGH 72/100 | Watch |
| 5 | SPX/USD ⭐ | 0.268 | 55.96 | +1.81% | 2.05x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 6 | PEARL/USD | 1.5824 | 52.67 | +0.52% | 1.05x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 7 | TRIA/USD | 0.00259 | 49.83 | +2.57% | 0.34x | MODERATE 50/100 | EXTREME 88/100 | Do nothing |
| 8 | KNTQ/USD | 0.21046 | 41.63 | +1.44% | 0.57x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |
| 9 | DCR/USD ⭐ | 9.833 | 33.96 | +0.38% | 0.92x | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |
| 10 | SPACE/USD | 0.006136 | 30.15 | +1.37% | 0.42x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 11 | CAP/USD | 0.09029 | 23.80 | +0.22% | 0.05x | WEAK 42/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09937 | 92.08 | +1.75% | 1.46x | 55211 | STRONG 96/100 | HIGH 61/100 | Watch |
| 2 | CT/USD ⭐ | 0.1474 | 74.37 | +0.61% | 1.50x | 3282 | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 3 | WIF/USD ⭐ | 0.1388 | 65.08 | +1.31% | 4.16x | 2161 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.8262 | 52.95 | +1.41% | 3.03x | 7993 | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 5 | SPX/USD ⭐ | 0.2676 | 41.26 | +0.37% | 3.18x | 3306 | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 6 | DCR/USD ⭐ | 9.819 | 39.82 | +0.31% | 1.28x | 3261 | MODERATE 65/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ALGO/USD, TRUMP/USD, CT/USD, WIF/USD, SPX/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
