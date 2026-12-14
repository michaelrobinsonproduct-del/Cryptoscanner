# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T15:42:19.215675+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49324511261
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 84d3439990932802d84b32ab3b5cc3030afcbf93 (atomic ledger/results publication)
**Ledger generation:** 4127 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 158.1972 | 92.304 | 95.638 | +6.69% | -0.78% | 1.06x | 8.7 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 2 | MON/USD | 0.00752 | 76.760 | 78.404 | +11.24% | +0.81% | 0.43x | 13.3 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SOL/USD | 57.88 | 69.769 | 59.621 | +0.78% | -0.12% | 2.08x | 1.7 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | OP/USD | 0.06336 | 65.635 | 49.477 | +3.01% | +0.83% | 2.20x | 4.7 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7919 | 63.946 | 68.579 | +8.08% | -1.19% | 1.13x | 21.5 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | WEAK 32/100 | EXTREME 89/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 62.44 | 53.911 | 64.676 | +1.61% | -0.75% | 0.30x | 3.2 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | PUMP/USD | 0.002478 | 51.147 | 49.786 | +2.52% | -0.24% | 1.26x | 4.0 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | WEAK 36/100 | HIGH 66/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5598 | 44.845 | 34.495 | +0.63% | -0.29% | 2.18x | 5.4 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2081 | 44.471 | 33.526 | +0.73% | -0.81% | 2.89x | 9.6 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 10 | LINK/USD | 7.22692 | 43.693 | 40.097 | +0.27% | -0.23% | 1.47x | 1.6 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TIA/USD | 0.2416 | 42.743 | 46.929 | +2.68% | -0.21% | 0.68x | 8.3 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.278705 | 41.065 | 42.378 | +0.91% | -0.09% | 0.91x | 0.8 | 2026-12-14T15:42:10.949375+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.638 | 158.1972 | -0.78% | 1.06x |
| 2 | MON/USD | 78.404 | 0.00752 | +0.81% | 0.43x |
| 3 | TRUMP/USD | 68.579 | 0.7919 | -1.19% | 1.13x |
| 4 | HYPE/USD | 64.676 | 62.44 | -0.75% | 0.30x |
| 5 | SOL/USD | 59.621 | 57.88 | -0.12% | 2.08x |
| 6 | PUMP/USD | 49.786 | 0.002478 | -0.24% | 1.26x |
| 7 | OP/USD | 49.477 | 0.06336 | +0.83% | 2.20x |
| 8 | TIA/USD | 46.929 | 0.2416 | -0.21% | 0.68x |
| 9 | TRX/USD | 42.378 | 0.278705 | -0.09% | 0.91x |
| 10 | LINK/USD | 40.097 | 7.22692 | -0.23% | 1.47x |
| 11 | DOT/USD | 34.495 | 0.5598 | -0.29% | 2.18x |
| 12 | WLD/USD | 33.526 | 0.2081 | -0.81% | 2.89x |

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

- Persisted scans: 4127; predictions: 39696; observations: 2496809.
- Matured sampled outcomes across 1/6/24/48h: 117806; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49324511261 · **Generation:** 4127 · **Legacy run:** 49324511261
**Main quote time:** 2026-12-14T15:42:19.215675+00:00 · **Legacy report time:** 2026-12-14T15:43:09.160609+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 158.1972 | 92.30 | -0.78% | 1.06x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 2 | MON/USD | 0.00752 | 76.76 | +0.81% | 0.43x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 3 | SOL/USD | 57.88 | 69.77 | -0.12% | 2.08x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | OP/USD | 0.06336 | 65.64 | +0.83% | 2.20x | STRONG 88/100 | HIGH 67/100 | Watch |
| 5 | TRUMP/USD | 0.7919 | 63.95 | -1.19% | 1.13x | WEAK 32/100 | EXTREME 89/100 | Do nothing |
| 6 | HYPE/USD | 62.44 | 53.91 | -0.75% | 0.30x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | PUMP/USD | 0.002478 | 51.15 | -0.24% | 1.26x | WEAK 36/100 | HIGH 66/100 | Watch |
| 8 | DOT/USD | 0.5598 | 44.84 | -0.29% | 2.18x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 9 | WLD/USD | 0.2081 | 44.47 | -0.81% | 2.89x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 10 | LINK/USD | 7.22692 | 43.69 | -0.23% | 1.47x | WEAK 42/100 | HIGH 61/100 | Watch |
| 11 | TIA/USD | 0.2416 | 42.74 | -0.21% | 0.68x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | TRX/USD | 0.278705 | 41.06 | -0.09% | 0.91x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |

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
