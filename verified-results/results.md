# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T09:56:52.784644+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49259198268
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6ca1ff24675761fc272815f4f7e3fec9dd257a35 (atomic ledger/results publication)
**Ledger generation:** 4095 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8077 | 73.785 | 56.983 | +10.24% | +1.53% | 1.92x | 39.6 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | MON/USD | 0.00752 | 66.215 | 70.310 | +11.24% | +0.27% | 0.46x | 26.7 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | TIA/USD | 0.2423 | 65.038 | 49.001 | +2.97% | +0.21% | 3.39x | 8.3 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09562 | 64.911 | 56.922 | +2.87% | +0.44% | 1.58x | 7.3 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.645e-06 | 53.499 | 38.087 | +0.72% | +0.08% | 3.78x | 5.5 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.5197 | 53.456 | 57.211 | +0.54% | +0.51% | 0.37x | 3.2 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | UNI/USD | 4.0277 | 52.908 | 48.770 | +1.82% | +0.28% | 1.27x | 4.7 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TAO/USD | 149.4005 | 47.050 | 41.147 | +0.76% | +0.70% | 1.24x | 4.8 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ZAMA/USD | 0.0362 | 42.667 | 50.519 | +3.75% | +0.25% | 0.09x | 13.8 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | USELESS/USD | 0.07918 | 40.182 | 22.133 | +0.61% | +0.61% | 2.85x | 27.8 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5619 | 35.532 | 36.900 | +1.01% | +0.34% | 0.69x | 5.3 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | TRX/USD | 0.277449 | 35.215 | 37.063 | +0.45% | -0.16% | 0.89x | 1.8 | 2026-12-14T09:56:45.201626+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 70.310 | 0.00752 | +0.27% | 0.46x |
| 2 | NEAR/USD | 57.211 | 2.5197 | +0.51% | 0.37x |
| 3 | TRUMP/USD | 56.983 | 0.8077 | +1.53% | 1.92x |
| 4 | ALGO/USD | 56.922 | 0.09562 | +0.44% | 1.58x |
| 5 | ZAMA/USD | 50.519 | 0.0362 | +0.25% | 0.09x |
| 6 | TIA/USD | 49.001 | 0.2423 | +0.21% | 3.39x |
| 7 | UNI/USD | 48.770 | 4.0277 | +0.28% | 1.27x |
| 8 | TAO/USD | 41.147 | 149.4005 | +0.70% | 1.24x |
| 9 | PEPE/USD | 38.087 | 3.645e-06 | +0.08% | 3.78x |
| 10 | TRX/USD | 37.063 | 0.277449 | -0.16% | 0.89x |
| 11 | DOT/USD | 36.900 | 0.5619 | +0.34% | 0.69x |
| 12 | USELESS/USD | 22.133 | 0.07918 | +0.61% | 2.85x |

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

- Persisted scans: 4095; predictions: 39321; observations: 2477546.
- Matured sampled outcomes across 1/6/24/48h: 116588; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49259198268 · **Generation:** 4095 · **Legacy run:** 49259198268
**Main quote time:** 2026-12-14T09:56:52.784644+00:00 · **Legacy report time:** 2026-12-14T09:57:35.987912+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8077 | 73.78 | +1.53% | 1.92x | STRONG 77/100 | VERY_HIGH 72/100 | Watch |
| 2 | MON/USD | 0.00752 | 66.22 | +0.27% | 0.46x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 3 | TIA/USD ⭐ | 0.2423 | 65.04 | +0.21% | 3.39x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 4 | ALGO/USD ⭐ | 0.09562 | 64.91 | +0.44% | 1.58x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD | 3.645e-06 | 53.50 | +0.08% | 3.78x | STRONG 72/100 | HIGH 60/100 | Watch |
| 6 | NEAR/USD | 2.5197 | 53.46 | +0.51% | 0.37x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | UNI/USD ⭐ | 4.0277 | 52.91 | +0.28% | 1.27x | STRONG 71/100 | HIGH 55/100 | Watch |
| 8 | TAO/USD | 149.4005 | 47.05 | +0.70% | 1.24x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 9 | ZAMA/USD | 0.0362 | 42.67 | +0.25% | 0.09x | MODERATE 46/100 | EXTREME 88/100 | Do nothing |
| 10 | USELESS/USD | 0.07918 | 40.18 | +0.61% | 2.85x | MODERATE 65/100 | VERY_HIGH 72/100 | Watch |
| 11 | DOT/USD | 0.5619 | 35.53 | +0.34% | 0.69x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 12 | TRX/USD | 0.277449 | 35.22 | -0.16% | 0.89x | WEAK 23/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8095 | 72.95 | +1.53% | 1.92x | 1874 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 2 | TIA/USD ⭐ | 0.2423 | 68.42 | +0.21% | 3.39x | 1917 | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.09565 | 67.12 | +0.44% | 1.58x | 4635 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD | 0.03956 | 65.51 | +0.74% | 1.24x | 4227 | MODERATE 63/100 | HIGH 68/100 | Watch |
| 5 | UNI/USD ⭐ | 4.0277 | 54.83 | +0.28% | 1.27x | 4906 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TRUMP/USD, TIA/USD, ALGO/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
