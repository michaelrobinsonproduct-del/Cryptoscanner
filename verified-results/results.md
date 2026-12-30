# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T18:51:05.300357+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52816018908
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5d552aa0005e55504f9fa7b693afd3f803460cfc (atomic ledger/results publication)
**Ledger generation:** 5972 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 942.25 | 106.473 | 96.549 | +8.95% | -0.27% | 2.13x | 6.9 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.0964 | 99.753 | 96.887 | +7.61% | +0.71% | 0.93x | 6.2 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.4286 | 93.381 | 96.707 | +6.54% | +0.30% | 0.52x | 6.6 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | UNI/USD | 4.731 | 78.340 | 87.104 | +4.83% | -0.05% | 0.15x | 3.4 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003474 | 76.406 | 82.457 | +6.01% | -0.32% | 0.55x | 11.5 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11873 | 73.243 | 82.141 | +4.48% | -0.44% | 0.33x | 8.4 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | POPCAT/USD | 0.0252 | 69.448 | 66.360 | +8.62% | +0.16% | 1.23x | 19.9 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04198 | 67.628 | 72.683 | +2.87% | +0.00% | 0.49x | 4.8 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.303 | 66.816 | 69.571 | +4.73% | +0.00% | 0.72x | 13.0 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ETH/USD | 1559.48 | 60.247 | 65.196 | +1.52% | -0.10% | 0.56x | 0.8 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1221 | 56.701 | 66.594 | +4.54% | -0.16% | 0.09x | 8.2 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XBT/USD | 48351.6 | 53.045 | 59.779 | +0.68% | -0.03% | 0.34x | 0.0 | 2026-12-30T18:50:56.938103+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 96.887 | 0.0964 | +0.71% | 0.93x |
| 2 | NEAR/USD | 96.707 | 2.4286 | +0.30% | 0.52x |
| 3 | ZEC/USD | 96.549 | 942.25 | -0.27% | 2.13x |
| 4 | UNI/USD | 87.104 | 4.731 | -0.05% | 0.15x |
| 5 | PENGU/USD | 82.457 | 0.003474 | -0.32% | 0.55x |
| 6 | ALGO/USD | 82.141 | 0.11873 | -0.44% | 0.33x |
| 7 | NIGHT/USD | 72.683 | 0.04198 | +0.00% | 0.49x |
| 8 | LIGHTER/USD | 69.571 | 2.303 | +0.00% | 0.72x |
| 9 | ENA/USD | 66.594 | 0.1221 | -0.16% | 0.09x |
| 10 | POPCAT/USD | 66.360 | 0.0252 | +0.16% | 1.23x |
| 11 | ETH/USD | 65.196 | 1559.48 | -0.10% | 0.56x |
| 12 | XBT/USD | 59.779 | 48351.6 | -0.03% | 0.34x |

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

- Persisted scans: 5972; predictions: 57694; observations: 3606582.
- Matured sampled outcomes across 1/6/24/48h: 176180; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1172 (sampled only; not a success-rate estimate).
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

**Writer:** 52816018908 · **Generation:** 5972 · **Legacy run:** 52816018908
**Main quote time:** 2026-12-30T18:51:05.300357+00:00 · **Legacy report time:** 2026-12-30T18:51:42.175596+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 942.25 | 106.47 | -0.27% | 2.13x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | CC/USD | 0.0964 | 99.75 | +0.71% | 0.93x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | NEAR/USD | 2.4286 | 93.38 | +0.30% | 0.52x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 4 | UNI/USD | 4.731 | 78.34 | -0.05% | 0.15x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 5 | PENGU/USD | 0.003474 | 76.41 | -0.32% | 0.55x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 6 | ALGO/USD | 0.11873 | 73.24 | -0.44% | 0.33x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 7 | POPCAT/USD ⭐ | 0.0252 | 69.45 | +0.16% | 1.23x | MODERATE 65/100 | VERY_HIGH 80/100 | Watch |
| 8 | NIGHT/USD | 0.04198 | 67.63 | +0.00% | 0.49x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 9 | LIGHTER/USD | 2.303 | 66.82 | +0.00% | 0.72x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 10 | ETH/USD | 1559.48 | 60.25 | -0.10% | 0.56x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | ENA/USD | 0.1221 | 56.70 | -0.16% | 0.09x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XBT/USD | 48351.6 | 53.05 | -0.03% | 0.34x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | POPCAT/USD ⭐ | 0.0252 | 64.49 | +0.16% | 1.23x | 1718 | MODERATE 57/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** POPCAT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
