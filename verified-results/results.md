# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T09:46:58.584212+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50471853583
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 750be289703342451a94a587fa655792212d0ed8 (atomic ledger/results publication)
**Ledger generation:** 4669 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03945 | 105.400 | 95.504 | +9.95% | -0.78% | 2.38x | 5.1 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 179.3694 | 102.108 | 97.628 | +9.22% | +0.27% | 1.31x | 4.7 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.43 | 90.789 | 75.748 | +3.23% | +0.01% | 4.60x | 3.7 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 4.167e-06 | 86.714 | 87.181 | +5.25% | +0.02% | 0.94x | 4.8 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SOL/USD | 60.1 | 84.366 | 83.411 | +4.18% | -0.15% | 1.17x | 1.7 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2597 | 80.515 | 83.422 | +10.70% | -0.34% | 0.88x | 3.8 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6201 | 79.038 | 88.353 | +4.99% | -0.62% | 0.38x | 3.2 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LTC/USD | 43.53 | 74.855 | 83.172 | +4.19% | +0.23% | 0.05x | 2.3 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79522 | 73.910 | 77.377 | +3.27% | -0.15% | 0.73x | 1.0 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ETH/USD | 1564.37 | 71.938 | 77.906 | +3.29% | -0.01% | 0.41x | 0.2 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0500016 | 71.152 | 77.452 | +4.41% | -0.11% | 0.42x | 0.6 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XLM/USD | 0.1208 | 70.787 | 71.308 | +2.34% | +0.05% | 0.92x | 0.1 | 2026-12-19T09:46:49.968958+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.628 | 179.3694 | +0.27% | 1.31x |
| 2 | NIGHT/USD | 95.504 | 0.03945 | -0.78% | 2.38x |
| 3 | SUI/USD | 88.353 | 0.6201 | -0.62% | 0.38x |
| 4 | PEPE/USD | 87.181 | 4.167e-06 | +0.02% | 0.94x |
| 5 | WLD/USD | 83.422 | 0.2597 | -0.34% | 0.88x |
| 6 | SOL/USD | 83.411 | 60.1 | -0.15% | 1.17x |
| 7 | LTC/USD | 83.172 | 43.53 | +0.23% | 0.05x |
| 8 | ETH/USD | 77.906 | 1564.37 | -0.01% | 0.41x |
| 9 | XDG/USD | 77.452 | 0.0500016 | -0.11% | 0.42x |
| 10 | XRP/USD | 77.377 | 0.79522 | -0.15% | 0.73x |
| 11 | NEAR/USD | 75.748 | 2.43 | +0.01% | 4.60x |
| 12 | XLM/USD | 71.308 | 0.1208 | +0.05% | 0.92x |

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

- Persisted scans: 4669; predictions: 45892; observations: 2821477.
- Matured sampled outcomes across 1/6/24/48h: 135754; gap abstentions: 43939. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50471853583 · **Generation:** 4669 · **Legacy run:** 50471853583
**Main quote time:** 2026-12-19T09:46:58.584212+00:00 · **Legacy report time:** 2026-12-19T09:47:30.346731+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03945 | 105.40 | -0.78% | 2.38x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD ⭐ | 179.3694 | 102.11 | +0.27% | 1.31x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD | 2.43 | 90.79 | +0.01% | 4.60x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD | 4.167e-06 | 86.71 | +0.02% | 0.94x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD | 60.1 | 84.37 | -0.15% | 1.17x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 6 | WLD/USD | 0.2597 | 80.52 | -0.34% | 0.88x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 7 | SUI/USD | 0.6201 | 79.04 | -0.62% | 0.38x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 8 | LTC/USD | 43.53 | 74.86 | +0.23% | 0.05x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 9 | XRP/USD | 0.79522 | 73.91 | -0.15% | 0.73x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 10 | ETH/USD | 1564.37 | 71.94 | -0.01% | 0.41x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 11 | XDG/USD | 0.0500016 | 71.15 | -0.11% | 0.42x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | XLM/USD | 0.1208 | 70.79 | +0.05% | 0.92x | MODERATE 55/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 179.4882 | 90.93 | +0.27% | 1.31x | 12245 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
