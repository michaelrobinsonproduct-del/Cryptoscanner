# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T17:19:20.763810+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47160105955
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5c2bef1496fa11dbbb993a72d5bf19eae98df735 (atomic ledger/results publication)
**Ledger generation:** 2888 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3997 | 98.856 | 95.575 | +8.22% | +0.21% | 1.22x | 8.8 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05098 | 93.432 | 97.615 | +6.92% | -0.94% | 1.05x | 2.0 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 3 | SHX/USD | 0.003404 | 81.210 | 69.204 | +6.38% | +0.18% | 2.11x | 14.7 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Watch | WATCH |
| 4 | TRIA/USD | 0.002554 | 80.948 | 61.972 | +6.15% | +0.80% | 3.61x | 23.5 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.838 | 77.336 | 81.651 | +8.05% | -0.33% | 0.74x | 8.3 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PAXG/USD | 3725.37 | 68.300 | 72.847 | +2.65% | +0.12% | 0.49x | 1.3 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | MORPHO/USD | 1.60602 | 62.991 | 57.600 | +4.02% | -0.59% | 1.83x | 11.8 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | HYPE/USD | 65.6 | 62.660 | 68.852 | +2.20% | -0.26% | 0.51x | 3.0 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | INJ/USD | 6.188 | 60.315 | 69.902 | +2.72% | -0.21% | 0.15x | 4.8 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | BAT/USD | 0.07299 | 59.782 | 46.758 | +3.05% | -0.40% | 5.95x | 13.7 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | XAUT/USD | 3723.7 | 54.863 | 58.858 | +2.52% | +0.11% | 0.54x | 0.3 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.5088 | 54.512 | 60.572 | +3.10% | -0.54% | 0.66x | 15.3 | 2026-12-03T17:19:11.603524+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 97.615 | 0.05098 | -0.94% | 1.05x |
| 2 | NEAR/USD | 95.575 | 3.3997 | +0.21% | 1.22x |
| 3 | TRUMP/USD | 81.651 | 0.838 | -0.33% | 0.74x |
| 4 | PAXG/USD | 72.847 | 3725.37 | +0.12% | 0.49x |
| 5 | INJ/USD | 69.902 | 6.188 | -0.21% | 0.15x |
| 6 | SHX/USD | 69.204 | 0.003404 | +0.18% | 2.11x |
| 7 | HYPE/USD | 68.852 | 65.6 | -0.26% | 0.51x |
| 8 | TRIA/USD | 61.972 | 0.002554 | +0.80% | 3.61x |
| 9 | PEARL/USD | 60.572 | 1.5088 | -0.54% | 0.66x |
| 10 | XAUT/USD | 58.858 | 3723.7 | +0.11% | 0.54x |
| 11 | MORPHO/USD | 57.600 | 1.60602 | -0.59% | 1.83x |
| 12 | BAT/USD | 46.758 | 0.07299 | -0.40% | 5.95x |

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

- Persisted scans: 2888; predictions: 26359; observations: 1751753.
- Matured sampled outcomes across 1/6/24/48h: 73016; gap abstentions: 27819. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47160105955 · **Generation:** 2888 · **Legacy run:** 47160105955
**Main quote time:** 2026-12-03T17:19:20.763810+00:00 · **Legacy report time:** 2026-12-03T17:20:23.126392+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.3997 | 98.86 | +0.21% | 1.22x | STRONG 84/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.05098 | 93.43 | -0.94% | 1.05x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 3 | SHX/USD | 0.003404 | 81.21 | +0.18% | 2.11x | STRONG 81/100 | HIGH 66/100 | Watch |
| 4 | TRIA/USD ⭐ | 0.002554 | 80.95 | +0.80% | 3.61x | STRONG 95/100 | VERY_HIGH 79/100 | Watch |
| 5 | TRUMP/USD | 0.838 | 77.34 | -0.33% | 0.74x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | PAXG/USD | 3725.37 | 68.30 | +0.12% | 0.49x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 7 | MORPHO/USD | 1.60602 | 62.99 | -0.59% | 1.83x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 8 | HYPE/USD | 65.6 | 62.66 | -0.26% | 0.51x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | INJ/USD | 6.188 | 60.31 | -0.21% | 0.15x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | BAT/USD | 0.07299 | 59.78 | -0.40% | 5.95x | MODERATE 55/100 | VERY_HIGH 72/100 | Watch |
| 11 | XAUT/USD | 3723.7 | 54.86 | +0.11% | 0.54x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | PEARL/USD | 1.5088 | 54.51 | -0.54% | 0.66x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRIA/USD ⭐ | 0.00255 | 80.61 | +1.19% | 2.97x | 2490 | STRONG 95/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** TRIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
