# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T04:37:26.010089+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48712367241
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c0aa2a2876602bfd9b2b6aa2f7477eee9ffeed4d (atomic ledger/results publication)
**Ledger generation:** 3758 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.122308 | 90.776 | 77.769 | +4.28% | +0.71% | 1.95x | 5.7 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.1005 | 86.876 | 78.085 | +4.08% | +0.62% | 1.57x | 11.0 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 36.74 | 76.870 | 67.434 | +1.97% | -0.54% | 2.21x | 2.7 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1457.73 | 75.002 | 59.553 | +0.66% | +0.09% | 2.52x | 0.1 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78504 | 63.318 | 59.052 | +0.61% | +0.18% | 1.34x | 0.4 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 6 | FET/USD | 0.0895 | 60.373 | 61.293 | +3.71% | +0.34% | 0.74x | 11.2 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04157 | 60.066 | 53.447 | +0.82% | +0.34% | 1.49x | 2.4 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5782 | 55.344 | 59.188 | +1.40% | -0.09% | 0.66x | 1.7 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0476205 | 53.760 | 52.930 | +1.55% | -0.01% | 1.09x | 0.0 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 58.16 | 53.593 | 55.817 | +0.36% | -0.07% | 0.81x | 3.4 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | XMR/USD | 349.76 | 52.986 | 52.110 | +1.83% | +0.72% | 0.73x | 24.3 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.704e-06 | 52.805 | 46.482 | +1.20% | -0.54% | 1.90x | 2.7 | 2026-12-11T04:37:17.441645+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 78.085 | 0.1005 | +0.62% | 1.57x |
| 2 | XLM/USD | 77.769 | 0.122308 | +0.71% | 1.95x |
| 3 | LTC/USD | 67.434 | 36.74 | -0.54% | 2.21x |
| 4 | FET/USD | 61.293 | 0.0895 | +0.34% | 0.74x |
| 5 | ETH/USD | 59.553 | 1457.73 | +0.09% | 2.52x |
| 6 | SUI/USD | 59.188 | 0.5782 | -0.09% | 0.66x |
| 7 | XRP/USD | 59.052 | 0.78504 | +0.18% | 1.34x |
| 8 | SOL/USD | 55.817 | 58.16 | -0.07% | 0.81x |
| 9 | NIGHT/USD | 53.447 | 0.04157 | +0.34% | 1.49x |
| 10 | XDG/USD | 52.930 | 0.0476205 | -0.01% | 1.09x |
| 11 | XMR/USD | 52.110 | 349.76 | +0.72% | 0.73x |
| 12 | PEPE/USD | 46.482 | 3.704e-06 | -0.54% | 1.90x |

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

- Persisted scans: 3758; predictions: 35350; observations: 2275115.
- Matured sampled outcomes across 1/6/24/48h: 100537; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 679 (sampled only; not a success-rate estimate).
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

**Writer:** 48712367241 · **Generation:** 3758 · **Legacy run:** 48712367241
**Main quote time:** 2026-12-11T04:37:26.010089+00:00 · **Legacy report time:** 2026-12-11T04:38:04.674089+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.122308 | 90.78 | +0.71% | 1.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.1005 | 86.88 | +0.62% | 1.57x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | LTC/USD | 36.74 | 76.87 | -0.54% | 2.21x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD ⭐ | 1457.73 | 75.00 | +0.09% | 2.52x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.78504 | 63.32 | +0.18% | 1.34x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | FET/USD | 0.0895 | 60.37 | +0.34% | 0.74x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.04157 | 60.07 | +0.34% | 1.49x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | SUI/USD | 0.5782 | 55.34 | -0.09% | 0.66x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XDG/USD | 0.0476205 | 53.76 | -0.01% | 1.09x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 58.16 | 53.59 | -0.07% | 0.81x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 11 | XMR/USD | 349.76 | 52.99 | +0.72% | 0.73x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |
| 12 | PEPE/USD | 3.704e-06 | 52.80 | -0.54% | 1.90x | MODERATE 46/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.122229 | 91.71 | +0.71% | 1.95x | 8265 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.10025 | 86.99 | +0.62% | 1.57x | 14671 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | CAP/USD | 0.103383 | 79.10 | +0.68% | 3.53x | 9858 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1458.31 | 66.56 | +0.09% | 2.52x | 41235 | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | XRP/USD ⭐ | 0.78501 | 60.86 | +0.18% | 1.34x | 25131 | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD ⭐ | 0.04157 | 56.40 | +0.34% | 1.49x | 28803 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XLM/USD, ALGO/USD, ETH/USD, XRP/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
