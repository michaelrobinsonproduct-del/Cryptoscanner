# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T05:34:47.311437+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49726863856
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a4ecec5d4fcb5f3f4785079e932099f56e41ef9d (atomic ledger/results publication)
**Ledger generation:** 4342 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 151.3344 | 90.336 | 85.271 | +4.79% | +0.44% | 1.29x | 6.6 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 24.075 | 89.467 | 77.016 | +4.59% | -0.51% | 2.72x | 7.9 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 42.68 | 89.201 | 88.338 | +5.10% | +0.28% | 0.94x | 4.7 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1507 | 86.082 | 73.122 | +9.76% | +1.15% | 1.72x | 6.6 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 55.93 | 82.296 | 67.386 | +2.02% | -0.02% | 2.83x | 3.6 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1407.68 | 76.983 | 69.404 | +2.07% | +0.07% | 1.72x | 0.1 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 7 | BNB/USD | 434.72 | 73.663 | 59.122 | +1.07% | -0.09% | 3.53x | 1.8 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.821 | 72.469 | 66.389 | +8.31% | -0.13% | 1.68x | 23.2 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 9 | ZEC/USD | 630.06 | 72.463 | 67.198 | +2.12% | -0.10% | 1.58x | 5.2 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5337 | 71.807 | 59.648 | +0.83% | +0.07% | 2.18x | 1.9 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 11 | HYPE/USD | 63.52 | 69.831 | 70.241 | +2.40% | +0.22% | 0.85x | 3.1 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0448172 | 69.393 | 54.260 | +1.67% | +0.09% | 2.47x | 0.8 | 2026-12-16T05:34:37.958574+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 88.338 | 42.68 | +0.28% | 0.94x |
| 2 | TAO/USD | 85.271 | 151.3344 | +0.44% | 1.29x |
| 3 | VVV/USD | 77.016 | 24.075 | -0.51% | 2.72x |
| 4 | PONS/USD | 73.122 | 0.1507 | +1.15% | 1.72x |
| 5 | HYPE/USD | 70.241 | 63.52 | +0.22% | 0.85x |
| 6 | ETH/USD | 69.404 | 1407.68 | +0.07% | 1.72x |
| 7 | SOL/USD | 67.386 | 55.93 | -0.02% | 2.83x |
| 8 | ZEC/USD | 67.198 | 630.06 | -0.10% | 1.58x |
| 9 | TRUMP/USD | 66.389 | 0.821 | -0.13% | 1.68x |
| 10 | SUI/USD | 59.648 | 0.5337 | +0.07% | 2.18x |
| 11 | BNB/USD | 59.122 | 434.72 | -0.09% | 3.53x |
| 12 | XDG/USD | 54.260 | 0.0448172 | +0.09% | 2.47x |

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

- Persisted scans: 4342; predictions: 41998; observations: 2625273.
- Matured sampled outcomes across 1/6/24/48h: 123707; gap abstentions: 39193. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49726863856 · **Generation:** 4342 · **Legacy run:** 49726863856
**Main quote time:** 2026-12-16T05:34:47.311437+00:00 · **Legacy report time:** 2026-12-16T05:35:21.998761+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.3344 | 90.34 | +0.44% | 1.29x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD | 24.075 | 89.47 | -0.51% | 2.72x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD | 42.68 | 89.20 | +0.28% | 0.94x | STRONG 75/100 | HIGH 62/100 | Watch |
| 4 | PONS/USD | 0.1507 | 86.08 | +1.15% | 1.72x | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 55.93 | 82.30 | -0.02% | 2.83x | STRONG 81/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1407.68 | 76.98 | +0.07% | 1.72x | STRONG 73/100 | HIGH 55/100 | Watch |
| 7 | BNB/USD | 434.72 | 73.66 | -0.09% | 3.53x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 8 | TRUMP/USD ⭐ | 0.821 | 72.47 | -0.13% | 1.68x | MODERATE 56/100 | VERY_HIGH 78/100 | Watch |
| 9 | ZEC/USD | 630.06 | 72.46 | -0.10% | 1.58x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 10 | SUI/USD | 0.5337 | 71.81 | +0.07% | 2.18x | STRONG 81/100 | HIGH 55/100 | Watch |
| 11 | HYPE/USD | 63.52 | 69.83 | +0.22% | 0.85x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 12 | XDG/USD | 0.0448172 | 69.39 | +0.09% | 2.47x | STRONG 80/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 151.5668 | 90.31 | +0.28% | 2.00x | 8625 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BASED/USD | 0.05127 | 85.71 | +2.83% | 3.58x | 4214 | STRONG 88/100 | VERY_HIGH 72/100 | Watch |
| 3 | SOL/USD ⭐ | 55.96 | 76.29 | +0.20% | 1.58x | 30282 | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.8192 | 73.85 | +0.06% | 1.47x | 4422 | STRONG 77/100 | HIGH 66/100 | Watch |

**Same-run overlap:** TAO/USD, SOL/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
