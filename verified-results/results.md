# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T02:11:44.255613+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48916901456
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4e71f23162c5b7ad379440176bd37af288316c96 (atomic ledger/results publication)
**Ledger generation:** 3855 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1456.01 | 63.809 | 58.449 | +0.50% | +0.04% | 1.51x | 0.1 | 2026-12-12T02:11:35.969310+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XRP/USD | 0.7774 | 63.267 | 57.929 | +0.43% | +0.06% | 1.50x | 0.1 | 2026-12-12T02:11:35.969310+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 57.51 | 61.401 | 56.819 | +0.38% | -0.05% | 1.48x | 1.7 | 2026-12-12T02:11:35.969310+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 47425.1 | 60.460 | 62.334 | +1.05% | +0.11% | 0.76x | 0.0 | 2026-12-12T02:11:35.969310+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZEC/USD | 721.42 | 50.982 | 59.305 | +0.62% | -0.04% | 0.19x | 0.1 | 2026-12-12T02:11:35.969310+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XDG/USD | 0.0474882 | 46.440 | 51.400 | +0.44% | -0.05% | 0.53x | 0.3 | 2026-12-12T02:11:35.969310+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | SYRUP/USD | 0.06984 | 45.749 | 48.179 | +4.05% | +0.78% | 0.37x | 22.9 | 2026-12-12T02:11:35.969310+00:00 | Not calibrated | WEAK 43/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | AVAX/USD | 5.728 | 45.563 | 40.381 | +0.85% | -0.05% | 1.54x | 3.5 | 2026-12-12T02:11:35.969310+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 9 | TRX/USD | 0.2686 | 41.634 | 44.924 | +0.35% | -0.00% | 0.67x | 0.7 | 2026-12-12T02:11:35.969310+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.0979 | 37.965 | 48.089 | +1.66% | -0.31% | 0.14x | 10.2 | 2026-12-12T02:11:35.969310+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 62.334 | 47425.1 | +0.11% | 0.76x |
| 2 | ZEC/USD | 59.305 | 721.42 | -0.04% | 0.19x |
| 3 | ETH/USD | 58.449 | 1456.01 | +0.04% | 1.51x |
| 4 | XRP/USD | 57.929 | 0.7774 | +0.06% | 1.50x |
| 5 | SOL/USD | 56.819 | 57.51 | -0.05% | 1.48x |
| 6 | XDG/USD | 51.400 | 0.0474882 | -0.05% | 0.53x |
| 7 | SYRUP/USD | 48.179 | 0.06984 | +0.78% | 0.37x |
| 8 | ENA/USD | 48.089 | 0.0979 | -0.31% | 0.14x |
| 9 | TRX/USD | 44.924 | 0.2686 | -0.00% | 0.67x |
| 10 | AVAX/USD | 40.381 | 5.728 | -0.05% | 1.54x |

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

- Persisted scans: 3855; predictions: 36498; observations: 2333140.
- Matured sampled outcomes across 1/6/24/48h: 105162; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 765 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48916901456 · **Generation:** 3855 · **Legacy run:** 48916901456
**Main quote time:** 2026-12-12T02:11:44.255613+00:00 · **Legacy report time:** 2026-12-12T02:12:28.735319+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1456.01 | 63.81 | +0.04% | 1.51x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.7774 | 63.27 | +0.06% | 1.50x | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 57.51 | 61.40 | -0.05% | 1.48x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 47425.1 | 60.46 | +0.11% | 0.76x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD | 721.42 | 50.98 | -0.04% | 0.19x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XDG/USD | 0.0474882 | 46.44 | -0.05% | 0.53x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | SYRUP/USD | 0.06984 | 45.75 | +0.78% | 0.37x | WEAK 43/100 | EXTREME 94/100 | Do nothing |
| 8 | AVAX/USD | 5.728 | 45.56 | -0.05% | 1.54x | WEAK 43/100 | HIGH 66/100 | Watch |
| 9 | TRX/USD | 0.2686 | 41.63 | -0.00% | 0.67x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ENA/USD | 0.0979 | 37.96 | -0.31% | 0.14x | WEAK 19/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.7773 | 58.92 | +0.06% | 1.50x | 26123 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
