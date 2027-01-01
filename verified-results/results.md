# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T13:46:17.371494+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53146332907
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3e4fd08c6ca1660a5d133d505a8aa894d4bd3d1d (atomic ledger/results publication)
**Ledger generation:** 6155 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 36.676 | 98.559 | 83.044 | +5.58% | +0.18% | 2.46x | 5.7 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.7072 | 97.051 | 97.596 | +8.41% | -0.32% | 1.11x | 4.8 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ADA/USD | 0.129808 | 96.826 | 81.382 | +4.18% | +0.43% | 2.33x | 5.8 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NIGHT/USD | 0.04347 | 94.311 | 78.158 | +7.15% | +0.23% | 5.07x | 6.9 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | PUMP/USD | 0.003875 | 92.545 | 78.964 | +5.53% | -0.28% | 2.56x | 7.7 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1287 | 90.559 | 75.170 | +5.32% | +0.08% | 3.97x | 7.8 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 7 | DRIFT/USD | 0.006561 | 88.019 | 74.160 | +9.70% | -0.23% | 2.67x | 4.6 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.10585 | 80.078 | 79.535 | +9.00% | +0.73% | 0.69x | 14.2 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5653 | 76.450 | 74.767 | +2.95% | +0.43% | 0.95x | 1.8 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HYPE/USD | 72.37 | 73.878 | 77.525 | +3.42% | -0.40% | 0.83x | 2.8 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XBT/USD | 49528 | 73.426 | 57.785 | +0.40% | +0.13% | 9.89x | 0.0 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 12 | TAO/USD | 154.3743 | 72.174 | 63.066 | +1.23% | -0.50% | 2.16x | 1.1 | 2027-01-01T13:46:09.469177+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.596 | 2.7072 | -0.32% | 1.11x |
| 2 | VVV/USD | 83.044 | 36.676 | +0.18% | 2.46x |
| 3 | ADA/USD | 81.382 | 0.129808 | +0.43% | 2.33x |
| 4 | USELESS/USD | 79.535 | 0.10585 | +0.73% | 0.69x |
| 5 | PUMP/USD | 78.964 | 0.003875 | -0.28% | 2.56x |
| 6 | NIGHT/USD | 78.158 | 0.04347 | +0.23% | 5.07x |
| 7 | HYPE/USD | 77.525 | 72.37 | -0.40% | 0.83x |
| 8 | ENA/USD | 75.170 | 0.1287 | +0.08% | 3.97x |
| 9 | SUI/USD | 74.767 | 0.5653 | +0.43% | 0.95x |
| 10 | DRIFT/USD | 74.160 | 0.006561 | -0.23% | 2.67x |
| 11 | TAO/USD | 63.066 | 154.3743 | -0.50% | 2.16x |
| 12 | XBT/USD | 57.785 | 49528 | +0.13% | 9.89x |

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

- Persisted scans: 6155; predictions: 59751; observations: 3717371.
- Matured sampled outcomes across 1/6/24/48h: 185662; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53146332907 · **Generation:** 6155 · **Legacy run:** 53146332907
**Main quote time:** 2027-01-01T13:46:17.371494+00:00 · **Legacy report time:** 2027-01-01T13:46:53.096124+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 36.676 | 98.56 | +0.18% | 2.46x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD | 2.7072 | 97.05 | -0.32% | 1.11x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 3 | ADA/USD ⭐ | 0.129808 | 96.83 | +0.43% | 2.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD | 0.04347 | 94.31 | +0.23% | 5.07x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | PUMP/USD | 0.003875 | 92.54 | -0.28% | 2.56x | STRONG 76/100 | HIGH 61/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1287 | 90.56 | +0.08% | 3.97x | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | DRIFT/USD | 0.006561 | 88.02 | -0.23% | 2.67x | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 8 | USELESS/USD | 0.10585 | 80.08 | +0.73% | 0.69x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 9 | SUI/USD | 0.5653 | 76.45 | +0.43% | 0.95x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 10 | HYPE/USD | 72.37 | 73.88 | -0.40% | 0.83x | WEAK 42/100 | HIGH 68/100 | Watch |
| 11 | XBT/USD | 49528 | 73.43 | +0.13% | 9.89x | STRONG 82/100 | HIGH 55/100 | Watch |
| 12 | TAO/USD | 154.3743 | 72.17 | -0.50% | 2.16x | MODERATE 66/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.129773 | 95.35 | +0.43% | 2.33x | 13799 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PENGU/USD | 0.003665 | 87.78 | +0.38% | 9.52x | 2940 | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 36.822 | 86.54 | +0.18% | 2.46x | 7479 | STRONG 93/100 | HIGH 61/100 | Watch |
| 4 | ENA/USD ⭐ | 0.1286 | 85.32 | +0.08% | 3.97x | 4555 | STRONG 98/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, ADA/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
