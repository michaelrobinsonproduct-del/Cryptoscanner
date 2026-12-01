# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T22:23:11.633182+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46758499778
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** b34738c773730cf399910675ed2c9fed20120af3 (atomic ledger/results publication)
**Ledger generation:** 2645 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8342 | 89.510 | 96.344 | +11.87% | -0.62% | 0.63x | 6.0 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | WLFI/USD | 0.01458 | 82.387 | 75.405 | +11.47% | -1.15% | 2.28x | 13.7 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 3 | XTEN/USD | 0.142 | 72.572 | 68.075 | +6.85% | +2.23% | 0.33x | 42.4 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 92/100 | Do nothing | WATCH |
| 4 | CAP/USD | 0.095619 | 71.694 | 74.612 | +6.38% | -1.04% | 1.23x | 6.0 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 5 | NEAR/USD | 3.2208 | 71.537 | 73.430 | +2.65% | +0.11% | 0.76x | 0.3 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 6 | BILL/USD | 0.00452 | 64.865 | 66.004 | +9.60% | -1.61% | 1.69x | 20.0 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 7 | XRP/USD | 0.95271 | 62.891 | 62.989 | +1.15% | -0.04% | 1.01x | 0.1 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XBT/USD | 60163.5 | 56.481 | 62.346 | +1.05% | +0.02% | 0.41x | 0.0 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1674.08 | 56.280 | 59.431 | +0.64% | +0.02% | 0.67x | 0.1 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 72.93 | 55.246 | 58.563 | +0.61% | +0.04% | 0.65x | 1.4 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6753 | 51.168 | 60.640 | +0.91% | -0.18% | 0.14x | 1.5 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.124621 | 49.661 | 52.789 | +0.41% | -0.22% | 0.80x | 2.5 | 2026-12-01T22:23:02.858806+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 96.344 | 0.8342 | -0.62% | 0.63x |
| 2 | WLFI/USD | 75.405 | 0.01458 | -1.15% | 2.28x |
| 3 | CAP/USD | 74.612 | 0.095619 | -1.04% | 1.23x |
| 4 | NEAR/USD | 73.430 | 3.2208 | +0.11% | 0.76x |
| 5 | XTEN/USD | 68.075 | 0.142 | +2.23% | 0.33x |
| 6 | BILL/USD | 66.004 | 0.00452 | -1.61% | 1.69x |
| 7 | XRP/USD | 62.989 | 0.95271 | -0.04% | 1.01x |
| 8 | XBT/USD | 62.346 | 60163.5 | +0.02% | 0.41x |
| 9 | SUI/USD | 60.640 | 0.6753 | -0.18% | 0.14x |
| 10 | ETH/USD | 59.431 | 1674.08 | +0.02% | 0.67x |
| 11 | SOL/USD | 58.563 | 72.93 | +0.04% | 0.65x |
| 12 | XLM/USD | 52.789 | 0.124621 | -0.22% | 0.80x |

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

- Persisted scans: 2645; predictions: 23936; observations: 1603431.
- Matured sampled outcomes across 1/6/24/48h: 64204; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 255 (sampled only; not a success-rate estimate).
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

**Writer:** 46758499778 · **Generation:** 2645 · **Legacy run:** 46758499778
**Main quote time:** 2026-12-01T22:23:11.633182+00:00 · **Legacy report time:** 2026-12-01T22:24:25.009409+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.8342 | 89.51 | -0.62% | 0.63x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 2 | WLFI/USD | 0.01458 | 82.39 | -1.15% | 2.28x | MODERATE 66/100 | VERY_HIGH 71/100 | Watch |
| 3 | XTEN/USD | 0.142 | 72.57 | +2.23% | 0.33x | MODERATE 51/100 | EXTREME 92/100 | Do nothing |
| 4 | CAP/USD | 0.095619 | 71.69 | -1.04% | 1.23x | MODERATE 46/100 | VERY_HIGH 77/100 | Watch |
| 5 | NEAR/USD | 3.2208 | 71.54 | +0.11% | 0.76x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 6 | BILL/USD | 0.00452 | 64.86 | -1.61% | 1.69x | MODERATE 47/100 | VERY_HIGH 83/100 | Do nothing |
| 7 | XRP/USD | 0.95271 | 62.89 | -0.04% | 1.01x | WEAK 41/100 | HIGH 68/100 | Watch |
| 8 | XBT/USD | 60163.5 | 56.48 | +0.02% | 0.41x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1674.08 | 56.28 | +0.02% | 0.67x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 72.93 | 55.25 | +0.04% | 0.65x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.6753 | 51.17 | -0.18% | 0.14x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XLM/USD | 0.124621 | 49.66 | -0.22% | 0.80x | WEAK 30/100 | HIGH 68/100 | Do nothing |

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
