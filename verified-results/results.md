# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T12:28:25.657281+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49539316426
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6a05769272cb39f0944eee17682d67216dc8658a (atomic ledger/results publication)
**Ledger generation:** 4243 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 587; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09947 | 118.115 | 89.955 | +9.31% | +2.63% | 4.73x | 14.1 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03642 | 89.672 | 86.692 | +5.84% | +0.58% | 1.01x | 8.2 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | QNT/USD | 114.9 | 83.305 | 66.468 | +3.34% | +0.37% | 3.82x | 4.4 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SAPIEN/USD | 0.04134 | 76.324 | 69.374 | +7.60% | -0.86% | 2.12x | 14.5 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1048 | 76.184 | 69.967 | +5.33% | +0.29% | 1.48x | 19.1 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CC/USD | 0.07292 | 73.619 | 66.544 | +4.25% | +0.22% | 1.60x | 1.4 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | TAO/USD | 147.4574 | 69.004 | 66.726 | +2.16% | -0.16% | 1.31x | 6.8 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | UNI/USD | 3.8852 | 65.993 | 58.216 | +2.44% | +0.78% | 1.39x | 4.4 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 9 | MON/USD | 0.00768 | 64.620 | 67.410 | +5.64% | +0.13% | 0.66x | 25.9 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | ADA/USD | 0.121165 | 61.702 | 64.132 | +2.94% | +0.47% | 0.52x | 6.2 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ETH/USD | 1391.46 | 60.266 | 58.961 | +0.57% | -0.14% | 1.20x | 0.1 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75261 | 57.004 | 61.723 | +0.97% | +0.00% | 0.53x | 0.1 | 2026-12-15T12:28:19.079015+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 89.955 | 0.09947 | +2.63% | 4.73x |
| 2 | NIGHT/USD | 86.692 | 0.03642 | +0.58% | 1.01x |
| 3 | ENA/USD | 69.967 | 0.1048 | +0.29% | 1.48x |
| 4 | SAPIEN/USD | 69.374 | 0.04134 | -0.86% | 2.12x |
| 5 | MON/USD | 67.410 | 0.00768 | +0.13% | 0.66x |
| 6 | TAO/USD | 66.726 | 147.4574 | -0.16% | 1.31x |
| 7 | CC/USD | 66.544 | 0.07292 | +0.22% | 1.60x |
| 8 | QNT/USD | 66.468 | 114.9 | +0.37% | 3.82x |
| 9 | ADA/USD | 64.132 | 0.121165 | +0.47% | 0.52x |
| 10 | XRP/USD | 61.723 | 0.75261 | +0.00% | 0.53x |
| 11 | ETH/USD | 58.961 | 1391.46 | -0.14% | 1.20x |
| 12 | UNI/USD | 58.216 | 3.8852 | +0.78% | 1.39x |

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

- Persisted scans: 4243; predictions: 40828; observations: 2566432.
- Matured sampled outcomes across 1/6/24/48h: 121601; gap abstentions: 37205. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49539316426 · **Generation:** 4243 · **Legacy run:** 49539316426
**Main quote time:** 2026-12-15T12:28:25.657281+00:00 · **Legacy report time:** 2026-12-15T12:28:56.950108+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09947 | 118.12 | +2.63% | 4.73x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03642 | 89.67 | +0.58% | 1.01x | STRONG 90/100 | HIGH 62/100 | Watch |
| 3 | QNT/USD ⭐ | 114.9 | 83.31 | +0.37% | 3.82x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SAPIEN/USD | 0.04134 | 76.32 | -0.86% | 2.12x | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1048 | 76.18 | +0.29% | 1.48x | STRONG 88/100 | HIGH 61/100 | Watch |
| 6 | CC/USD ⭐ | 0.07292 | 73.62 | +0.22% | 1.60x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | TAO/USD | 147.4574 | 69.00 | -0.16% | 1.31x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | UNI/USD | 3.8852 | 65.99 | +0.78% | 1.39x | STRONG 78/100 | HIGH 55/100 | Watch |
| 9 | MON/USD | 0.00768 | 64.62 | +0.13% | 0.66x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 10 | ADA/USD | 0.121165 | 61.70 | +0.47% | 0.52x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 11 | ETH/USD | 1391.46 | 60.27 | -0.14% | 1.20x | WEAK 40/100 | HIGH 68/100 | Watch |
| 12 | XRP/USD | 0.75261 | 57.00 | +0.00% | 0.53x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09995 | 99.28 | +2.63% | 4.73x | 9498 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD | 0.04806 | 94.54 | +3.61% | 2.99x | 7778 | STRONG 87/100 | EXTREME 87/100 | Do nothing |
| 3 | CC/USD ⭐ | 0.07299 | 89.82 | +0.22% | 1.60x | 5829 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.03642 | 87.74 | +0.58% | 1.01x | 22243 | STRONG 89/100 | HIGH 62/100 | Watch |
| 5 | QNT/USD ⭐ | 114.9 | 84.87 | +0.37% | 3.82x | 6630 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ICNT/USD | 0.4532 | 82.31 | +0.42% | 3.12x | 6665 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | ENA/USD ⭐ | 0.1055 | 80.17 | +0.29% | 1.48x | 4003 | STRONG 90/100 | HIGH 61/100 | Watch |
| 8 | INJ/USD | 4.777 | 78.43 | +0.38% | 3.20x | 5643 | STRONG 89/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, NIGHT/USD, QNT/USD, ENA/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
