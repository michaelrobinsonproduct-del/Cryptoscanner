# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T14:09:54.418787+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47350100716
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9bc0c91f13396d76430f67424da25b676b5235db (atomic ledger/results publication)
**Ledger generation:** 3007 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 595; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10074 | 90.075 | 93.042 | +7.20% | -0.94% | 1.17x | 13.9 | 2026-12-04T14:09:46.609291+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | STRK/USD | 0.03593 | 81.102 | 74.122 | +5.12% | +2.66% | 0.37x | 33.4 | 2026-12-04T14:09:46.609291+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | TRX/USD | 0.284633 | 59.709 | 50.935 | +0.81% | -0.01% | 1.88x | 2.6 | 2026-12-04T14:09:46.609291+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 2.6561 | 54.076 | 42.730 | +3.59% | -0.73% | 22.13x | 31.4 | 2026-12-04T14:09:46.609291+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | INJ/USD | 6.316 | 54.036 | 53.139 | +0.41% | +0.25% | 0.96x | 9.5 | 2026-12-04T14:09:46.609291+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | DCR/USD | 9.852 | 48.002 | 34.369 | +0.51% | -0.27% | 4.36x | 1.0 | 2026-12-04T14:09:46.609291+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | VVV/USD | 22.759 | 33.821 | 38.855 | +0.40% | -0.48% | 0.74x | 37.9 | 2026-12-04T14:09:46.609291+00:00 | Not calibrated | WEAK 7/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | PUMP/USD | 0.002612 | 27.202 | 35.314 | +0.62% | -0.76% | 0.57x | 26.9 | 2026-12-04T14:09:46.609291+00:00 | Not calibrated | WEAK 9/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.042 | 0.10074 | -0.94% | 1.17x |
| 2 | STRK/USD | 74.122 | 0.03593 | +2.66% | 0.37x |
| 3 | INJ/USD | 53.139 | 6.316 | +0.25% | 0.96x |
| 4 | TRX/USD | 50.935 | 0.284633 | -0.01% | 1.88x |
| 5 | PIEVERSE/USD | 42.730 | 2.6561 | -0.73% | 22.13x |
| 6 | VVV/USD | 38.855 | 22.759 | -0.48% | 0.74x |
| 7 | PUMP/USD | 35.314 | 0.002612 | -0.76% | 0.57x |
| 8 | DCR/USD | 34.369 | 9.852 | -0.27% | 4.36x |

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

- Persisted scans: 3007; predictions: 27410; observations: 1823997.
- Matured sampled outcomes across 1/6/24/48h: 75360; gap abstentions: 30006. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47350100716 · **Generation:** 3007 · **Legacy run:** 47350100716
**Main quote time:** 2026-12-04T14:09:54.418787+00:00 · **Legacy report time:** 2026-12-04T14:10:27.921763+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10074 | 90.07 | -0.94% | 1.17x | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |
| 2 | STRK/USD ⭐ | 0.03593 | 81.10 | +2.66% | 0.37x | STRONG 71/100 | VERY_HIGH 82/100 | Watch |
| 3 | TRX/USD | 0.284633 | 59.71 | -0.01% | 1.88x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 4 | PIEVERSE/USD | 2.6561 | 54.08 | -0.73% | 22.13x | MODERATE 47/100 | VERY_HIGH 78/100 | Watch |
| 5 | INJ/USD | 6.316 | 54.04 | +0.25% | 0.96x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 6 | DCR/USD | 9.852 | 48.00 | -0.27% | 4.36x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 7 | VVV/USD | 22.759 | 33.82 | -0.48% | 0.74x | WEAK 7/100 | EXTREME 88/100 | Do nothing |
| 8 | PUMP/USD | 0.002612 | 27.20 | -0.76% | 0.57x | WEAK 9/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03581 | 92.24 | +1.21% | 1.90x | 24669 | STRONG 86/100 | VERY_HIGH 77/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10101 | 87.02 | +0.11% | 1.42x | 38836 | STRONG 84/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ALGO/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
