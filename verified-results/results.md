# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T21:34:12.148540+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52617805459
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 14f4192476dd3a8611a5af119a5e0f638b5c43c9 (atomic ledger/results publication)
**Ledger generation:** 5854 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11316 | 102.648 | 97.124 | +6.14% | +0.34% | 1.38x | 1.8 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 861.04 | 88.469 | 92.183 | +5.39% | +0.35% | 0.45x | 1.0 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.4267 | 83.178 | 68.929 | +5.06% | +0.90% | 1.98x | 6.3 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | STRK/USD | 0.05823 | 76.013 | 85.153 | +6.84% | -0.33% | 0.25x | 12.0 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | CAP/USD | 0.103751 | 75.154 | 60.568 | +3.97% | -0.08% | 3.04x | 0.3 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ZAMA/USD | 0.03005 | 64.393 | 53.195 | +3.84% | -0.76% | 91.82x | 10.0 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2501 | 57.125 | 66.261 | +1.99% | -0.71% | 0.44x | 5.3 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | FIGHT/USD | 0.02127 | 55.137 | 65.382 | +10.67% | -0.33% | 0.14x | 28.2 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | WEAK 23/100 | EXTREME 93/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.286359 | 38.003 | 42.016 | +0.73% | -0.07% | 0.63x | 1.0 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PENGU/USD | 0.00319 | 36.447 | 40.135 | +0.60% | +0.06% | 0.60x | 9.4 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1185 | 27.219 | 32.051 | +0.77% | -0.50% | 0.77x | 8.4 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | AKT/USD | 0.3505 | 23.240 | 25.245 | +0.57% | +0.06% | 0.77x | 20.0 | 2026-12-29T21:34:05.015658+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 97.124 | 0.11316 | +0.34% | 1.38x |
| 2 | ZEC/USD | 92.183 | 861.04 | +0.35% | 0.45x |
| 3 | STRK/USD | 85.153 | 0.05823 | -0.33% | 0.25x |
| 4 | PEARL/USD | 68.929 | 1.4267 | +0.90% | 1.98x |
| 5 | NEAR/USD | 66.261 | 2.2501 | -0.71% | 0.44x |
| 6 | FIGHT/USD | 65.382 | 0.02127 | -0.33% | 0.14x |
| 7 | CAP/USD | 60.568 | 0.103751 | -0.08% | 3.04x |
| 8 | ZAMA/USD | 53.195 | 0.03005 | -0.76% | 91.82x |
| 9 | TRX/USD | 42.016 | 0.286359 | -0.07% | 0.63x |
| 10 | PENGU/USD | 40.135 | 0.00319 | +0.06% | 0.60x |
| 11 | PONS/USD | 32.051 | 0.1185 | -0.50% | 0.77x |
| 12 | AKT/USD | 25.245 | 0.3505 | +0.06% | 0.77x |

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

- Persisted scans: 5854; predictions: 56311; observations: 3535271.
- Matured sampled outcomes across 1/6/24/48h: 171491; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52617805459 · **Generation:** 5854 · **Legacy run:** 52617805459
**Main quote time:** 2026-12-29T21:34:12.148540+00:00 · **Legacy report time:** 2026-12-29T21:34:52.572243+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11316 | 102.65 | +0.34% | 1.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 861.04 | 88.47 | +0.35% | 0.45x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.4267 | 83.18 | +0.90% | 1.98x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD | 0.05823 | 76.01 | -0.33% | 0.25x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 5 | CAP/USD | 0.103751 | 75.15 | -0.08% | 3.04x | MODERATE 68/100 | HIGH 66/100 | Watch |
| 6 | ZAMA/USD | 0.03005 | 64.39 | -0.76% | 91.82x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 7 | NEAR/USD | 2.2501 | 57.12 | -0.71% | 0.44x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | FIGHT/USD | 0.02127 | 55.14 | -0.33% | 0.14x | WEAK 23/100 | EXTREME 93/100 | Do nothing |
| 9 | TRX/USD | 0.286359 | 38.00 | -0.07% | 0.63x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PENGU/USD | 0.00319 | 36.45 | +0.06% | 0.60x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 11 | PONS/USD | 0.1185 | 27.22 | -0.50% | 0.77x | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | AKT/USD | 0.3505 | 23.24 | +0.06% | 0.77x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11355 | 90.19 | +0.34% | 1.38x | 12194 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PEARL/USD ⭐ | 1.4285 | 83.01 | +0.90% | 1.98x | 12615 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
