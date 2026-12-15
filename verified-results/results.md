# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T16:08:07.054801+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49584347630
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 869c85648847e85a93a2370116c694be98b3ca49 (atomic ledger/results publication)
**Ledger generation:** 4265 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09932 | 94.075 | 95.464 | +9.14% | -0.48% | 1.10x | 9.1 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.5452 | 84.228 | 73.969 | +6.25% | -0.53% | 2.29x | 12.3 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | MON/USD | 0.00772 | 67.031 | 70.690 | +6.19% | +0.13% | 0.57x | 26.0 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | QNT/USD | 114.54 | 62.710 | 65.663 | +3.01% | -0.57% | 0.99x | 6.1 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 5 | VELO/USD | 0.001999 | 61.999 | 66.440 | +10.75% | +0.25% | 0.43x | 20.0 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 61.34 | 61.874 | 57.379 | +0.69% | -0.62% | 1.76x | 4.9 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | CC/USD | 0.07277 | 61.858 | 66.523 | +4.03% | -0.33% | 0.70x | 1.4 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | TRX/USD | 0.278948 | 57.989 | 41.792 | +0.25% | +0.24% | 4.20x | 0.8 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 9 | VVV/USD | 22.082 | 56.205 | 60.496 | +2.61% | +0.42% | 0.36x | 9.5 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.120371 | 55.494 | 60.005 | +2.27% | -0.25% | 0.68x | 6.4 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SAPIEN/USD | 0.04042 | 54.870 | 61.787 | +5.21% | -2.10% | 1.36x | 12.4 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 12 | LINK/USD | 6.96995 | 52.383 | 60.054 | +1.16% | -0.27% | 0.37x | 6.2 | 2026-12-15T16:07:58.924028+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.464 | 0.09932 | -0.48% | 1.10x |
| 2 | PEARL/USD | 73.969 | 1.5452 | -0.53% | 2.29x |
| 3 | MON/USD | 70.690 | 0.00772 | +0.13% | 0.57x |
| 4 | CC/USD | 66.523 | 0.07277 | -0.33% | 0.70x |
| 5 | VELO/USD | 66.440 | 0.001999 | +0.25% | 0.43x |
| 6 | QNT/USD | 65.663 | 114.54 | -0.57% | 0.99x |
| 7 | SAPIEN/USD | 61.787 | 0.04042 | -2.10% | 1.36x |
| 8 | VVV/USD | 60.496 | 22.082 | +0.42% | 0.36x |
| 9 | LINK/USD | 60.054 | 6.96995 | -0.27% | 0.37x |
| 10 | ADA/USD | 60.005 | 0.120371 | -0.25% | 0.68x |
| 11 | HYPE/USD | 57.379 | 61.34 | -0.62% | 1.76x |
| 12 | TRX/USD | 41.792 | 0.278948 | +0.24% | 4.20x |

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

- Persisted scans: 4265; predictions: 41092; observations: 2579431.
- Matured sampled outcomes across 1/6/24/48h: 121865; gap abstentions: 37811. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49584347630 · **Generation:** 4265 · **Legacy run:** 49584347630
**Main quote time:** 2026-12-15T16:08:07.054801+00:00 · **Legacy report time:** 2026-12-15T16:08:30.277147+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09932 | 94.07 | -0.48% | 1.10x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 2 | PEARL/USD | 1.5452 | 84.23 | -0.53% | 2.29x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 3 | MON/USD | 0.00772 | 67.03 | +0.13% | 0.57x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |
| 4 | QNT/USD | 114.54 | 62.71 | -0.57% | 0.99x | WEAK 36/100 | HIGH 68/100 | Watch |
| 5 | VELO/USD | 0.001999 | 62.00 | +0.25% | 0.43x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 6 | HYPE/USD | 61.34 | 61.87 | -0.62% | 1.76x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | CC/USD | 0.07277 | 61.86 | -0.33% | 0.70x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | TRX/USD | 0.278948 | 57.99 | +0.24% | 4.20x | STRONG 84/100 | HIGH 55/100 | Watch |
| 9 | VVV/USD | 22.082 | 56.20 | +0.42% | 0.36x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.120371 | 55.49 | -0.25% | 0.68x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SAPIEN/USD | 0.04042 | 54.87 | -2.10% | 1.36x | WEAK 42/100 | VERY_HIGH 83/100 | Do nothing |
| 12 | LINK/USD | 6.96995 | 52.38 | -0.27% | 0.37x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CRV/USD | 0.12004 | 66.20 | +0.06% | 2.40x | 4688 | STRONG 73/100 | HIGH 66/100 | Watch |
| 2 | ICNT/USD | 0.4496 | 63.63 | +0.31% | 1.18x | 5016 | MODERATE 52/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
