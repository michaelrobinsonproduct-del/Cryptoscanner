# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T14:49:22.623628+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47130170352
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 655fb27365ef3329ff720100199c4223de5db756 (atomic ledger/results publication)
**Ledger generation:** 2873 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 843 | 114.593 | 88.715 | +9.49% | +4.31% | 1.43x | 22.6 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.3917 | 98.360 | 91.891 | +7.96% | -0.36% | 1.83x | 16.2 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 3 | INJ/USD | 6.217 | 81.595 | 66.912 | +3.20% | -0.06% | 4.30x | 6.4 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PAXG/USD | 3735.8 | 75.226 | 74.793 | +2.93% | +0.20% | 0.94x | 1.5 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.828 | 72.274 | 76.624 | +6.76% | -0.39% | 0.76x | 17.0 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | CT/USD | 0.1437 | 69.859 | 62.696 | +6.84% | -0.28% | 1.85x | 27.9 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | BAT/USD | 0.07472 | 67.251 | 64.611 | +5.49% | +0.92% | 0.80x | 12.1 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04877 | 66.219 | 63.441 | +2.29% | +1.37% | 0.59x | 2.0 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XAUT/USD | 3732.6 | 64.245 | 58.722 | +2.77% | +0.16% | 1.47x | 0.5 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4984 | 62.675 | 44.128 | +2.38% | +2.96% | 1.37x | 34.8 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 11 | ARB/USD | 0.1187 | 59.269 | 40.500 | +1.89% | +1.52% | 2.12x | 16.9 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 12 | MORPHO/USD | 1.58957 | 57.643 | 37.927 | +2.96% | +0.94% | 5.74x | 34.4 | 2026-12-03T14:49:14.583582+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 91.891 | 3.3917 | -0.36% | 1.83x |
| 2 | ZEC/USD | 88.715 | 843 | +4.31% | 1.43x |
| 3 | TRUMP/USD | 76.624 | 0.828 | -0.39% | 0.76x |
| 4 | PAXG/USD | 74.793 | 3735.8 | +0.20% | 0.94x |
| 5 | INJ/USD | 66.912 | 6.217 | -0.06% | 4.30x |
| 6 | BAT/USD | 64.611 | 0.07472 | +0.92% | 0.80x |
| 7 | NIGHT/USD | 63.441 | 0.04877 | +1.37% | 0.59x |
| 8 | CT/USD | 62.696 | 0.1437 | -0.28% | 1.85x |
| 9 | XAUT/USD | 58.722 | 3732.6 | +0.16% | 1.47x |
| 10 | PEARL/USD | 44.128 | 1.4984 | +2.96% | 1.37x |
| 11 | ARB/USD | 40.500 | 0.1187 | +1.52% | 2.12x |
| 12 | MORPHO/USD | 37.927 | 1.58957 | +0.94% | 5.74x |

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

- Persisted scans: 2873; predictions: 26179; observations: 1742617.
- Matured sampled outcomes across 1/6/24/48h: 72809; gap abstentions: 27459. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47130170352 · **Generation:** 2873 · **Legacy run:** 47130170352
**Main quote time:** 2026-12-03T14:49:22.623628+00:00 · **Legacy report time:** 2026-12-03T14:50:19.764139+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 843 | 114.59 | +4.31% | 1.43x | STRONG 85/100 | VERY_HIGH 77/100 | Watch |
| 2 | NEAR/USD | 3.3917 | 98.36 | -0.36% | 1.83x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 3 | INJ/USD | 6.217 | 81.60 | -0.06% | 4.30x | STRONG 71/100 | HIGH 61/100 | Watch |
| 4 | PAXG/USD | 3735.8 | 75.23 | +0.20% | 0.94x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 5 | TRUMP/USD | 0.828 | 72.27 | -0.39% | 0.76x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 6 | CT/USD | 0.1437 | 69.86 | -0.28% | 1.85x | MODERATE 45/100 | EXTREME 85/100 | Do nothing |
| 7 | BAT/USD | 0.07472 | 67.25 | +0.92% | 0.80x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 8 | NIGHT/USD | 0.04877 | 66.22 | +1.37% | 0.59x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 9 | XAUT/USD | 3732.6 | 64.25 | +0.16% | 1.47x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 10 | PEARL/USD ⭐ | 1.4984 | 62.68 | +2.96% | 1.37x | STRONG 76/100 | HIGH 67/100 | Watch |
| 11 | ARB/USD | 0.1187 | 59.27 | +1.52% | 2.12x | STRONG 80/100 | HIGH 66/100 | Watch |
| 12 | MORPHO/USD | 1.58957 | 57.64 | +0.94% | 5.74x | STRONG 74/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4943 | 72.11 | +2.66% | 3.01x | 15377 | STRONG 96/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
