# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T02:48:12.138931+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52665272666
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2e1d319e1aed3970bb410f938d397ede3ad1007e (atomic ledger/results publication)
**Ledger generation:** 5885 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06339 | 109.040 | 82.137 | +8.03% | +2.38% | 4.11x | 19.0 | 2026-12-30T02:48:04.066407+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 36.324 | 75.752 | 63.191 | +1.88% | -0.49% | 2.60x | 9.9 | 2026-12-30T02:48:04.066407+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 875.14 | 74.341 | 59.906 | +1.19% | -0.11% | 3.86x | 6.9 | 2026-12-30T02:48:04.066407+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.09297 | 71.772 | 73.581 | +3.78% | +0.04% | 0.80x | 8.6 | 2026-12-30T02:48:04.066407+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003365 | 62.678 | 54.861 | +2.69% | +1.78% | 0.89x | 14.9 | 2026-12-30T02:48:04.066407+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04182 | 59.120 | 59.951 | +2.47% | -0.38% | 1.11x | 7.2 | 2026-12-30T02:48:04.066407+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | TAO/USD | 178.2356 | 51.609 | 54.925 | +0.62% | +0.21% | 0.56x | 8.9 | 2026-12-30T02:48:04.066407+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZAMA/USD | 0.03189 | 43.123 | 49.298 | +3.74% | -1.67% | 1.22x | 18.8 | 2026-12-30T02:48:04.066407+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 9 | PAXG/USD | 3529.95 | 30.002 | 36.119 | +0.25% | -0.08% | 0.43x | 1.3 | 2026-12-30T02:48:04.066407+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | AKT/USD | 0.351 | 26.828 | 26.546 | +0.37% | -0.17% | 1.11x | 14.3 | 2026-12-30T02:48:04.066407+00:00 | Not calibrated | WEAK 18/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 82.137 | 0.06339 | +2.38% | 4.11x |
| 2 | CC/USD | 73.581 | 0.09297 | +0.04% | 0.80x |
| 3 | VVV/USD | 63.191 | 36.324 | -0.49% | 2.60x |
| 4 | NIGHT/USD | 59.951 | 0.04182 | -0.38% | 1.11x |
| 5 | ZEC/USD | 59.906 | 875.14 | -0.11% | 3.86x |
| 6 | TAO/USD | 54.925 | 178.2356 | +0.21% | 0.56x |
| 7 | PENGU/USD | 54.861 | 0.003365 | +1.78% | 0.89x |
| 8 | ZAMA/USD | 49.298 | 0.03189 | -1.67% | 1.22x |
| 9 | PAXG/USD | 36.119 | 3529.95 | -0.08% | 0.43x |
| 10 | AKT/USD | 26.546 | 0.351 | -0.17% | 1.11x |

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

- Persisted scans: 5885; predictions: 56652; observations: 3554003.
- Matured sampled outcomes across 1/6/24/48h: 172633; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1158 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52665272666 · **Generation:** 5885 · **Legacy run:** 52665272666
**Main quote time:** 2026-12-30T02:48:12.138931+00:00 · **Legacy report time:** 2026-12-30T02:48:44.625858+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06339 | 109.04 | +2.38% | 4.11x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD | 36.324 | 75.75 | -0.49% | 2.60x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 875.14 | 74.34 | -0.11% | 3.86x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | CC/USD | 0.09297 | 71.77 | +0.04% | 0.80x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 5 | PENGU/USD | 0.003365 | 62.68 | +1.78% | 0.89x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 6 | NIGHT/USD | 0.04182 | 59.12 | -0.38% | 1.11x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | TAO/USD | 178.2356 | 51.61 | +0.21% | 0.56x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZAMA/USD | 0.03189 | 43.12 | -1.67% | 1.22x | WEAK 27/100 | VERY_HIGH 83/100 | Do nothing |
| 9 | PAXG/USD | 3529.95 | 30.00 | -0.08% | 0.43x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | AKT/USD | 0.351 | 26.83 | -0.17% | 1.11x | WEAK 18/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06339 | 95.12 | +2.38% | 4.11x | 10507 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
