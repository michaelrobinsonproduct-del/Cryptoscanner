# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T18:11:31.150126+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51402016645
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 611d78c27711ca8c6e9c41558cb9eb949d1ba583 (atomic ledger/results publication)
**Ledger generation:** 5180 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.751 | 82.972 | 78.865 | +4.02% | +0.39% | 1.22x | 2.9 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1278 | 80.192 | 73.703 | +5.10% | +1.03% | 1.14x | 15.7 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | STRONG 70/100 | HIGH 68/100 | Watch | WATCH |
| 3 | DRV/USD | 0.33771 | 73.341 | 70.200 | +6.47% | -0.04% | 1.33x | 14.8 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.2407 | 60.398 | 68.478 | +11.27% | -1.03% | 0.71x | 17.7 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | WEAK 30/100 | EXTREME 91/100 | Do nothing | WATCH |
| 5 | WLD/USD | 0.2598 | 53.039 | 64.365 | +4.30% | -2.12% | 0.93x | 3.8 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.283699 | 52.332 | 40.987 | +0.26% | -0.09% | 2.18x | 1.3 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | KAS/USD | 0.02265 | 52.054 | 37.715 | +1.62% | -0.13% | 5.20x | 17.7 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | XTEN/USD | 0.1692 | 51.109 | 31.336 | +1.32% | +0.95% | 22.04x | 17.8 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | MON/USD | 0.00822 | 50.816 | 55.864 | +2.88% | -0.24% | 0.62x | 12.2 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | ONDO/USD | 0.15786 | 35.955 | 42.017 | +0.66% | +0.34% | 0.23x | 9.5 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRUMP/USD | 0.7638 | 32.919 | 26.720 | +0.46% | +0.63% | 1.30x | 17.1 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02434 | 23.477 | 31.129 | +0.58% | -0.37% | 0.42x | 8.2 | 2026-12-23T18:11:24.403737+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 78.865 | 30.751 | +0.39% | 1.22x |
| 2 | ENA/USD | 73.703 | 0.1278 | +1.03% | 1.14x |
| 3 | DRV/USD | 70.200 | 0.33771 | -0.04% | 1.33x |
| 4 | RIVER/USD | 68.478 | 1.2407 | -1.03% | 0.71x |
| 5 | WLD/USD | 64.365 | 0.2598 | -2.12% | 0.93x |
| 6 | MON/USD | 55.864 | 0.00822 | -0.24% | 0.62x |
| 7 | ONDO/USD | 42.017 | 0.15786 | +0.34% | 0.23x |
| 8 | TRX/USD | 40.987 | 0.283699 | -0.09% | 2.18x |
| 9 | KAS/USD | 37.715 | 0.02265 | -0.13% | 5.20x |
| 10 | XTEN/USD | 31.336 | 0.1692 | +0.95% | 22.04x |
| 11 | XPL/USD | 31.129 | 0.02434 | -0.37% | 0.42x |
| 12 | TRUMP/USD | 26.720 | 0.7638 | +0.63% | 1.30x |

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

- Persisted scans: 5180; predictions: 50035; observations: 3128432.
- Matured sampled outcomes across 1/6/24/48h: 147556; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1066 (sampled only; not a success-rate estimate).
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

**Writer:** 51402016645 · **Generation:** 5180 · **Legacy run:** 51402016645
**Main quote time:** 2026-12-23T18:11:31.150126+00:00 · **Legacy report time:** 2026-12-23T18:12:27.519463+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.751 | 82.97 | +0.39% | 1.22x | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1278 | 80.19 | +1.03% | 1.14x | STRONG 80/100 | HIGH 68/100 | Watch |
| 3 | DRV/USD | 0.33771 | 73.34 | -0.04% | 1.33x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 4 | RIVER/USD | 1.2407 | 60.40 | -1.03% | 0.71x | WEAK 30/100 | EXTREME 91/100 | Do nothing |
| 5 | WLD/USD | 0.2598 | 53.04 | -2.12% | 0.93x | WEAK 32/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | TRX/USD | 0.283699 | 52.33 | -0.09% | 2.18x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | KAS/USD | 0.02265 | 52.05 | -0.13% | 5.20x | MODERATE 51/100 | VERY_HIGH 72/100 | Watch |
| 8 | XTEN/USD | 0.1692 | 51.11 | +0.95% | 22.04x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 9 | MON/USD | 0.00822 | 50.82 | -0.24% | 0.62x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | ONDO/USD | 0.15786 | 35.95 | +0.34% | 0.23x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRUMP/USD ⭐ | 0.7638 | 32.92 | +0.63% | 1.30x | MODERATE 66/100 | HIGH 66/100 | Watch |
| 12 | XPL/USD | 0.02434 | 23.48 | -0.37% | 0.42x | WEAK 17/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.778 | 85.35 | +0.39% | 1.22x | 9045 | STRONG 83/100 | HIGH 68/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1275 | 83.11 | +1.03% | 1.14x | 5333 | STRONG 82/100 | HIGH 68/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.7638 | 31.87 | +0.63% | 1.30x | 2773 | STRONG 71/100 | HIGH 60/100 | Watch |

**Same-run overlap:** VVV/USD, ENA/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
