# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T23:25:55.901314+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50552481425
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4fffb6bd9c1f3f7cb0e61445f5b141eae1816443 (atomic ledger/results publication)
**Ledger generation:** 4727 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.12 | 94.960 | 83.653 | +4.21% | -0.17% | 2.21x | 1.7 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 178.6717 | 92.880 | 97.496 | +8.80% | -0.13% | 0.60x | 5.0 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PEPE/USD | 4.126e-06 | 92.271 | 79.680 | +4.22% | -0.48% | 2.67x | 7.3 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 43.74 | 91.523 | 85.551 | +4.69% | -0.34% | 1.77x | 4.6 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03884 | 91.438 | 88.152 | +8.25% | +0.47% | 1.10x | 2.6 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79226 | 89.887 | 75.126 | +2.88% | -0.05% | 3.06x | 0.1 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1558.13 | 88.934 | 75.086 | +2.87% | -0.23% | 3.48x | 0.1 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1347 | 84.039 | 92.571 | +11.97% | -0.07% | 0.18x | 14.9 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | XMR/USD | 377.71 | 82.251 | 90.420 | +5.51% | -0.03% | 0.20x | 6.4 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0500474 | 80.596 | 78.460 | +4.51% | -0.17% | 1.30x | 0.9 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6085 | 72.476 | 75.394 | +3.03% | -0.21% | 0.81x | 1.6 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XBT/USD | 47029.9 | 70.534 | 75.358 | +2.91% | -0.16% | 0.60x | 0.0 | 2026-12-19T23:25:49.939832+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.496 | 178.6717 | -0.13% | 0.60x |
| 2 | ENA/USD | 92.571 | 0.1347 | -0.07% | 0.18x |
| 3 | XMR/USD | 90.420 | 377.71 | -0.03% | 0.20x |
| 4 | NIGHT/USD | 88.152 | 0.03884 | +0.47% | 1.10x |
| 5 | LTC/USD | 85.551 | 43.74 | -0.34% | 1.77x |
| 6 | SOL/USD | 83.653 | 60.12 | -0.17% | 2.21x |
| 7 | PEPE/USD | 79.680 | 4.126e-06 | -0.48% | 2.67x |
| 8 | XDG/USD | 78.460 | 0.0500474 | -0.17% | 1.30x |
| 9 | SUI/USD | 75.394 | 0.6085 | -0.21% | 0.81x |
| 10 | XBT/USD | 75.358 | 47029.9 | -0.16% | 0.60x |
| 11 | XRP/USD | 75.126 | 0.79226 | -0.05% | 3.06x |
| 12 | ETH/USD | 75.086 | 1558.13 | -0.23% | 3.48x |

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

- Persisted scans: 4727; predictions: 46588; observations: 2856365.
- Matured sampled outcomes across 1/6/24/48h: 137242; gap abstentions: 45074. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50552481425 · **Generation:** 4727 · **Legacy run:** 50552481425
**Main quote time:** 2026-12-19T23:25:55.901314+00:00 · **Legacy report time:** 2026-12-19T23:26:34.926169+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 60.12 | 94.96 | -0.17% | 2.21x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD | 178.6717 | 92.88 | -0.13% | 0.60x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | PEPE/USD | 4.126e-06 | 92.27 | -0.48% | 2.67x | STRONG 76/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD | 43.74 | 91.52 | -0.34% | 1.77x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.03884 | 91.44 | +0.47% | 1.10x | STRONG 91/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD | 0.79226 | 89.89 | -0.05% | 3.06x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1558.13 | 88.93 | -0.23% | 3.48x | STRONG 74/100 | HIGH 61/100 | Watch |
| 8 | ENA/USD | 0.1347 | 84.04 | -0.07% | 0.18x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 9 | XMR/USD | 377.71 | 82.25 | -0.03% | 0.20x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 10 | XDG/USD | 0.0500474 | 80.60 | -0.17% | 1.30x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 11 | SUI/USD | 0.6085 | 72.48 | -0.21% | 0.81x | WEAK 41/100 | HIGH 68/100 | Watch |
| 12 | XBT/USD | 47029.9 | 70.53 | -0.16% | 0.60x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03885 | 90.29 | +0.47% | 1.10x | 19134 | STRONG 90/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
