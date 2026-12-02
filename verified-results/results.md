# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T02:03:09.055136+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46791588026
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 0f4c23f7d2bafd8437249e1a6ef6fe77bcae7ff8 (atomic ledger/results publication)
**Ledger generation:** 2667 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLFI/USD | 0.01518 | 77.834 | 72.680 | +6.68% | +0.87% | 1.08x | 19.7 | 2026-12-02T02:03:03.090797+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ZEUS/USD | 0.00544 | 65.249 | 70.781 | +7.94% | +0.00% | 0.45x | 18.3 | 2026-12-02T02:03:03.090797+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.83 | 55.834 | 59.837 | +0.78% | +0.13% | 0.53x | 1.2 | 2026-12-02T02:03:03.090797+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XMR/USD | 390.81 | 49.999 | 55.663 | +0.68% | +0.03% | 0.42x | 8.2 | 2026-12-02T02:03:03.090797+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TRX/USD | 0.289817 | 47.920 | 48.309 | +0.53% | -0.03% | 0.97x | 0.0 | 2026-12-02T02:03:03.090797+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | DRV/USD | 0.41999 | 37.688 | 38.054 | +0.63% | -0.07% | 1.00x | 12.6 | 2026-12-02T02:03:03.090797+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 7 | PIEVERSE/USD | 2.9048 | 36.618 | 41.034 | +2.34% | +0.77% | 0.18x | 22.1 | 2026-12-02T02:03:03.090797+00:00 | Not calibrated | WEAK 38/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | SYRUP/USD | 0.07471 | 29.251 | 29.281 | +0.38% | +0.39% | 0.80x | 10.7 | 2026-12-02T02:03:03.090797+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | CSPR/USD | 0.0017263 | 20.614 | 34.309 | +1.86% | -2.53% | 0.89x | 19.2 | 2026-12-02T02:03:03.090797+00:00 | Not calibrated | WEAK 10/100 | EXTREME 90/100 | Do nothing | WATCH |
| 10 | AKE/USD | 0.00093482 | 17.086 | 16.799 | +0.37% | +0.54% | 0.76x | 41.3 | 2026-12-02T02:03:03.090797+00:00 | Not calibrated | WEAK 24/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLFI/USD | 72.680 | 0.01518 | +0.87% | 1.08x |
| 2 | ZEUS/USD | 70.781 | 0.00544 | +0.00% | 0.45x |
| 3 | TRUMP/USD | 59.837 | 0.83 | +0.13% | 0.53x |
| 4 | XMR/USD | 55.663 | 390.81 | +0.03% | 0.42x |
| 5 | TRX/USD | 48.309 | 0.289817 | -0.03% | 0.97x |
| 6 | PIEVERSE/USD | 41.034 | 2.9048 | +0.77% | 0.18x |
| 7 | DRV/USD | 38.054 | 0.41999 | -0.07% | 1.00x |
| 8 | CSPR/USD | 34.309 | 0.0017263 | -2.53% | 0.89x |
| 9 | SYRUP/USD | 29.281 | 0.07471 | +0.39% | 0.80x |
| 10 | AKE/USD | 16.799 | 0.00093482 | +0.54% | 0.76x |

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

- Persisted scans: 2667; predictions: 24150; observations: 1616873.
- Matured sampled outcomes across 1/6/24/48h: 65127; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 262 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46791588026 · **Generation:** 2667 · **Legacy run:** 46791588026
**Main quote time:** 2026-12-02T02:03:09.055136+00:00 · **Legacy report time:** 2026-12-02T02:04:15.784471+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD ⭐ | 0.01518 | 77.83 | +0.87% | 1.08x | STRONG 79/100 | HIGH 68/100 | Watch |
| 2 | ZEUS/USD | 0.00544 | 65.25 | +0.00% | 0.45x | MODERATE 48/100 | VERY_HIGH 81/100 | Watch |
| 3 | TRUMP/USD | 0.83 | 55.83 | +0.13% | 0.53x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 4 | XMR/USD | 390.81 | 50.00 | +0.03% | 0.42x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 5 | TRX/USD | 0.289817 | 47.92 | -0.03% | 0.97x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 6 | DRV/USD | 0.41999 | 37.69 | -0.07% | 1.00x | WEAK 19/100 | VERY_HIGH 74/100 | Do nothing |
| 7 | PIEVERSE/USD | 2.9048 | 36.62 | +0.77% | 0.18x | WEAK 38/100 | EXTREME 87/100 | Do nothing |
| 8 | SYRUP/USD | 0.07471 | 29.25 | +0.39% | 0.80x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 9 | CSPR/USD | 0.0017263 | 20.61 | -2.53% | 0.89x | WEAK 10/100 | EXTREME 90/100 | Do nothing |
| 10 | AKE/USD | 0.00093482 | 17.09 | +0.54% | 0.76x | WEAK 24/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD ⭐ | 0.01516 | 77.46 | +0.87% | 1.08x | 8843 | STRONG 79/100 | HIGH 68/100 | Watch |

**Same-run overlap:** WLFI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
