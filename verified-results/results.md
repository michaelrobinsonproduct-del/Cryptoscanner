# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T08:36:27.653519+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49244621796
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fe7ba47ac36257eb0a0c850085b9cf4bde1b3107 (atomic ledger/results publication)
**Ledger generation:** 4087 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00744 | 66.955 | 69.623 | +10.06% | -0.13% | 0.80x | 26.9 | 2026-12-14T08:36:18.832194+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 2 | ETH/USD | 1473.42 | 63.710 | 57.005 | +0.29% | -0.70% | 2.02x | 0.1 | 2026-12-14T08:36:18.832194+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09542 | 51.791 | 55.138 | +2.66% | +0.62% | 0.35x | 8.4 | 2026-12-14T08:36:18.832194+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XDC/USD | 0.02466 | 42.019 | 46.807 | +3.05% | -0.56% | 0.80x | 12.2 | 2026-12-14T08:36:18.832194+00:00 | Not calibrated | WEAK 21/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | TRX/USD | 0.277789 | 39.272 | 37.583 | +0.58% | +0.01% | 1.16x | 1.3 | 2026-12-14T08:36:18.832194+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 6 | TIA/USD | 0.2395 | 38.847 | 42.605 | +1.78% | -0.58% | 0.91x | 4.2 | 2026-12-14T08:36:18.832194+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | HBAR/USD | 0.04789 | 34.974 | 40.485 | +1.44% | -0.06% | 0.48x | 4.2 | 2026-12-14T08:36:18.832194+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | DGAI/USD | 0.85124 | 32.041 | 36.615 | +0.33% | -0.62% | 0.85x | 19.5 | 2026-12-14T08:36:18.832194+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | LINK/USD | 7.23511 | 26.541 | 38.009 | +0.38% | -0.71% | 0.21x | 5.5 | 2026-12-14T08:36:18.832194+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 69.623 | 0.00744 | -0.13% | 0.80x |
| 2 | ETH/USD | 57.005 | 1473.42 | -0.70% | 2.02x |
| 3 | ALGO/USD | 55.138 | 0.09542 | +0.62% | 0.35x |
| 4 | XDC/USD | 46.807 | 0.02466 | -0.56% | 0.80x |
| 5 | TIA/USD | 42.605 | 0.2395 | -0.58% | 0.91x |
| 6 | HBAR/USD | 40.485 | 0.04789 | -0.06% | 0.48x |
| 7 | LINK/USD | 38.009 | 7.23511 | -0.71% | 0.21x |
| 8 | TRX/USD | 37.583 | 0.277789 | +0.01% | 1.16x |
| 9 | DGAI/USD | 36.615 | 0.85124 | -0.62% | 0.85x |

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

- Persisted scans: 4087; predictions: 39238; observations: 2472730.
- Matured sampled outcomes across 1/6/24/48h: 116322; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49244621796 · **Generation:** 4087 · **Legacy run:** 49244621796
**Main quote time:** 2026-12-14T08:36:27.653519+00:00 · **Legacy report time:** 2026-12-14T08:37:23.110903+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00744 | 66.96 | -0.13% | 0.80x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |
| 2 | ETH/USD | 1473.42 | 63.71 | -0.70% | 2.02x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.09542 | 51.79 | +0.62% | 0.35x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 4 | XDC/USD | 0.02466 | 42.02 | -0.56% | 0.80x | WEAK 21/100 | EXTREME 86/100 | Do nothing |
| 5 | TRX/USD | 0.277789 | 39.27 | +0.01% | 1.16x | MODERATE 45/100 | HIGH 67/100 | Watch |
| 6 | TIA/USD | 0.2395 | 38.85 | -0.58% | 0.91x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | HBAR/USD | 0.04789 | 34.97 | -0.06% | 0.48x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | DGAI/USD | 0.85124 | 32.04 | -0.62% | 0.85x | WEAK 16/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | LINK/USD | 7.23511 | 26.54 | -0.71% | 0.21x | WEAK 18/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
