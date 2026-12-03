# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T19:49:34.567635+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47188330794
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e6f35a23161535b6ec536c8b86a993c6d0b02f28 (atomic ledger/results publication)
**Ledger generation:** 2901 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05037 | 89.350 | 91.563 | +5.64% | -0.18% | 0.87x | 2.0 | 2026-12-03T19:49:29.669055+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.3084 | 81.654 | 90.073 | +5.31% | -1.08% | 0.70x | 4.2 | 2026-12-03T19:49:29.669055+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | PAXG/USD | 3740.24 | 72.942 | 75.691 | +3.06% | +0.08% | 0.69x | 1.4 | 2026-12-03T19:49:29.669055+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SHX/USD | 0.003349 | 71.037 | 57.082 | +4.66% | -0.21% | 2.90x | 14.9 | 2026-12-03T19:49:29.669055+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | INJ/USD | 6.137 | 70.943 | 65.689 | +1.88% | +0.07% | 1.49x | 4.9 | 2026-12-03T19:49:29.669055+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4787 | 69.600 | 40.310 | +1.04% | +2.86% | 6.88x | 29.1 | 2026-12-03T19:49:29.669055+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 7 | XAUT/USD | 3741.4 | 65.680 | 65.427 | +3.01% | +0.14% | 0.95x | 0.3 | 2026-12-03T19:49:29.669055+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.8043 | 60.417 | 63.550 | +3.70% | -0.50% | 0.93x | 6.2 | 2026-12-03T19:49:29.669055+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TRIA/USD | 0.00254 | 48.000 | 54.036 | +5.57% | -0.12% | 0.46x | 31.6 | 2026-12-03T19:49:29.669055+00:00 | Not calibrated | WEAK 19/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | XPL/USD | 0.04558 | 29.004 | 30.179 | +0.29% | -0.28% | 1.02x | 10.9 | 2026-12-03T19:49:29.669055+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 91.563 | 0.05037 | -0.18% | 0.87x |
| 2 | NEAR/USD | 90.073 | 3.3084 | -1.08% | 0.70x |
| 3 | PAXG/USD | 75.691 | 3740.24 | +0.08% | 0.69x |
| 4 | INJ/USD | 65.689 | 6.137 | +0.07% | 1.49x |
| 5 | XAUT/USD | 65.427 | 3741.4 | +0.14% | 0.95x |
| 6 | TRUMP/USD | 63.550 | 0.8043 | -0.50% | 0.93x |
| 7 | SHX/USD | 57.082 | 0.003349 | -0.21% | 2.90x |
| 8 | TRIA/USD | 54.036 | 0.00254 | -0.12% | 0.46x |
| 9 | PEARL/USD | 40.310 | 1.4787 | +2.86% | 6.88x |
| 10 | XPL/USD | 30.179 | 0.04558 | -0.28% | 1.02x |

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

- Persisted scans: 2901; predictions: 26506; observations: 1759670.
- Matured sampled outcomes across 1/6/24/48h: 73246; gap abstentions: 28179. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47188330794 · **Generation:** 2901 · **Legacy run:** 47188330794
**Main quote time:** 2026-12-03T19:49:34.567635+00:00 · **Legacy report time:** 2026-12-03T19:50:34.992226+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05037 | 89.35 | -0.18% | 0.87x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 2 | NEAR/USD | 3.3084 | 81.65 | -1.08% | 0.70x | MODERATE 46/100 | VERY_HIGH 80/100 | Watch |
| 3 | PAXG/USD | 3740.24 | 72.94 | +0.08% | 0.69x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 4 | SHX/USD ⭐ | 0.003349 | 71.04 | -0.21% | 2.90x | STRONG 71/100 | VERY_HIGH 72/100 | Watch |
| 5 | INJ/USD ⭐ | 6.137 | 70.94 | +0.07% | 1.49x | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | PEARL/USD ⭐ | 1.4787 | 69.60 | +2.86% | 6.88x | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 7 | XAUT/USD ⭐ | 3741.4 | 65.68 | +0.14% | 0.95x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 8 | TRUMP/USD | 0.8043 | 60.42 | -0.50% | 0.93x | WEAK 35/100 | HIGH 68/100 | Watch |
| 9 | TRIA/USD | 0.00254 | 48.00 | -0.12% | 0.46x | WEAK 19/100 | EXTREME 100/100 | Do nothing |
| 10 | XPL/USD | 0.04558 | 29.00 | -0.28% | 1.02x | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XAUT/USD ⭐ | 3742.3 | 82.79 | +0.18% | 1.16x | 6034 | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | SHX/USD ⭐ | 0.003349 | 73.12 | +0.09% | 1.42x | 2791 | STRONG 77/100 | HIGH 66/100 | Watch |
| 3 | INJ/USD ⭐ | 6.137 | 68.72 | +0.57% | 1.56x | 14689 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 4 | PEARL/USD ⭐ | 1.4831 | 64.67 | +3.44% | 9.50x | 18317 | STRONG 87/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** SHX/USD, INJ/USD, PEARL/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
