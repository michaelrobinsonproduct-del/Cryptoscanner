# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T05:35:21.839861+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48721056368
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6b8d0ff85dc3a02406ae8ab223b282ff0ebda5ba (atomic ledger/results publication)
**Ledger generation:** 3763 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10074 | 83.994 | 83.813 | +4.33% | +0.99% | 0.52x | 3.0 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5734 | 67.642 | 53.078 | +0.56% | -0.09% | 3.87x | 1.7 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04316 | 62.902 | 51.080 | +2.42% | +1.05% | 1.66x | 16.2 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04148 | 62.490 | 51.832 | +0.61% | -0.48% | 2.31x | 2.4 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XLM/USD | 0.12133 | 61.489 | 72.743 | +3.44% | -0.79% | 0.27x | 6.4 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | SAPIEN/USD | 0.03503 | 61.023 | 64.501 | +6.47% | +0.55% | 0.38x | 22.8 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | LTC/USD | 36.67 | 59.389 | 63.341 | +1.78% | +0.47% | 0.37x | 8.2 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | CAP/USD | 0.103194 | 55.289 | 56.414 | +2.88% | +0.70% | 0.54x | 5.7 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | RIVER/USD | 0.6718 | 53.949 | 49.874 | +4.01% | +0.40% | 1.21x | 17.8 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 10 | FET/USD | 0.0879 | 50.078 | 47.978 | +1.85% | +0.23% | 1.10x | 11.4 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XMR/USD | 347.43 | 45.098 | 49.634 | +1.15% | +0.17% | 0.46x | 19.9 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.76622 | 41.845 | 42.312 | +1.15% | -0.13% | 1.02x | 20.0 | 2026-12-11T05:35:15.591094+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 83.813 | 0.10074 | +0.99% | 0.52x |
| 2 | XLM/USD | 72.743 | 0.12133 | -0.79% | 0.27x |
| 3 | SAPIEN/USD | 64.501 | 0.03503 | +0.55% | 0.38x |
| 4 | LTC/USD | 63.341 | 36.67 | +0.47% | 0.37x |
| 5 | CAP/USD | 56.414 | 0.103194 | +0.70% | 0.54x |
| 6 | SUI/USD | 53.078 | 0.5734 | -0.09% | 3.87x |
| 7 | NIGHT/USD | 51.832 | 0.04148 | -0.48% | 2.31x |
| 8 | STRK/USD | 51.080 | 0.04316 | +1.05% | 1.66x |
| 9 | RIVER/USD | 49.874 | 0.6718 | +0.40% | 1.21x |
| 10 | XMR/USD | 49.634 | 347.43 | +0.17% | 0.46x |
| 11 | FET/USD | 47.978 | 0.0879 | +0.23% | 1.10x |
| 12 | DGAI/USD | 42.312 | 0.76622 | -0.13% | 1.02x |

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

- Persisted scans: 3763; predictions: 35410; observations: 2278085.
- Matured sampled outcomes across 1/6/24/48h: 100733; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 687 (sampled only; not a success-rate estimate).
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

**Writer:** 48721056368 · **Generation:** 3763 · **Legacy run:** 48721056368
**Main quote time:** 2026-12-11T05:35:21.839861+00:00 · **Legacy report time:** 2026-12-11T05:36:12.058851+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10074 | 83.99 | +0.99% | 0.52x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 2 | SUI/USD | 0.5734 | 67.64 | -0.09% | 3.87x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | STRK/USD ⭐ | 0.04316 | 62.90 | +1.05% | 1.66x | STRONG 81/100 | HIGH 61/100 | Consider small entry |
| 4 | NIGHT/USD | 0.04148 | 62.49 | -0.48% | 2.31x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | XLM/USD | 0.12133 | 61.49 | -0.79% | 0.27x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | SAPIEN/USD | 0.03503 | 61.02 | +0.55% | 0.38x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 7 | LTC/USD | 36.67 | 59.39 | +0.47% | 0.37x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | CAP/USD | 0.103194 | 55.29 | +0.70% | 0.54x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | RIVER/USD ⭐ | 0.6718 | 53.95 | +0.40% | 1.21x | MODERATE 67/100 | VERY_HIGH 80/100 | Watch |
| 10 | FET/USD ⭐ | 0.0879 | 50.08 | +0.23% | 1.10x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 11 | XMR/USD | 347.43 | 45.10 | +0.17% | 0.46x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | DGAI/USD | 0.76622 | 41.84 | -0.13% | 1.02x | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04316 | 64.17 | +1.05% | 1.66x | 7752 | STRONG 77/100 | HIGH 67/100 | Consider small entry |
| 2 | RIVER/USD ⭐ | 0.6748 | 63.33 | +0.40% | 1.21x | 1543 | STRONG 72/100 | VERY_HIGH 80/100 | Watch |
| 3 | FET/USD ⭐ | 0.0879 | 51.73 | +0.23% | 1.10x | 5680 | MODERATE 66/100 | HIGH 68/100 | Watch |

**Same-run overlap:** STRK/USD, RIVER/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
