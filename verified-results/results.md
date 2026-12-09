# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T06:13:37.784511+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48241513159
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4110f4654e71b336d3df971eb373203d17947b44 (atomic ledger/results publication)
**Ledger generation:** 3507 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1166 | 79.569 | 71.875 | +7.86% | +2.30% | 0.62x | 8.6 | 2026-12-09T06:13:31.078961+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.07381 | 78.151 | 72.465 | +4.92% | +1.77% | 0.69x | 12.2 | 2026-12-09T06:13:31.078961+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | APE/USD | 0.04411 | 76.383 | 69.877 | +9.54% | +1.61% | 0.85x | 15.9 | 2026-12-09T06:13:31.078961+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | XMR/USD | 349.32 | 72.105 | 56.590 | +0.72% | +0.73% | 2.19x | 6.9 | 2026-12-09T06:13:31.078961+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 47545.1 | 55.923 | 58.709 | +0.53% | -0.03% | 0.74x | 0.0 | 2026-12-09T06:13:31.078961+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | W/USD | 0.007152 | 33.292 | 34.536 | +1.53% | +0.04% | 0.85x | 14.0 | 2026-12-09T06:13:31.078961+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | WBT/USD | 49.1 | 16.058 | 11.702 | +0.33% | +0.14% | 1.36x | 45.0 | 2026-12-09T06:13:31.078961+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 72.465 | 0.07381 | +1.77% | 0.69x |
| 2 | PONS/USD | 71.875 | 0.1166 | +2.30% | 0.62x |
| 3 | APE/USD | 69.877 | 0.04411 | +1.61% | 0.85x |
| 4 | XBT/USD | 58.709 | 47545.1 | -0.03% | 0.74x |
| 5 | XMR/USD | 56.590 | 349.32 | +0.73% | 2.19x |
| 6 | W/USD | 34.536 | 0.007152 | +0.04% | 0.85x |
| 7 | WBT/USD | 11.702 | 49.1 | +0.14% | 1.36x |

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

- Persisted scans: 3507; predictions: 32848; observations: 2125859.
- Matured sampled outcomes across 1/6/24/48h: 92876; gap abstentions: 35545. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48241513159 · **Generation:** 3507 · **Legacy run:** 48241513159
**Main quote time:** 2026-12-09T06:13:37.784511+00:00 · **Legacy report time:** 2026-12-09T06:14:06.523298+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD | 0.1166 | 79.57 | +2.30% | 0.62x | STRONG 70/100 | VERY_HIGH 82/100 | Watch |
| 2 | TRUST/USD | 0.07381 | 78.15 | +1.77% | 0.69x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 3 | APE/USD | 0.04411 | 76.38 | +1.61% | 0.85x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 4 | XMR/USD ⭐ | 349.32 | 72.10 | +0.73% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD | 47545.1 | 55.92 | -0.03% | 0.74x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | W/USD | 0.007152 | 33.29 | +0.04% | 0.85x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | WBT/USD | 49.1 | 16.06 | +0.14% | 1.36x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 349.48 | 53.10 | +0.73% | 2.19x | 11168 | STRONG 82/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
