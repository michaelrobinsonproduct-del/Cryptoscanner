# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T16:03:51.089589+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53161911294
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 81f7ac9dc6f4b7675e7d654da9d607189d3347dd (atomic ledger/results publication)
**Ledger generation:** 6164 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.786 | 105.216 | 88.936 | +8.77% | +0.26% | 8.79x | 5.0 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.6679 | 90.348 | 97.373 | +6.83% | -0.34% | 0.47x | 5.3 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.77623 | 88.521 | 83.124 | +6.42% | +1.01% | 1.03x | 13.9 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 4 | TNSR/USD | 0.01314 | 87.108 | 72.082 | +7.09% | +2.26% | 1.37x | 7.6 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.10498 | 77.818 | 73.582 | +8.10% | +0.30% | 1.27x | 24.8 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5394 | 77.073 | 62.073 | +3.43% | +0.00% | 3.57x | 1.9 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5597 | 76.977 | 67.238 | +1.93% | +0.12% | 1.91x | 1.8 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | STRK/USD | 0.07976 | 75.931 | 74.380 | +3.40% | +0.52% | 0.90x | 8.8 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ADA/USD | 0.128808 | 75.490 | 76.944 | +3.38% | -0.40% | 1.05x | 3.4 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 10 | NIGHT/USD | 0.04296 | 75.154 | 76.250 | +5.89% | -0.28% | 1.03x | 2.3 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | HYPE/USD | 72.16 | 70.247 | 76.113 | +3.12% | +0.10% | 0.36x | 1.4 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.003694 | 68.017 | 64.896 | +4.56% | +0.03% | 1.30x | 2.7 | 2027-01-01T16:03:43.057646+00:00 | Not calibrated | MODERATE 59/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.373 | 2.6679 | -0.34% | 0.47x |
| 2 | VVV/USD | 88.936 | 37.786 | +0.26% | 8.79x |
| 3 | DGAI/USD | 83.124 | 0.77623 | +1.01% | 1.03x |
| 4 | ADA/USD | 76.944 | 0.128808 | -0.40% | 1.05x |
| 5 | NIGHT/USD | 76.250 | 0.04296 | -0.28% | 1.03x |
| 6 | HYPE/USD | 76.113 | 72.16 | +0.10% | 0.36x |
| 7 | STRK/USD | 74.380 | 0.07976 | +0.52% | 0.90x |
| 8 | USELESS/USD | 73.582 | 0.10498 | +0.30% | 1.27x |
| 9 | TNSR/USD | 72.082 | 0.01314 | +2.26% | 1.37x |
| 10 | SUI/USD | 67.238 | 0.5597 | +0.12% | 1.91x |
| 11 | PENGU/USD | 64.896 | 0.003694 | +0.03% | 1.30x |
| 12 | DOT/USD | 62.073 | 0.5394 | +0.00% | 3.57x |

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

- Persisted scans: 6164; predictions: 59859; observations: 3722825.
- Matured sampled outcomes across 1/6/24/48h: 186154; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53161911294 · **Generation:** 6164 · **Legacy run:** 53161911294
**Main quote time:** 2027-01-01T16:03:51.089589+00:00 · **Legacy report time:** 2027-01-01T16:04:42.083008+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.786 | 105.22 | +0.26% | 8.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 2.6679 | 90.35 | -0.34% | 0.47x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.77623 | 88.52 | +1.01% | 1.03x | STRONG 84/100 | HIGH 68/100 | Watch |
| 4 | TNSR/USD | 0.01314 | 87.11 | +2.26% | 1.37x | STRONG 89/100 | HIGH 67/100 | Watch |
| 5 | USELESS/USD ⭐ | 0.10498 | 77.82 | +0.30% | 1.27x | STRONG 74/100 | HIGH 67/100 | Watch |
| 6 | DOT/USD | 0.5394 | 77.07 | +0.00% | 3.57x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD ⭐ | 0.5597 | 76.98 | +0.12% | 1.91x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | STRK/USD | 0.07976 | 75.93 | +0.52% | 0.90x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 9 | ADA/USD | 0.128808 | 75.49 | -0.40% | 1.05x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 10 | NIGHT/USD | 0.04296 | 75.15 | -0.28% | 1.03x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 11 | HYPE/USD | 72.16 | 70.25 | +0.10% | 0.36x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | PENGU/USD | 0.003694 | 68.02 | +0.03% | 1.30x | MODERATE 59/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.068 | 88.74 | +0.26% | 8.79x | 7607 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.77671 | 82.26 | +1.01% | 1.03x | 37355 | STRONG 81/100 | HIGH 68/100 | Watch |
| 3 | USELESS/USD ⭐ | 0.10531 | 78.58 | +0.30% | 1.27x | 4349 | STRONG 74/100 | HIGH 67/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5598 | 75.61 | +0.12% | 1.91x | 6229 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, DGAI/USD, USELESS/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
