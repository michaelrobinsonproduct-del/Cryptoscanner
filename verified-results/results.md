# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T21:13:40.418700+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48874591856
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c8a6e8015430787831347492a1d413e608165da1 (atomic ledger/results publication)
**Ledger generation:** 3832 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.82 | 94.956 | 97.422 | +7.74% | +0.41% | 0.55x | 5.2 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XLM/USD | 0.124135 | 93.771 | 91.788 | +5.83% | +0.67% | 0.86x | 4.7 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10135 | 81.753 | 85.280 | +4.96% | +1.13% | 0.08x | 8.9 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SENT/USD | 0.025878 | 75.412 | 73.178 | +11.49% | +1.42% | 0.51x | 5.8 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1174 | 68.809 | 71.824 | +11.17% | -0.26% | 0.83x | 8.5 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | BCH/USD | 190.55 | 65.951 | 67.504 | +4.85% | +0.96% | 0.37x | 7.3 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | GRASS/USD | 0.3254 | 63.433 | 74.957 | +7.07% | -0.37% | 0.03x | 18.3 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5767 | 61.105 | 61.246 | +1.14% | +0.10% | 0.93x | 3.5 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0471502 | 58.790 | 54.280 | +0.54% | +0.27% | 1.31x | 0.1 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 10 | BNB/USD | 444.3 | 58.583 | 42.194 | +0.90% | +0.28% | 3.39x | 1.6 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XAUT/USD | 3701.9 | 57.226 | 41.779 | +1.23% | +0.09% | 2.86x | 0.3 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 12 | PAXG/USD | 3701.45 | 56.086 | 51.415 | +1.45% | +0.11% | 1.41x | 0.2 | 2026-12-11T21:13:31.418940+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.422 | 38.82 | +0.41% | 0.55x |
| 2 | XLM/USD | 91.788 | 0.124135 | +0.67% | 0.86x |
| 3 | ALGO/USD | 85.280 | 0.10135 | +1.13% | 0.08x |
| 4 | GRASS/USD | 74.957 | 0.3254 | -0.37% | 0.03x |
| 5 | SENT/USD | 73.178 | 0.025878 | +1.42% | 0.51x |
| 6 | PONS/USD | 71.824 | 0.1174 | -0.26% | 0.83x |
| 7 | BCH/USD | 67.504 | 190.55 | +0.96% | 0.37x |
| 8 | SUI/USD | 61.246 | 0.5767 | +0.10% | 0.93x |
| 9 | XDG/USD | 54.280 | 0.0471502 | +0.27% | 1.31x |
| 10 | PAXG/USD | 51.415 | 3701.45 | +0.11% | 1.41x |
| 11 | BNB/USD | 42.194 | 444.3 | +0.28% | 3.39x |
| 12 | XAUT/USD | 41.779 | 3701.9 | +0.09% | 2.86x |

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

- Persisted scans: 3832; predictions: 36235; observations: 2319326.
- Matured sampled outcomes across 1/6/24/48h: 104140; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 740 (sampled only; not a success-rate estimate).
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

**Writer:** 48874591856 · **Generation:** 3832 · **Legacy run:** 48874591856
**Main quote time:** 2026-12-11T21:13:40.418700+00:00 · **Legacy report time:** 2026-12-11T21:14:31.013570+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.82 | 94.96 | +0.41% | 0.55x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | XLM/USD | 0.124135 | 93.77 | +0.67% | 0.86x | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD | 0.10135 | 81.75 | +1.13% | 0.08x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 4 | SENT/USD | 0.025878 | 75.41 | +1.42% | 0.51x | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |
| 5 | PONS/USD | 0.1174 | 68.81 | -0.26% | 0.83x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 6 | BCH/USD | 190.55 | 65.95 | +0.96% | 0.37x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 7 | GRASS/USD | 0.3254 | 63.43 | -0.37% | 0.03x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | SUI/USD | 0.5767 | 61.10 | +0.10% | 0.93x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 9 | XDG/USD | 0.0471502 | 58.79 | +0.27% | 1.31x | STRONG 74/100 | HIGH 55/100 | Watch |
| 10 | BNB/USD | 444.3 | 58.58 | +0.28% | 3.39x | STRONG 84/100 | HIGH 55/100 | Watch |
| 11 | XAUT/USD | 3701.9 | 57.23 | +0.09% | 2.86x | STRONG 74/100 | HIGH 60/100 | Watch |
| 12 | PAXG/USD | 3701.45 | 56.09 | +0.11% | 1.41x | MODERATE 63/100 | HIGH 55/100 | Watch |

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
