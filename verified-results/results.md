# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T18:17:09.870404+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53178290924
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 53bb693ceb8d4968c225514ad516403f66f78b72 (atomic ledger/results publication)
**Ledger generation:** 6173 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.466 | 96.121 | 93.755 | +10.73% | -2.53% | 3.46x | 12.5 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | NEAR/USD | 2.6894 | 91.719 | 97.025 | +7.69% | -0.58% | 0.76x | 5.9 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1299 | 87.256 | 77.394 | +6.30% | -0.92% | 2.44x | 15.4 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.1081 | 83.500 | 78.779 | +11.32% | -0.46% | 1.70x | 12.0 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.77438 | 80.187 | 81.831 | +6.17% | -0.25% | 0.96x | 12.7 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | HYPE/USD | 72.89 | 80.115 | 83.422 | +4.16% | -0.29% | 0.81x | 1.4 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DRIFT/USD | 0.006469 | 77.130 | 75.507 | +8.16% | -1.07% | 1.70x | 1.5 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 8 | ADA/USD | 0.127962 | 70.070 | 70.929 | +2.70% | -0.64% | 1.24x | 5.9 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ZEC/USD | 1037.52 | 66.856 | 71.494 | +2.61% | -0.02% | 0.54x | 3.6 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.553 | 64.123 | 70.416 | +5.54% | -0.66% | 0.70x | 7.8 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | SOL/USD | 60.69 | 62.001 | 65.427 | +1.61% | -0.31% | 0.81x | 1.6 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ETH/USD | 1612.78 | 61.154 | 61.669 | +0.96% | -0.32% | 1.11x | 0.1 | 2027-01-01T18:17:04.092278+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.025 | 2.6894 | -0.58% | 0.76x |
| 2 | VVV/USD | 93.755 | 38.466 | -2.53% | 3.46x |
| 3 | HYPE/USD | 83.422 | 72.89 | -0.29% | 0.81x |
| 4 | DGAI/USD | 81.831 | 0.77438 | -0.25% | 0.96x |
| 5 | USELESS/USD | 78.779 | 0.1081 | -0.46% | 1.70x |
| 6 | ENA/USD | 77.394 | 0.1299 | -0.92% | 2.44x |
| 7 | DRIFT/USD | 75.507 | 0.006469 | -1.07% | 1.70x |
| 8 | ZEC/USD | 71.494 | 1037.52 | -0.02% | 0.54x |
| 9 | ADA/USD | 70.929 | 0.127962 | -0.64% | 1.24x |
| 10 | LIGHTER/USD | 70.416 | 2.553 | -0.66% | 0.70x |
| 11 | SOL/USD | 65.427 | 60.69 | -0.31% | 0.81x |
| 12 | ETH/USD | 61.669 | 1612.78 | -0.32% | 1.11x |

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

- Persisted scans: 6173; predictions: 59967; observations: 3728278.
- Matured sampled outcomes across 1/6/24/48h: 186633; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1405 (sampled only; not a success-rate estimate).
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

**Writer:** 53178290924 · **Generation:** 6173 · **Legacy run:** 53178290924
**Main quote time:** 2027-01-01T18:17:09.870404+00:00 · **Legacy report time:** 2027-01-01T18:17:44.857477+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 38.466 | 96.12 | -2.53% | 3.46x | STRONG 73/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | NEAR/USD | 2.6894 | 91.72 | -0.58% | 0.76x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 3 | ENA/USD | 0.1299 | 87.26 | -0.92% | 2.44x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 4 | USELESS/USD | 0.1081 | 83.50 | -0.46% | 1.70x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 5 | DGAI/USD | 0.77438 | 80.19 | -0.25% | 0.96x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 6 | HYPE/USD | 72.89 | 80.11 | -0.29% | 0.81x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 7 | DRIFT/USD | 0.006469 | 77.13 | -1.07% | 1.70x | MODERATE 59/100 | VERY_HIGH 77/100 | Watch |
| 8 | ADA/USD | 0.127962 | 70.07 | -0.64% | 1.24x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 9 | ZEC/USD | 1037.52 | 66.86 | -0.02% | 0.54x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 10 | LIGHTER/USD | 2.553 | 64.12 | -0.66% | 0.70x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 11 | SOL/USD | 60.69 | 62.00 | -0.31% | 0.81x | WEAK 36/100 | HIGH 68/100 | Watch |
| 12 | ETH/USD | 1612.78 | 61.15 | -0.32% | 1.11x | WEAK 41/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
