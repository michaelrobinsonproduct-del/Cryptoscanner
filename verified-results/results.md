# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T06:41:32.287701+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50241081778
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7af810194d874ee0d8addd808308d54872b16722 (atomic ledger/results publication)
**Ledger generation:** 4564 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.57762 | 78.122 | 64.143 | +1.72% | -0.20% | 4.54x | 5.8 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.263 | 77.329 | 63.651 | +1.49% | -0.19% | 2.46x | 3.5 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | MON/USD | 0.00834 | 72.228 | 70.117 | +4.64% | +0.36% | 1.03x | 23.9 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | TAO/USD | 159.8782 | 68.755 | 55.666 | +0.48% | -0.38% | 5.13x | 5.4 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03516 | 53.087 | 48.320 | +0.46% | +0.00% | 1.48x | 2.8 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 63.3 | 52.934 | 62.267 | +1.26% | -0.06% | 0.10x | 3.2 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ALGO/USD | 0.10255 | 52.422 | 55.434 | +0.48% | +0.03% | 0.68x | 5.9 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5615 | 51.747 | 58.499 | +0.63% | -0.18% | 0.41x | 1.8 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ICP/USD | 1.451 | 51.483 | 37.513 | +0.62% | -0.21% | 3.70x | 6.9 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 10 | CC/USD | 0.07405 | 50.938 | 47.132 | +1.18% | +0.04% | 1.36x | 1.4 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 11 | WLD/USD | 0.2267 | 49.723 | 54.533 | +2.44% | -0.22% | 0.63x | 13.3 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | ENA/USD | 0.1159 | 41.986 | 48.789 | +0.35% | -0.09% | 0.36x | 17.3 | 2026-12-18T06:41:25.531862+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 70.117 | 0.00834 | +0.36% | 1.03x |
| 2 | LINK/USD | 64.143 | 7.57762 | -0.20% | 4.54x |
| 3 | NEAR/USD | 63.651 | 2.263 | -0.19% | 2.46x |
| 4 | HYPE/USD | 62.267 | 63.3 | -0.06% | 0.10x |
| 5 | SUI/USD | 58.499 | 0.5615 | -0.18% | 0.41x |
| 6 | TAO/USD | 55.666 | 159.8782 | -0.38% | 5.13x |
| 7 | ALGO/USD | 55.434 | 0.10255 | +0.03% | 0.68x |
| 8 | WLD/USD | 54.533 | 0.2267 | -0.22% | 0.63x |
| 9 | ENA/USD | 48.789 | 0.1159 | -0.09% | 0.36x |
| 10 | NIGHT/USD | 48.320 | 0.03516 | +0.00% | 1.48x |
| 11 | CC/USD | 47.132 | 0.07405 | +0.04% | 1.36x |
| 12 | ICP/USD | 37.513 | 1.451 | -0.21% | 3.70x |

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

- Persisted scans: 4564; predictions: 44637; observations: 2758335.
- Matured sampled outcomes across 1/6/24/48h: 133306; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50241081778 · **Generation:** 4564 · **Legacy run:** 50241081778
**Main quote time:** 2026-12-18T06:41:32.287701+00:00 · **Legacy report time:** 2026-12-18T06:42:03.973717+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 7.57762 | 78.12 | -0.20% | 4.54x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.263 | 77.33 | -0.19% | 2.46x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | MON/USD ⭐ | 0.00834 | 72.23 | +0.36% | 1.03x | STRONG 71/100 | VERY_HIGH 74/100 | Watch |
| 4 | TAO/USD | 159.8782 | 68.75 | -0.38% | 5.13x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD | 0.03516 | 53.09 | +0.00% | 1.48x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 63.3 | 52.93 | -0.06% | 0.10x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ALGO/USD | 0.10255 | 52.42 | +0.03% | 0.68x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.5615 | 51.75 | -0.18% | 0.41x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ICP/USD | 1.451 | 51.48 | -0.21% | 3.70x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 10 | CC/USD | 0.07405 | 50.94 | +0.04% | 1.36x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 11 | WLD/USD | 0.2267 | 49.72 | -0.22% | 0.63x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | ENA/USD | 0.1159 | 41.99 | -0.09% | 0.36x | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00837 | 83.00 | +0.36% | 1.03x | 9765 | STRONG 71/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
