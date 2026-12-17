# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T22:22:33.102373+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50170603483
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 608fe531c91e784456b2e8077f3cdc7e2cf3c899 (atomic ledger/results publication)
**Ledger generation:** 4530 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 163.1864 | 111.871 | 97.387 | +7.92% | -0.10% | 3.15x | 5.2 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1471.18 | 111.298 | 99.456 | +8.27% | -0.60% | 2.48x | 1.1 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ADA/USD | 0.129317 | 102.412 | 96.943 | +7.36% | -0.05% | 1.57x | 6.1 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XLM/USD | 0.121 | 98.170 | 97.932 | +6.68% | -0.12% | 1.08x | 4.1 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XMR/USD | 368.19 | 98.026 | 98.775 | +7.16% | +0.60% | 0.62x | 2.5 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 57.17 | 96.561 | 93.165 | +5.58% | -0.62% | 1.65x | 1.7 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5825 | 94.098 | 86.336 | +9.14% | +0.14% | 1.71x | 1.7 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LINK/USD | 7.6 | 93.208 | 96.757 | +9.26% | -0.05% | 0.67x | 6.5 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03555 | 92.844 | 92.298 | +9.35% | +0.53% | 0.79x | 5.6 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5718 | 91.828 | 99.125 | +8.52% | +0.00% | 0.27x | 1.7 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.77204 | 90.963 | 91.453 | +5.36% | -0.10% | 1.00x | 2.2 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.10388 | 89.685 | 93.259 | +7.53% | +0.27% | 0.51x | 13.5 | 2026-12-17T22:22:24.722070+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.456 | 1471.18 | -0.60% | 2.48x |
| 2 | SUI/USD | 99.125 | 0.5718 | +0.00% | 0.27x |
| 3 | XMR/USD | 98.775 | 368.19 | +0.60% | 0.62x |
| 4 | XLM/USD | 97.932 | 0.121 | -0.12% | 1.08x |
| 5 | TAO/USD | 97.387 | 163.1864 | -0.10% | 3.15x |
| 6 | ADA/USD | 96.943 | 0.129317 | -0.05% | 1.57x |
| 7 | LINK/USD | 96.757 | 7.6 | -0.05% | 0.67x |
| 8 | ALGO/USD | 93.259 | 0.10388 | +0.27% | 0.51x |
| 9 | SOL/USD | 93.165 | 57.17 | -0.62% | 1.65x |
| 10 | NIGHT/USD | 92.298 | 0.03555 | +0.53% | 0.79x |
| 11 | XRP/USD | 91.453 | 0.77204 | -0.10% | 1.00x |
| 12 | DOT/USD | 86.336 | 0.5825 | +0.14% | 1.71x |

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

- Persisted scans: 4530; predictions: 44232; observations: 2737969.
- Matured sampled outcomes across 1/6/24/48h: 131490; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 986 (sampled only; not a success-rate estimate).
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

**Writer:** 50170603483 · **Generation:** 4530 · **Legacy run:** 50170603483
**Main quote time:** 2026-12-17T22:22:33.102373+00:00 · **Legacy report time:** 2026-12-17T22:23:04.764362+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 163.1864 | 111.87 | -0.10% | 3.15x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1471.18 | 111.30 | -0.60% | 2.48x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | ADA/USD | 0.129317 | 102.41 | -0.05% | 1.57x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | XLM/USD | 0.121 | 98.17 | -0.12% | 1.08x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 5 | XMR/USD | 368.19 | 98.03 | +0.60% | 0.62x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 57.17 | 96.56 | -0.62% | 1.65x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | DOT/USD ⭐ | 0.5825 | 94.10 | +0.14% | 1.71x | STRONG 92/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 7.6 | 93.21 | -0.05% | 0.67x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 9 | NIGHT/USD | 0.03555 | 92.84 | +0.53% | 0.79x | STRONG 76/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD | 0.5718 | 91.83 | +0.00% | 0.27x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.77204 | 90.96 | -0.10% | 1.00x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 12 | ALGO/USD | 0.10388 | 89.68 | +0.27% | 0.51x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.582 | 92.12 | +0.14% | 1.71x | 12758 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
