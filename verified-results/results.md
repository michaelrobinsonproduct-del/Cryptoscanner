# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T11:45:58.854940+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53133236916
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9425b1e9017883e012db048208130cddbefe5e33 (atomic ledger/results publication)
**Ledger generation:** 6147 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6746 | 94.868 | 96.822 | +7.10% | +0.12% | 0.74x | 6.4 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | STRK/USD | 0.08306 | 90.182 | 83.733 | +7.67% | +0.15% | 1.57x | 32.5 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04313 | 89.618 | 78.072 | +6.31% | -0.69% | 5.98x | 9.3 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 1022.4 | 75.151 | 62.125 | +1.12% | -0.39% | 6.00x | 1.4 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TIA/USD | 0.2635 | 75.148 | 73.239 | +8.66% | -0.30% | 1.34x | 7.6 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1293 | 74.367 | 77.580 | +5.81% | +0.23% | 0.56x | 15.5 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XRP/USD | 0.74983 | 69.141 | 65.346 | +1.50% | +0.09% | 1.34x | 0.3 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.76616 | 66.385 | 67.414 | +5.04% | -0.06% | 0.93x | 25.4 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | HYPE/USD | 71.35 | 65.019 | 68.003 | +1.96% | -0.08% | 0.74x | 1.4 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ADA/USD | 0.128165 | 63.236 | 71.215 | +2.86% | -0.31% | 0.36x | 7.6 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5596 | 62.715 | 67.493 | +1.91% | +0.20% | 0.42x | 1.8 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1615.52 | 61.582 | 62.870 | +1.13% | -0.14% | 0.94x | 0.1 | 2027-01-01T11:45:51.076988+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.822 | 2.6746 | +0.12% | 0.74x |
| 2 | STRK/USD | 83.733 | 0.08306 | +0.15% | 1.57x |
| 3 | NIGHT/USD | 78.072 | 0.04313 | -0.69% | 5.98x |
| 4 | ENA/USD | 77.580 | 0.1293 | +0.23% | 0.56x |
| 5 | TIA/USD | 73.239 | 0.2635 | -0.30% | 1.34x |
| 6 | ADA/USD | 71.215 | 0.128165 | -0.31% | 0.36x |
| 7 | HYPE/USD | 68.003 | 71.35 | -0.08% | 0.74x |
| 8 | SUI/USD | 67.493 | 0.5596 | +0.20% | 0.42x |
| 9 | DGAI/USD | 67.414 | 0.76616 | -0.06% | 0.93x |
| 10 | XRP/USD | 65.346 | 0.74983 | +0.09% | 1.34x |
| 11 | ETH/USD | 62.870 | 1615.52 | -0.14% | 0.94x |
| 12 | ZEC/USD | 62.125 | 1022.4 | -0.39% | 6.00x |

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

- Persisted scans: 6147; predictions: 59655; observations: 3712523.
- Matured sampled outcomes across 1/6/24/48h: 185212; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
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

**Writer:** 53133236916 · **Generation:** 6147 · **Legacy run:** 53133236916
**Main quote time:** 2027-01-01T11:45:58.854940+00:00 · **Legacy report time:** 2027-01-01T11:46:30.423057+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6746 | 94.87 | +0.12% | 0.74x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 2 | STRK/USD ⭐ | 0.08306 | 90.18 | +0.15% | 1.57x | STRONG 80/100 | HIGH 67/100 | Watch |
| 3 | NIGHT/USD | 0.04313 | 89.62 | -0.69% | 5.98x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 1022.4 | 75.15 | -0.39% | 6.00x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | TIA/USD | 0.2635 | 75.15 | -0.30% | 1.34x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 6 | ENA/USD | 0.1293 | 74.37 | +0.23% | 0.56x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 7 | XRP/USD | 0.74983 | 69.14 | +0.09% | 1.34x | STRONG 70/100 | HIGH 55/100 | Watch |
| 8 | DGAI/USD | 0.76616 | 66.39 | -0.06% | 0.93x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | HYPE/USD | 71.35 | 65.02 | -0.08% | 0.74x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 10 | ADA/USD | 0.128165 | 63.24 | -0.31% | 0.36x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | SUI/USD | 0.5596 | 62.72 | +0.20% | 0.42x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1615.52 | 61.58 | -0.14% | 0.94x | WEAK 36/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.08309 | 87.73 | +0.15% | 1.57x | 11103 | STRONG 74/100 | HIGH 67/100 | Watch |
| 2 | DOT/USD | 0.541 | 87.63 | +0.20% | 1.99x | 8429 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
