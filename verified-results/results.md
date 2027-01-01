# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T08:01:36.929088+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53109626488
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 53545232e025a6bdddbe4916922f6d4d6934494a (atomic ledger/results publication)
**Ledger generation:** 6131 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04297 | 90.092 | 85.509 | +5.92% | +0.21% | 1.35x | 9.3 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 2 | WLD/USD | 0.2371 | 81.139 | 66.350 | +5.10% | -0.04% | 7.31x | 12.7 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5795 | 80.811 | 75.909 | +3.29% | +0.39% | 1.29x | 4.3 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5543 | 76.586 | 59.681 | +0.95% | +0.38% | 4.20x | 3.6 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ZEC/USD | 1021.28 | 76.008 | 60.369 | +1.00% | +0.13% | 2.77x | 3.3 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 60.17 | 74.742 | 59.325 | +0.74% | +0.08% | 2.98x | 1.7 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | MON/USD | 0.00923 | 66.611 | 78.113 | +6.58% | -1.49% | 0.60x | 10.8 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | ACU/USD | 0.1228 | 66.076 | 73.013 | +11.23% | -0.33% | 0.47x | 8.1 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | STRK/USD | 0.07844 | 63.260 | 62.969 | +1.69% | +0.33% | 0.86x | 7.7 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 10 | VVV/USD | 35.276 | 60.319 | 60.952 | +1.55% | -0.43% | 1.15x | 7.9 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XLM/USD | 0.106545 | 58.070 | 55.727 | +0.30% | +0.06% | 1.20x | 2.8 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.761e-06 | 53.829 | 45.769 | +1.24% | +0.03% | 1.79x | 2.7 | 2027-01-01T08:01:31.260589+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 85.509 | 0.04297 | +0.21% | 1.35x |
| 2 | MON/USD | 78.113 | 0.00923 | -1.49% | 0.60x |
| 3 | NEAR/USD | 75.909 | 2.5795 | +0.39% | 1.29x |
| 4 | ACU/USD | 73.013 | 0.1228 | -0.33% | 0.47x |
| 5 | WLD/USD | 66.350 | 0.2371 | -0.04% | 7.31x |
| 6 | STRK/USD | 62.969 | 0.07844 | +0.33% | 0.86x |
| 7 | VVV/USD | 60.952 | 35.276 | -0.43% | 1.15x |
| 8 | ZEC/USD | 60.369 | 1021.28 | +0.13% | 2.77x |
| 9 | SUI/USD | 59.681 | 0.5543 | +0.38% | 4.20x |
| 10 | SOL/USD | 59.325 | 60.17 | +0.08% | 2.98x |
| 11 | XLM/USD | 55.727 | 0.106545 | +0.06% | 1.20x |
| 12 | PEPE/USD | 45.769 | 3.761e-06 | +0.03% | 1.79x |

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

- Persisted scans: 6131; predictions: 59463; observations: 3702828.
- Matured sampled outcomes across 1/6/24/48h: 184442; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1392 (sampled only; not a success-rate estimate).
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

**Writer:** 53109626488 · **Generation:** 6131 · **Legacy run:** 53109626488
**Main quote time:** 2027-01-01T08:01:36.929088+00:00 · **Legacy report time:** 2027-01-01T08:02:13.453952+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04297 | 90.09 | +0.21% | 1.35x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | WLD/USD | 0.2371 | 81.14 | -0.04% | 7.31x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.5795 | 80.81 | +0.39% | 1.29x | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5543 | 76.59 | +0.38% | 4.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 1021.28 | 76.01 | +0.13% | 2.77x | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 60.17 | 74.74 | +0.08% | 2.98x | STRONG 82/100 | HIGH 55/100 | Watch |
| 7 | MON/USD | 0.00923 | 66.61 | -1.49% | 0.60x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 8 | ACU/USD | 0.1228 | 66.08 | -0.33% | 0.47x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 9 | STRK/USD | 0.07844 | 63.26 | +0.33% | 0.86x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 10 | VVV/USD | 35.276 | 60.32 | -0.43% | 1.15x | WEAK 40/100 | HIGH 68/100 | Watch |
| 11 | XLM/USD | 0.106545 | 58.07 | +0.06% | 1.20x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 12 | PEPE/USD | 3.761e-06 | 53.83 | +0.03% | 1.79x | MODERATE 62/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04296 | 88.98 | +0.21% | 1.35x | 17153 | STRONG 99/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.5831 | 80.58 | +0.39% | 1.29x | 20776 | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | DRIFT/USD | 0.0067 | 76.45 | +0.69% | 1.90x | 5597 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5543 | 68.81 | +0.38% | 4.20x | 6651 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | ONDO/USD | 0.13846 | 68.35 | +0.14% | 2.09x | 8912 | STRONG 74/100 | HIGH 61/100 | Watch |
| 6 | ZEC/USD ⭐ | 1021.04 | 65.73 | +0.13% | 2.77x | 44639 | STRONG 88/100 | HIGH 55/100 | Watch |
| 7 | DGAI/USD | 0.7379 | 61.86 | +0.44% | 1.29x | 38965 | MODERATE 66/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, NEAR/USD, SUI/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
