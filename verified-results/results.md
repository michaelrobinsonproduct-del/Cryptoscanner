# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T09:02:51.096785+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50467710635
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0ecaa26e52980921f19e730ee826cac08b8341b4 (atomic ledger/results publication)
**Ledger generation:** 4666 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.6216 | 100.201 | 90.134 | +5.25% | +0.29% | 1.86x | 3.2 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 178.438 | 99.843 | 96.027 | +8.66% | +0.44% | 1.16x | 7.9 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SOL/USD | 60.38 | 96.287 | 86.812 | +4.66% | -0.03% | 1.96x | 1.7 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0501841 | 94.570 | 80.190 | +4.79% | -0.00% | 2.44x | 1.4 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 43.4 | 93.582 | 80.990 | +3.88% | -0.48% | 27.67x | 2.3 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 4.215e-06 | 91.763 | 95.322 | +6.47% | -1.22% | 1.25x | 4.7 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | MODERATE 56/100 | HIGH 65/100 | Do nothing | WATCH |
| 7 | NIGHT/USD | 0.03994 | 79.155 | 91.972 | +11.32% | -0.70% | 0.07x | 12.5 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79678 | 75.950 | 78.922 | +3.47% | -0.24% | 0.82x | 0.8 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XLM/USD | 0.121328 | 75.528 | 72.955 | +2.78% | -0.10% | 1.31x | 3.1 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.4387 | 74.212 | 77.522 | +3.60% | -0.24% | 0.79x | 5.3 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ETH/USD | 1568.01 | 72.709 | 79.653 | +3.53% | -0.54% | 0.57x | 0.1 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 47023 | 72.237 | 75.253 | +2.89% | -0.19% | 0.79x | 0.0 | 2026-12-19T09:02:43.123804+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.027 | 178.438 | +0.44% | 1.16x |
| 2 | PEPE/USD | 95.322 | 4.215e-06 | -1.22% | 1.25x |
| 3 | NIGHT/USD | 91.972 | 0.03994 | -0.70% | 0.07x |
| 4 | SUI/USD | 90.134 | 0.6216 | +0.29% | 1.86x |
| 5 | SOL/USD | 86.812 | 60.38 | -0.03% | 1.96x |
| 6 | LTC/USD | 80.990 | 43.4 | -0.48% | 27.67x |
| 7 | XDG/USD | 80.190 | 0.0501841 | -0.00% | 2.44x |
| 8 | ETH/USD | 79.653 | 1568.01 | -0.54% | 0.57x |
| 9 | XRP/USD | 78.922 | 0.79678 | -0.24% | 0.82x |
| 10 | NEAR/USD | 77.522 | 2.4387 | -0.24% | 0.79x |
| 11 | XBT/USD | 75.253 | 47023 | -0.19% | 0.79x |
| 12 | XLM/USD | 72.955 | 0.121328 | -0.10% | 1.31x |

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

- Persisted scans: 4666; predictions: 45856; observations: 2819671.
- Matured sampled outcomes across 1/6/24/48h: 135706; gap abstentions: 43867. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50467710635 · **Generation:** 4666 · **Legacy run:** 50467710635
**Main quote time:** 2026-12-19T09:02:51.096785+00:00 · **Legacy report time:** 2026-12-19T09:03:20.341111+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.6216 | 100.20 | +0.29% | 1.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 178.438 | 99.84 | +0.44% | 1.16x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD | 60.38 | 96.29 | -0.03% | 1.96x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | XDG/USD | 0.0501841 | 94.57 | -0.00% | 2.44x | STRONG 77/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD | 43.4 | 93.58 | -0.48% | 27.67x | STRONG 77/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 4.215e-06 | 91.76 | -1.22% | 1.25x | MODERATE 56/100 | HIGH 65/100 | Do nothing |
| 7 | NIGHT/USD | 0.03994 | 79.15 | -0.70% | 0.07x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 8 | XRP/USD | 0.79678 | 75.95 | -0.24% | 0.82x | WEAK 43/100 | HIGH 68/100 | Watch |
| 9 | XLM/USD | 0.121328 | 75.53 | -0.10% | 1.31x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | NEAR/USD | 2.4387 | 74.21 | -0.24% | 0.79x | WEAK 42/100 | HIGH 68/100 | Watch |
| 11 | ETH/USD | 1568.01 | 72.71 | -0.54% | 0.57x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 47023 | 72.24 | -0.19% | 0.79x | WEAK 41/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.6214 | 97.88 | +0.29% | 1.86x | 7397 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 177.928 | 86.97 | +0.44% | 1.16x | 11831 | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | INJ/USD | 5.074 | 84.36 | +0.16% | 2.09x | 4216 | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | WLD/USD | 0.2634 | 79.90 | +0.73% | 1.40x | 9213 | STRONG 80/100 | HIGH 61/100 | Watch |

**Same-run overlap:** SUI/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
