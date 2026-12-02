# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T07:43:20.159030+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46834463081
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 00082697743b90266e2d4bc9fdc292a48cb9fdf4 (atomic ledger/results publication)
**Ledger generation:** 2701 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 393.79 | 74.265 | 60.432 | +1.45% | +0.19% | 2.29x | 9.4 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | MON/USD | 0.00925 | 69.724 | 80.242 | +7.31% | -0.54% | 0.22x | 10.8 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0594279 | 66.580 | 60.078 | +1.27% | +0.13% | 1.58x | 1.5 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 4 | QNT/USD | 149.48 | 60.064 | 64.064 | +4.24% | +1.08% | 0.06x | 6.7 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SPACE/USD | 0.006359 | 59.073 | 54.371 | +3.94% | +0.71% | 1.11x | 9.5 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | XBT/USD | 59884.7 | 57.023 | 57.907 | +0.42% | +0.07% | 0.88x | 0.0 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1668 | 55.668 | 57.645 | +0.38% | +0.07% | 0.77x | 0.1 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PEAQ/USD | 0.02402 | 54.335 | 47.886 | +2.74% | -0.08% | 1.69x | 4.2 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | XAUT/USD | 3603.2 | 51.982 | 36.941 | +0.39% | +0.01% | 7.04x | 0.6 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 10 | CAP/USD | 0.09583 | 48.668 | 45.976 | +2.21% | +1.04% | 0.75x | 4.8 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6691 | 47.409 | 53.838 | +0.27% | +0.25% | 0.23x | 3.0 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRX/USD | 0.290475 | 41.086 | 47.515 | +0.76% | +0.01% | 0.35x | 0.0 | 2026-12-02T07:43:11.495243+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 80.242 | 0.00925 | -0.54% | 0.22x |
| 2 | QNT/USD | 64.064 | 149.48 | +1.08% | 0.06x |
| 3 | XMR/USD | 60.432 | 393.79 | +0.19% | 2.29x |
| 4 | XDG/USD | 60.078 | 0.0594279 | +0.13% | 1.58x |
| 5 | XBT/USD | 57.907 | 59884.7 | +0.07% | 0.88x |
| 6 | ETH/USD | 57.645 | 1668 | +0.07% | 0.77x |
| 7 | SPACE/USD | 54.371 | 0.006359 | +0.71% | 1.11x |
| 8 | SUI/USD | 53.838 | 0.6691 | +0.25% | 0.23x |
| 9 | PEAQ/USD | 47.886 | 0.02402 | -0.08% | 1.69x |
| 10 | TRX/USD | 47.515 | 0.290475 | +0.01% | 0.35x |
| 11 | CAP/USD | 45.976 | 0.09583 | +1.04% | 0.75x |
| 12 | XAUT/USD | 36.941 | 3603.2 | +0.01% | 7.04x |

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

- Persisted scans: 2701; predictions: 24509; observations: 1637647.
- Matured sampled outcomes across 1/6/24/48h: 66617; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 289 (sampled only; not a success-rate estimate).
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

**Writer:** 46834463081 · **Generation:** 2701 · **Legacy run:** 46834463081
**Main quote time:** 2026-12-02T07:43:20.159030+00:00 · **Legacy report time:** 2026-12-02T07:44:34.237469+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 393.79 | 74.27 | +0.19% | 2.29x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | MON/USD | 0.00925 | 69.72 | -0.54% | 0.22x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0594279 | 66.58 | +0.13% | 1.58x | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | QNT/USD | 149.48 | 60.06 | +1.08% | 0.06x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | SPACE/USD ⭐ | 0.006359 | 59.07 | +0.71% | 1.11x | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 6 | XBT/USD | 59884.7 | 57.02 | +0.07% | 0.88x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1668 | 55.67 | +0.07% | 0.77x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 8 | PEAQ/USD | 0.02402 | 54.34 | -0.08% | 1.69x | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |
| 9 | XAUT/USD | 3603.2 | 51.98 | +0.01% | 7.04x | STRONG 71/100 | HIGH 60/100 | Watch |
| 10 | CAP/USD | 0.09583 | 48.67 | +1.04% | 0.75x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 11 | SUI/USD | 0.6691 | 47.41 | +0.25% | 0.23x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRX/USD | 0.290475 | 41.09 | +0.01% | 0.35x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0594938 | 69.50 | +0.13% | 1.58x | 6400 | STRONG 80/100 | HIGH 55/100 | Watch |
| 2 | SPACE/USD ⭐ | 0.006315 | 64.15 | +0.71% | 1.11x | 4972 | STRONG 72/100 | VERY_HIGH 80/100 | Watch |
| 3 | XMR/USD ⭐ | 393.79 | 60.09 | +0.19% | 2.29x | 11643 | STRONG 80/100 | HIGH 61/100 | Watch |

**Same-run overlap:** XMR/USD, XDG/USD, SPACE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
