# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T14:31:27.551912+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51799270976
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7d9fb0ae8eb55068de44ad8af7ba249fe471b1e0 (atomic ledger/results publication)
**Ledger generation:** 5385 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.7101 | 85.828 | 84.836 | +7.88% | -0.13% | 1.17x | 7.3 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ETH/USD | 1586.8 | 80.126 | 66.807 | +1.69% | -0.34% | 2.91x | 0.1 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XRP/USD | 0.82261 | 79.386 | 64.964 | +1.50% | -0.12% | 4.83x | 1.1 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.08535 | 79.375 | 61.306 | +3.45% | +0.61% | 4.80x | 3.5 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SUI/USD | 0.5918 | 78.088 | 63.510 | +1.46% | -0.08% | 5.34x | 3.4 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03834 | 76.263 | 77.116 | +5.59% | +0.10% | 0.86x | 2.6 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 49657 | 72.168 | 61.736 | +0.96% | -0.39% | 2.24x | 0.0 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5735 | 68.296 | 53.992 | +2.59% | -0.14% | 34.78x | 1.7 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 9 | KAS/USD | 0.0248 | 57.873 | 42.672 | +1.43% | +0.04% | 3.94x | 4.0 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0505162 | 57.834 | 59.205 | +0.68% | -0.24% | 0.98x | 1.1 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | SOL/USD | 61.59 | 57.670 | 58.764 | +0.65% | -0.24% | 1.01x | 1.6 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 12 | TAO/USD | 169.8801 | 53.160 | 46.980 | +0.75% | -0.02% | 1.63x | 5.4 | 2026-12-25T14:31:18.702308+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 84.836 | 0.7101 | -0.13% | 1.17x |
| 2 | NIGHT/USD | 77.116 | 0.03834 | +0.10% | 0.86x |
| 3 | ETH/USD | 66.807 | 1586.8 | -0.34% | 2.91x |
| 4 | XRP/USD | 64.964 | 0.82261 | -0.12% | 4.83x |
| 5 | SUI/USD | 63.510 | 0.5918 | -0.08% | 5.34x |
| 6 | XBT/USD | 61.736 | 49657 | -0.39% | 2.24x |
| 7 | CC/USD | 61.306 | 0.08535 | +0.61% | 4.80x |
| 8 | XDG/USD | 59.205 | 0.0505162 | -0.24% | 0.98x |
| 9 | SOL/USD | 58.764 | 61.59 | -0.24% | 1.01x |
| 10 | DOT/USD | 53.992 | 0.5735 | -0.14% | 34.78x |
| 11 | TAO/USD | 46.980 | 169.8801 | -0.02% | 1.63x |
| 12 | KAS/USD | 42.672 | 0.0248 | +0.04% | 3.94x |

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

- Persisted scans: 5385; predictions: 52318; observations: 3251965.
- Matured sampled outcomes across 1/6/24/48h: 155776; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51799270976 · **Generation:** 5385 · **Legacy run:** 51799270976
**Main quote time:** 2026-12-25T14:31:27.551912+00:00 · **Legacy report time:** 2026-12-25T14:31:51.825749+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.7101 | 85.83 | -0.13% | 1.17x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 2 | ETH/USD | 1586.8 | 80.13 | -0.34% | 2.91x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | XRP/USD | 0.82261 | 79.39 | -0.12% | 4.83x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | CC/USD ⭐ | 0.08535 | 79.37 | +0.61% | 4.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD | 0.5918 | 78.09 | -0.08% | 5.34x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | NIGHT/USD | 0.03834 | 76.26 | +0.10% | 0.86x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 49657 | 72.17 | -0.39% | 2.24x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 8 | DOT/USD | 0.5735 | 68.30 | -0.14% | 34.78x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 9 | KAS/USD | 0.0248 | 57.87 | +0.04% | 3.94x | STRONG 74/100 | HIGH 60/100 | Watch |
| 10 | XDG/USD | 0.0505162 | 57.83 | -0.24% | 0.98x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | SOL/USD | 61.59 | 57.67 | -0.24% | 1.01x | WEAK 39/100 | HIGH 68/100 | Watch |
| 12 | TAO/USD | 169.8801 | 53.16 | -0.02% | 1.63x | MODERATE 47/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08525 | 89.82 | +0.61% | 4.80x | 8127 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
