# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T22:39:15.812017+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50548036703
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3962097b48e20cddb851bb056188b8c9c53f5fc5 (atomic ledger/results publication)
**Ledger generation:** 4723 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 379.11 | 97.286 | 96.207 | +5.91% | +0.08% | 1.07x | 0.3 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 2 | TAO/USD | 179.0044 | 93.590 | 96.790 | +9.00% | +0.30% | 0.53x | 6.4 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | LTC/USD | 43.94 | 91.623 | 90.052 | +5.17% | +0.07% | 1.12x | 2.3 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03871 | 86.273 | 88.168 | +7.89% | +0.00% | 0.81x | 2.6 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1346 | 84.844 | 92.559 | +11.89% | +0.36% | 0.05x | 14.9 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PEPE/USD | 4.141e-06 | 84.828 | 83.781 | +4.60% | -0.26% | 1.24x | 4.8 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SOL/USD | 60.12 | 79.665 | 83.653 | +4.21% | +0.12% | 0.54x | 1.7 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002915 | 75.939 | 80.443 | +6.27% | +0.24% | 0.43x | 6.9 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1558.53 | 74.307 | 75.271 | +2.90% | +0.22% | 0.79x | 0.1 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 7.89359 | 73.299 | 57.337 | +0.75% | +0.19% | 9.47x | 1.6 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6098 | 72.459 | 76.937 | +3.25% | +0.43% | 0.34x | 1.6 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0499807 | 71.373 | 77.712 | +4.37% | +0.28% | 0.22x | 0.5 | 2026-12-19T22:39:07.836163+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.790 | 179.0044 | +0.30% | 0.53x |
| 2 | XMR/USD | 96.207 | 379.11 | +0.08% | 1.07x |
| 3 | ENA/USD | 92.559 | 0.1346 | +0.36% | 0.05x |
| 4 | LTC/USD | 90.052 | 43.94 | +0.07% | 1.12x |
| 5 | NIGHT/USD | 88.168 | 0.03871 | +0.00% | 0.81x |
| 6 | PEPE/USD | 83.781 | 4.141e-06 | -0.26% | 1.24x |
| 7 | SOL/USD | 83.653 | 60.12 | +0.12% | 0.54x |
| 8 | PUMP/USD | 80.443 | 0.002915 | +0.24% | 0.43x |
| 9 | XDG/USD | 77.712 | 0.0499807 | +0.28% | 0.22x |
| 10 | SUI/USD | 76.937 | 0.6098 | +0.43% | 0.34x |
| 11 | ETH/USD | 75.271 | 1558.53 | +0.22% | 0.79x |
| 12 | LINK/USD | 57.337 | 7.89359 | +0.19% | 9.47x |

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

- Persisted scans: 4723; predictions: 46540; observations: 2853957.
- Matured sampled outcomes across 1/6/24/48h: 137122; gap abstentions: 45038. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50548036703 · **Generation:** 4723 · **Legacy run:** 50548036703
**Main quote time:** 2026-12-19T22:39:15.812017+00:00 · **Legacy report time:** 2026-12-19T22:39:45.838475+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 379.11 | 97.29 | +0.08% | 1.07x | STRONG 84/100 | HIGH 62/100 | Watch |
| 2 | TAO/USD | 179.0044 | 93.59 | +0.30% | 0.53x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | LTC/USD ⭐ | 43.94 | 91.62 | +0.07% | 1.12x | STRONG 81/100 | HIGH 62/100 | Watch |
| 4 | NIGHT/USD | 0.03871 | 86.27 | +0.00% | 0.81x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 5 | ENA/USD | 0.1346 | 84.84 | +0.36% | 0.05x | MODERATE 67/100 | VERY_HIGH 76/100 | Watch |
| 6 | PEPE/USD | 4.141e-06 | 84.83 | -0.26% | 1.24x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 7 | SOL/USD | 60.12 | 79.66 | +0.12% | 0.54x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | PUMP/USD | 0.002915 | 75.94 | +0.24% | 0.43x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1558.53 | 74.31 | +0.22% | 0.79x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD | 7.89359 | 73.30 | +0.19% | 9.47x | STRONG 82/100 | HIGH 55/100 | Watch |
| 11 | SUI/USD | 0.6098 | 72.46 | +0.43% | 0.34x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0499807 | 71.37 | +0.28% | 0.22x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 379.11 | 99.98 | +0.08% | 1.07x | 11471 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD ⭐ | 43.94 | 96.15 | +0.07% | 1.12x | 16699 | STRONG 83/100 | HIGH 62/100 | Watch |
| 3 | UNI/USD | 4.5527 | 87.84 | +0.63% | 1.90x | 6997 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
