# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T15:31:58.784844+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50504600754
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ba6a58491543d9782fcbd10d0bb3a116a2166182 (atomic ledger/results publication)
**Ledger generation:** 4693 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 179.0538 | 89.891 | 97.711 | +9.03% | +0.04% | 0.20x | 4.6 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XBT/USD | 47337.8 | 88.298 | 80.075 | +3.58% | +0.18% | 1.73x | 0.0 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0501824 | 86.432 | 81.281 | +4.79% | +0.28% | 1.37x | 0.6 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XMR/USD | 374.64 | 84.907 | 85.460 | +4.66% | -0.11% | 1.00x | 4.3 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03829 | 84.447 | 90.329 | +6.72% | -0.16% | 0.49x | 5.2 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2575 | 84.254 | 80.098 | +9.76% | +0.08% | 1.38x | 11.7 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79872 | 83.511 | 80.749 | +3.72% | +0.00% | 1.27x | 0.6 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 60.49 | 81.432 | 88.148 | +4.85% | +0.00% | 0.33x | 1.7 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 4.141e-06 | 80.786 | 82.376 | +4.60% | -0.27% | 0.97x | 4.8 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1564.38 | 80.229 | 77.975 | +3.29% | +0.14% | 1.16x | 0.1 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 11 | LTC/USD | 43.11 | 71.619 | 74.964 | +3.18% | +0.35% | 0.49x | 4.6 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6031 | 70.494 | 68.157 | +2.12% | +0.15% | 1.16x | 3.3 | 2026-12-19T15:31:51.340943+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.711 | 179.0538 | +0.04% | 0.20x |
| 2 | NIGHT/USD | 90.329 | 0.03829 | -0.16% | 0.49x |
| 3 | SOL/USD | 88.148 | 60.49 | +0.00% | 0.33x |
| 4 | XMR/USD | 85.460 | 374.64 | -0.11% | 1.00x |
| 5 | PEPE/USD | 82.376 | 4.141e-06 | -0.27% | 0.97x |
| 6 | XDG/USD | 81.281 | 0.0501824 | +0.28% | 1.37x |
| 7 | XRP/USD | 80.749 | 0.79872 | +0.00% | 1.27x |
| 8 | WLD/USD | 80.098 | 0.2575 | +0.08% | 1.38x |
| 9 | XBT/USD | 80.075 | 47337.8 | +0.18% | 1.73x |
| 10 | ETH/USD | 77.975 | 1564.38 | +0.14% | 1.16x |
| 11 | LTC/USD | 74.964 | 43.11 | +0.35% | 0.49x |
| 12 | SUI/USD | 68.157 | 0.6031 | +0.15% | 1.16x |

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

- Persisted scans: 4693; predictions: 46180; observations: 2835906.
- Matured sampled outcomes across 1/6/24/48h: 136330; gap abstentions: 44462. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50504600754 · **Generation:** 4693 · **Legacy run:** 50504600754
**Main quote time:** 2026-12-19T15:31:58.784844+00:00 · **Legacy report time:** 2026-12-19T15:32:29.922953+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 179.0538 | 89.89 | +0.04% | 0.20x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 2 | XBT/USD ⭐ | 47337.8 | 88.30 | +0.18% | 1.73x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0501824 | 86.43 | +0.28% | 1.37x | STRONG 98/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD | 374.64 | 84.91 | -0.11% | 1.00x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | NIGHT/USD | 0.03829 | 84.45 | -0.16% | 0.49x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 6 | WLD/USD ⭐ | 0.2575 | 84.25 | +0.08% | 1.38x | STRONG 82/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.79872 | 83.51 | +0.00% | 1.27x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 60.49 | 81.43 | +0.00% | 0.33x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 4.141e-06 | 80.79 | -0.27% | 0.97x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD ⭐ | 1564.38 | 80.23 | +0.14% | 1.16x | STRONG 75/100 | HIGH 62/100 | Watch |
| 11 | LTC/USD | 43.11 | 71.62 | +0.35% | 0.49x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.6031 | 70.49 | +0.15% | 1.16x | MODERATE 60/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47338 | 98.43 | +0.18% | 1.73x | 154023 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0501776 | 94.06 | +0.28% | 1.37x | 8476 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1564.09 | 92.12 | +0.14% | 1.16x | 52234 | STRONG 81/100 | HIGH 62/100 | Watch |
| 4 | ENA/USD | 0.1262 | 79.98 | +0.32% | 1.10x | 5078 | STRONG 75/100 | HIGH 62/100 | Watch |
| 5 | BCH/USD | 185.13 | 79.08 | +0.07% | 1.11x | 2546 | MODERATE 65/100 | HIGH 62/100 | Watch |
| 6 | WLD/USD ⭐ | 0.2575 | 78.30 | +0.08% | 1.38x | 10763 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, XDG/USD, WLD/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
