# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T18:46:30.215738+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53182019166
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f0774281601822ca579af7249d172f360d02c1b0 (atomic ledger/results publication)
**Ledger generation:** 6176 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6882 | 96.640 | 97.766 | +7.64% | +0.11% | 0.83x | 4.5 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 73.13 | 93.921 | 85.141 | +4.50% | +0.08% | 1.84x | 2.7 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 38.69 | 86.590 | 96.377 | +11.38% | -0.59% | 0.32x | 7.2 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1307 | 84.817 | 78.548 | +6.96% | +0.54% | 1.36x | 15.3 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | STRONG 82/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.7724 | 79.262 | 80.029 | +5.90% | -0.25% | 1.05x | 12.3 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | XRP/USD | 0.75039 | 79.133 | 65.410 | +1.57% | -0.08% | 2.41x | 1.2 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ZEC/USD | 1036.67 | 73.505 | 72.157 | +2.53% | -0.02% | 1.14x | 1.1 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.10688 | 71.681 | 77.377 | +10.06% | -0.58% | 0.72x | 14.0 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | QNT/USD | 120.35 | 67.662 | 71.688 | +5.32% | +0.22% | 0.48x | 7.5 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.128126 | 64.949 | 72.361 | +2.83% | -0.20% | 0.36x | 4.9 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 60.65 | 63.201 | 64.957 | +1.54% | -0.13% | 0.89x | 1.6 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5597 | 63.152 | 63.952 | +1.93% | -0.32% | 1.08x | 1.8 | 2027-01-01T18:46:21.260582+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.766 | 2.6882 | +0.11% | 0.83x |
| 2 | VVV/USD | 96.377 | 38.69 | -0.59% | 0.32x |
| 3 | HYPE/USD | 85.141 | 73.13 | +0.08% | 1.84x |
| 4 | DGAI/USD | 80.029 | 0.7724 | -0.25% | 1.05x |
| 5 | ENA/USD | 78.548 | 0.1307 | +0.54% | 1.36x |
| 6 | USELESS/USD | 77.377 | 0.10688 | -0.58% | 0.72x |
| 7 | ADA/USD | 72.361 | 0.128126 | -0.20% | 0.36x |
| 8 | ZEC/USD | 72.157 | 1036.67 | -0.02% | 1.14x |
| 9 | QNT/USD | 71.688 | 120.35 | +0.22% | 0.48x |
| 10 | XRP/USD | 65.410 | 0.75039 | -0.08% | 2.41x |
| 11 | SOL/USD | 64.957 | 60.65 | -0.13% | 0.89x |
| 12 | SUI/USD | 63.952 | 0.5597 | -0.32% | 1.08x |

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

- Persisted scans: 6176; predictions: 60003; observations: 3730096.
- Matured sampled outcomes across 1/6/24/48h: 186700; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1406 (sampled only; not a success-rate estimate).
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

**Writer:** 53182019166 · **Generation:** 6176 · **Legacy run:** 53182019166
**Main quote time:** 2027-01-01T18:46:30.215738+00:00 · **Legacy report time:** 2027-01-01T18:47:04.119040+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6882 | 96.64 | +0.11% | 0.83x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 73.13 | 93.92 | +0.08% | 1.84x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD | 38.69 | 86.59 | -0.59% | 0.32x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1307 | 84.82 | +0.54% | 1.36x | STRONG 92/100 | HIGH 61/100 | Watch |
| 5 | DGAI/USD | 0.7724 | 79.26 | -0.25% | 1.05x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 6 | XRP/USD | 0.75039 | 79.13 | -0.08% | 2.41x | STRONG 70/100 | HIGH 61/100 | Watch |
| 7 | ZEC/USD | 1036.67 | 73.51 | -0.02% | 1.14x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 8 | USELESS/USD | 0.10688 | 71.68 | -0.58% | 0.72x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 9 | QNT/USD | 120.35 | 67.66 | +0.22% | 0.48x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.128126 | 64.95 | -0.20% | 0.36x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 60.65 | 63.20 | -0.13% | 0.89x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | SUI/USD | 0.5597 | 63.15 | -0.32% | 1.08x | WEAK 42/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 73.07 | 100.00 | +0.08% | 1.84x | 11574 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1308 | 79.77 | +0.54% | 1.36x | 4686 | STRONG 90/100 | HIGH 61/100 | Watch |

**Same-run overlap:** HYPE/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
