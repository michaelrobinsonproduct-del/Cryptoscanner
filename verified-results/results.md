# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T14:32:37.086947+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52315547625
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eed48e7015ff70d3d34d8a2b89e70f2b5288de9f (atomic ledger/results publication)
**Ledger generation:** 5678 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.417 | 63.417 | 68.501 | +6.46% | -0.56% | 0.77x | 18.4 | 2026-12-28T14:32:32.908220+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 2 | VVV/USD | 33.169 | 55.043 | 68.182 | +3.05% | -1.63% | 0.50x | 7.5 | 2026-12-28T14:32:32.908220+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | AKE/USD | 0.00038005 | 54.764 | 61.718 | +7.48% | -0.42% | 0.51x | 29.3 | 2026-12-28T14:32:32.908220+00:00 | Not calibrated | WEAK 22/100 | EXTREME 100/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.103943 | 49.758 | 35.038 | +2.66% | +0.64% | 2.15x | 44.5 | 2026-12-28T14:32:32.908220+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.71753 | 48.159 | 45.456 | +0.65% | +0.39% | 1.08x | 4.6 | 2026-12-28T14:32:32.908220+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10432 | 41.548 | 52.190 | +2.06% | -1.20% | 0.54x | 8.6 | 2026-12-28T14:32:32.908220+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | USELESS/USD | 0.1149 | 37.803 | 42.217 | +1.41% | -0.79% | 0.95x | 16.6 | 2026-12-28T14:32:32.908220+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | MON/USD | 0.00895 | 35.282 | 37.490 | +1.94% | -0.89% | 1.22x | 22.4 | 2026-12-28T14:32:32.908220+00:00 | Not calibrated | WEAK 18/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RIVER/USD | 68.501 | 1.417 | -0.56% | 0.77x |
| 2 | VVV/USD | 68.182 | 33.169 | -1.63% | 0.50x |
| 3 | AKE/USD | 61.718 | 0.00038005 | -0.42% | 0.51x |
| 4 | ALGO/USD | 52.190 | 0.10432 | -1.20% | 0.54x |
| 5 | DGAI/USD | 45.456 | 0.71753 | +0.39% | 1.08x |
| 6 | USELESS/USD | 42.217 | 0.1149 | -0.79% | 0.95x |
| 7 | MON/USD | 37.490 | 0.00895 | -0.89% | 1.22x |
| 8 | CAP/USD | 35.038 | 0.103943 | +0.64% | 2.15x |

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

- Persisted scans: 5678; predictions: 54490; observations: 3428825.
- Matured sampled outcomes across 1/6/24/48h: 166283; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52315547625 · **Generation:** 5678 · **Legacy run:** 52315547625
**Main quote time:** 2026-12-28T14:32:37.086947+00:00 · **Legacy report time:** 2026-12-28T14:33:12.481806+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.417 | 63.42 | -0.56% | 0.77x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |
| 2 | VVV/USD | 33.169 | 55.04 | -1.63% | 0.50x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | AKE/USD | 0.00038005 | 54.76 | -0.42% | 0.51x | WEAK 22/100 | EXTREME 100/100 | Do nothing |
| 4 | CAP/USD ⭐ | 0.103943 | 49.76 | +0.64% | 2.15x | STRONG 75/100 | VERY_HIGH 77/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.71753 | 48.16 | +0.39% | 1.08x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | ALGO/USD | 0.10432 | 41.55 | -1.20% | 0.54x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | USELESS/USD | 0.1149 | 37.80 | -0.79% | 0.95x | WEAK 19/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | MON/USD | 0.00895 | 35.28 | -0.89% | 1.22x | WEAK 18/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.10392 | 73.42 | +0.64% | 2.15x | 6615 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.71762 | 41.50 | +0.39% | 1.08x | 42149 | MODERATE 66/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CAP/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
