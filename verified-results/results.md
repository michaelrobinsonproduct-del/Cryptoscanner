# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T12:46:41.970233+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53139702391
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3dd5c182988f1b9f6ad4cb36c91952d8a62540a5 (atomic ledger/results publication)
**Ledger generation:** 6151 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.7007 | 107.859 | 97.778 | +8.14% | +0.12% | 1.95x | 4.4 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ADA/USD | 0.128672 | 93.071 | 76.528 | +3.27% | +0.31% | 2.91x | 2.7 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | USELESS/USD | 0.10188 | 84.261 | 68.136 | +4.91% | +1.54% | 1.84x | 14.8 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | STRK/USD | 0.08158 | 84.068 | 86.082 | +5.76% | +1.12% | 0.24x | 18.4 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | HYPE/USD | 71.57 | 82.764 | 68.808 | +2.27% | -0.21% | 3.37x | 4.2 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TIA/USD | 0.2667 | 82.600 | 73.455 | +9.98% | +0.37% | 1.73x | 7.5 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Consider small entry | WATCH |
| 7 | ENA/USD | 0.1287 | 82.379 | 78.114 | +5.32% | -0.08% | 1.47x | 7.8 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.76539 | 78.421 | 77.019 | +4.93% | +0.51% | 0.88x | 4.6 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04316 | 78.045 | 80.103 | +6.38% | +0.16% | 0.71x | 2.3 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | DRIFT/USD | 0.006569 | 73.763 | 71.873 | +9.83% | +0.47% | 0.95x | 9.1 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0464888 | 69.223 | 53.029 | +0.92% | +0.24% | 3.32x | 0.1 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XRP/USD | 0.74759 | 68.710 | 63.290 | +1.19% | +0.08% | 1.50x | 0.1 | 2027-01-01T12:46:35.660779+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.778 | 2.7007 | +0.12% | 1.95x |
| 2 | STRK/USD | 86.082 | 0.08158 | +1.12% | 0.24x |
| 3 | NIGHT/USD | 80.103 | 0.04316 | +0.16% | 0.71x |
| 4 | ENA/USD | 78.114 | 0.1287 | -0.08% | 1.47x |
| 5 | DGAI/USD | 77.019 | 0.76539 | +0.51% | 0.88x |
| 6 | ADA/USD | 76.528 | 0.128672 | +0.31% | 2.91x |
| 7 | TIA/USD | 73.455 | 0.2667 | +0.37% | 1.73x |
| 8 | DRIFT/USD | 71.873 | 0.006569 | +0.47% | 0.95x |
| 9 | HYPE/USD | 68.808 | 71.57 | -0.21% | 3.37x |
| 10 | USELESS/USD | 68.136 | 0.10188 | +1.54% | 1.84x |
| 11 | XRP/USD | 63.290 | 0.74759 | +0.08% | 1.50x |
| 12 | XDG/USD | 53.029 | 0.0464888 | +0.24% | 3.32x |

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

- Persisted scans: 6151; predictions: 59703; observations: 3714947.
- Matured sampled outcomes across 1/6/24/48h: 185435; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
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

**Writer:** 53139702391 · **Generation:** 6151 · **Legacy run:** 53139702391
**Main quote time:** 2027-01-01T12:46:41.970233+00:00 · **Legacy report time:** 2027-01-01T12:47:21.127443+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.7007 | 107.86 | +0.12% | 1.95x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ADA/USD ⭐ | 0.128672 | 93.07 | +0.31% | 2.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | USELESS/USD ⭐ | 0.10188 | 84.26 | +1.54% | 1.84x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 4 | STRK/USD | 0.08158 | 84.07 | +1.12% | 0.24x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 5 | HYPE/USD | 71.57 | 82.76 | -0.21% | 3.37x | STRONG 71/100 | HIGH 61/100 | Watch |
| 6 | TIA/USD ⭐ | 0.2667 | 82.60 | +0.37% | 1.73x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 7 | ENA/USD | 0.1287 | 82.38 | -0.08% | 1.47x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | DGAI/USD | 0.76539 | 78.42 | +0.51% | 0.88x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 9 | NIGHT/USD | 0.04316 | 78.04 | +0.16% | 0.71x | MODERATE 59/100 | VERY_HIGH 75/100 | Watch |
| 10 | DRIFT/USD | 0.006569 | 73.76 | +0.47% | 0.95x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 11 | XDG/USD | 0.0464888 | 69.22 | +0.24% | 3.32x | STRONG 90/100 | HIGH 55/100 | Watch |
| 12 | XRP/USD | 0.74759 | 68.71 | +0.08% | 1.50x | MODERATE 69/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6999 | 98.97 | +0.12% | 1.95x | 23139 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | ADA/USD ⭐ | 0.128631 | 85.85 | +0.31% | 2.91x | 13733 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | USELESS/USD ⭐ | 0.10188 | 84.66 | +1.54% | 1.84x | 4442 | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 4 | TIA/USD ⭐ | 0.2673 | 82.87 | +0.37% | 1.73x | 3891 | STRONG 96/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, ADA/USD, USELESS/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
