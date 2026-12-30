# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T13:20:45.595505+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52757541483
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 96676dd2dc8b81d8944e98f47c8fe00be9086d5f (atomic ledger/results publication)
**Ledger generation:** 5944 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04302 | 108.729 | 91.745 | +5.42% | +0.40% | 3.15x | 2.3 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PENGU/USD | 0.003543 | 98.616 | 92.486 | +8.12% | +0.54% | 1.34x | 5.6 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 952.89 | 97.094 | 97.795 | +10.18% | -0.20% | 1.03x | 4.4 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 4 | CC/USD | 0.09995 | 95.902 | 95.878 | +11.58% | +0.37% | 0.82x | 6.0 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.4582 | 93.498 | 97.556 | +7.84% | -0.54% | 0.86x | 4.9 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 6 | UNI/USD | 4.6712 | 87.588 | 72.395 | +3.50% | +0.04% | 3.17x | 6.2 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 48566.1 | 77.634 | 62.906 | +1.13% | -0.05% | 4.82x | 0.0 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1252 | 76.311 | 75.488 | +7.19% | +0.08% | 1.04x | 16.0 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XPL/USD | 0.02538 | 72.900 | 72.127 | +7.27% | +0.51% | 0.82x | 7.9 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | SOL/USD | 60.25 | 67.754 | 65.384 | +1.60% | -0.03% | 1.25x | 1.7 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.11752 | 67.356 | 76.349 | +3.41% | -0.32% | 0.26x | 5.1 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1574.35 | 65.888 | 71.690 | +2.48% | -0.09% | 0.46x | 1.4 | 2026-12-30T13:20:36.707293+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.795 | 952.89 | -0.20% | 1.03x |
| 2 | NEAR/USD | 97.556 | 2.4582 | -0.54% | 0.86x |
| 3 | CC/USD | 95.878 | 0.09995 | +0.37% | 0.82x |
| 4 | PENGU/USD | 92.486 | 0.003543 | +0.54% | 1.34x |
| 5 | NIGHT/USD | 91.745 | 0.04302 | +0.40% | 3.15x |
| 6 | ALGO/USD | 76.349 | 0.11752 | -0.32% | 0.26x |
| 7 | ENA/USD | 75.488 | 0.1252 | +0.08% | 1.04x |
| 8 | UNI/USD | 72.395 | 4.6712 | +0.04% | 3.17x |
| 9 | XPL/USD | 72.127 | 0.02538 | +0.51% | 0.82x |
| 10 | ETH/USD | 71.690 | 1574.35 | -0.09% | 0.46x |
| 11 | SOL/USD | 65.384 | 60.25 | -0.03% | 1.25x |
| 12 | XBT/USD | 62.906 | 48566.1 | -0.05% | 4.82x |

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

- Persisted scans: 5944; predictions: 57358; observations: 3589657.
- Matured sampled outcomes across 1/6/24/48h: 174913; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52757541483 · **Generation:** 5944 · **Legacy run:** 52757541483
**Main quote time:** 2026-12-30T13:20:45.595505+00:00 · **Legacy report time:** 2026-12-30T13:21:35.973623+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04302 | 108.73 | +0.40% | 3.15x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.003543 | 98.62 | +0.54% | 1.34x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 952.89 | 97.09 | -0.20% | 1.03x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 4 | CC/USD | 0.09995 | 95.90 | +0.37% | 0.82x | STRONG 78/100 | HIGH 62/100 | Watch |
| 5 | NEAR/USD | 2.4582 | 93.50 | -0.54% | 0.86x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 6 | UNI/USD | 4.6712 | 87.59 | +0.04% | 3.17x | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD | 48566.1 | 77.63 | -0.05% | 4.82x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 8 | ENA/USD ⭐ | 0.1252 | 76.31 | +0.08% | 1.04x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 9 | XPL/USD | 0.02538 | 72.90 | +0.51% | 0.82x | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 10 | SOL/USD | 60.25 | 67.75 | -0.03% | 1.25x | WEAK 44/100 | HIGH 61/100 | Watch |
| 11 | ALGO/USD | 0.11752 | 67.36 | -0.32% | 0.26x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1574.35 | 65.89 | -0.09% | 0.46x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04302 | 94.19 | +0.40% | 3.15x | 33717 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.003543 | 88.85 | +0.54% | 1.34x | 11581 | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | DASH/USD | 33.502 | 87.95 | +0.62% | 2.26x | 5103 | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 4 | ENA/USD ⭐ | 0.1252 | 75.50 | +0.08% | 1.04x | 3923 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, PENGU/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
