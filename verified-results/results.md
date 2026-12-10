# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T04:54:34.295639+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48474863997
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2d86259c26c3427db32599f9d5fdb81de4d167a1 (atomic ledger/results publication)
**Ledger generation:** 3633 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 151.8679 | 65.733 | 61.254 | +1.16% | +0.29% | 1.30x | 3.7 | 2026-12-10T04:54:27.482781+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 25.417 | 62.477 | 61.433 | +2.26% | +0.31% | 0.95x | 10.6 | 2026-12-10T04:54:27.482781+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TRUST/USD | 0.08117 | 61.712 | 70.089 | +5.55% | -0.07% | 0.20x | 23.3 | 2026-12-10T04:54:27.482781+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | DOT/USD | 0.5459 | 55.968 | 50.878 | +1.37% | +0.40% | 1.31x | 7.3 | 2026-12-10T04:54:27.482781+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XMR/USD | 360.64 | 51.575 | 56.531 | +0.95% | -0.34% | 0.68x | 10.3 | 2026-12-10T04:54:27.482781+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | FET/USD | 0.0888 | 45.649 | 50.494 | +2.19% | +0.45% | 0.29x | 22.6 | 2026-12-10T04:54:27.482781+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | SHIB/USD | 3.315e-06 | 44.417 | 29.417 | +0.30% | +0.00% | 2.56x | 9.1 | 2026-12-10T04:54:27.482781+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ZAMA/USD | 0.04148 | 38.154 | 40.234 | +2.04% | -0.41% | 1.00x | 9.6 | 2026-12-10T04:54:27.482781+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | TRUMP/USD | 0.773 | 37.949 | 35.593 | +0.85% | +0.65% | 0.91x | 9.1 | 2026-12-10T04:54:27.482781+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 10 | CC/USD | 0.07052 | 31.151 | 35.666 | +0.50% | +0.09% | 0.51x | 5.7 | 2026-12-10T04:54:27.482781+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | XPL/USD | 0.02484 | 30.947 | 37.202 | +1.10% | +0.28% | 0.23x | 12.1 | 2026-12-10T04:54:27.482781+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 70.089 | 0.08117 | -0.07% | 0.20x |
| 2 | VVV/USD | 61.433 | 25.417 | +0.31% | 0.95x |
| 3 | TAO/USD | 61.254 | 151.8679 | +0.29% | 1.30x |
| 4 | XMR/USD | 56.531 | 360.64 | -0.34% | 0.68x |
| 5 | DOT/USD | 50.878 | 0.5459 | +0.40% | 1.31x |
| 6 | FET/USD | 50.494 | 0.0888 | +0.45% | 0.29x |
| 7 | ZAMA/USD | 40.234 | 0.04148 | -0.41% | 1.00x |
| 8 | XPL/USD | 37.202 | 0.02484 | +0.28% | 0.23x |
| 9 | CC/USD | 35.666 | 0.07052 | +0.09% | 0.51x |
| 10 | TRUMP/USD | 35.593 | 0.773 | +0.65% | 0.91x |
| 11 | SHIB/USD | 29.417 | 3.315e-06 | +0.00% | 2.56x |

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

- Persisted scans: 3633; predictions: 34162; observations: 2201100.
- Matured sampled outcomes across 1/6/24/48h: 96196; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 645 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48474863997 · **Generation:** 3633 · **Legacy run:** 48474863997
**Main quote time:** 2026-12-10T04:54:34.295639+00:00 · **Legacy report time:** 2026-12-10T04:55:12.416617+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 151.8679 | 65.73 | +0.29% | 1.30x | STRONG 78/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD | 25.417 | 62.48 | +0.31% | 0.95x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 3 | TRUST/USD | 0.08117 | 61.71 | -0.07% | 0.20x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 4 | DOT/USD | 0.5459 | 55.97 | +0.40% | 1.31x | STRONG 73/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD | 360.64 | 51.58 | -0.34% | 0.68x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | FET/USD | 0.0888 | 45.65 | +0.45% | 0.29x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 7 | SHIB/USD | 3.315e-06 | 44.42 | +0.00% | 2.56x | MODERATE 67/100 | HIGH 60/100 | Watch |
| 8 | ZAMA/USD | 0.04148 | 38.15 | -0.41% | 1.00x | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | TRUMP/USD | 0.773 | 37.95 | +0.65% | 0.91x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 10 | CC/USD | 0.07052 | 31.15 | +0.09% | 0.51x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 11 | XPL/USD | 0.02484 | 30.95 | +0.28% | 0.23x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.8157 | 52.83 | +0.18% | 1.12x | 37128 | MODERATE 51/100 | HIGH 62/100 | Watch |
| 2 | HBAR/USD | 0.04893 | 42.56 | +0.35% | 1.09x | 6732 | MODERATE 56/100 | HIGH 62/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
