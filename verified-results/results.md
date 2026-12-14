# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T16:52:15.043198+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49339790083
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6e055dca2cb846c0bcf73189f2a12c0fec173942 (atomic ledger/results publication)
**Ledger generation:** 4134 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.04098 | 63.679 | 63.649 | +8.36% | -0.19% | 1.10x | 29.3 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | WEAK 32/100 | EXTREME 85/100 | Do nothing | WATCH |
| 2 | TAO/USD | 152.0864 | 63.569 | 66.857 | +2.57% | -0.83% | 1.09x | 12.3 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | MON/USD | 0.00738 | 61.582 | 72.156 | +9.17% | -0.80% | 0.34x | 27.1 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | MORPHO/USD | 1.32472 | 51.607 | 38.938 | +1.08% | -0.47% | 178.08x | 0.1 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7682 | 51.295 | 57.134 | +4.85% | -0.61% | 0.72x | 22.1 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | WEAK 21/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 61.75 | 48.387 | 57.609 | +0.49% | -1.01% | 0.58x | 1.6 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.277778 | 43.804 | 40.669 | +0.57% | -0.15% | 1.39x | 0.1 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 8 | BASED/USD | 0.0424 | 37.611 | 50.401 | +4.33% | -2.22% | 0.83x | 21.2 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | WEAK 14/100 | EXTREME 96/100 | Do nothing | WATCH |
| 9 | PIEVERSE/USD | 4.9692 | 31.311 | 39.081 | +1.78% | +0.24% | 0.10x | 13.1 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | ARB/USD | 0.1001 | 25.651 | 34.912 | +1.42% | -0.59% | 0.37x | 20.0 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | WEAK 13/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | CC/USD | 0.07031 | 23.243 | 34.085 | +0.26% | -1.12% | 0.48x | 4.3 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | WEAK 17/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | ATOM/USD | 0.9795 | 22.756 | 27.758 | +0.34% | -1.12% | 1.06x | 11.2 | 2026-12-14T16:52:07.522268+00:00 | Not calibrated | WEAK 16/100 | EXTREME 90/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 72.156 | 0.00738 | -0.80% | 0.34x |
| 2 | TAO/USD | 66.857 | 152.0864 | -0.83% | 1.09x |
| 3 | FIGHT/USD | 63.649 | 0.04098 | -0.19% | 1.10x |
| 4 | HYPE/USD | 57.609 | 61.75 | -1.01% | 0.58x |
| 5 | TRUMP/USD | 57.134 | 0.7682 | -0.61% | 0.72x |
| 6 | BASED/USD | 50.401 | 0.0424 | -2.22% | 0.83x |
| 7 | TRX/USD | 40.669 | 0.277778 | -0.15% | 1.39x |
| 8 | PIEVERSE/USD | 39.081 | 4.9692 | +0.24% | 0.10x |
| 9 | MORPHO/USD | 38.938 | 1.32472 | -0.47% | 178.08x |
| 10 | ARB/USD | 34.912 | 0.1001 | -0.59% | 0.37x |
| 11 | CC/USD | 34.085 | 0.07031 | -1.12% | 0.48x |
| 12 | ATOM/USD | 27.758 | 0.9795 | -1.12% | 1.06x |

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

- Persisted scans: 4134; predictions: 39780; observations: 2501023.
- Matured sampled outcomes across 1/6/24/48h: 118092; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49339790083 · **Generation:** 4134 · **Legacy run:** 49339790083
**Main quote time:** 2026-12-14T16:52:15.043198+00:00 · **Legacy report time:** 2026-12-14T16:52:38.664903+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.04098 | 63.68 | -0.19% | 1.10x | WEAK 32/100 | EXTREME 85/100 | Do nothing |
| 2 | TAO/USD | 152.0864 | 63.57 | -0.83% | 1.09x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 3 | MON/USD | 0.00738 | 61.58 | -0.80% | 0.34x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 4 | MORPHO/USD | 1.32472 | 51.61 | -0.47% | 178.08x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 5 | TRUMP/USD | 0.7682 | 51.30 | -0.61% | 0.72x | WEAK 21/100 | EXTREME 93/100 | Do nothing |
| 6 | HYPE/USD | 61.75 | 48.39 | -1.01% | 0.58x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | TRX/USD | 0.277778 | 43.80 | -0.15% | 1.39x | WEAK 42/100 | HIGH 61/100 | Watch |
| 8 | BASED/USD | 0.0424 | 37.61 | -2.22% | 0.83x | WEAK 14/100 | EXTREME 96/100 | Do nothing |
| 9 | PIEVERSE/USD | 4.9692 | 31.31 | +0.24% | 0.10x | WEAK 41/100 | VERY_HIGH 81/100 | Watch |
| 10 | ARB/USD | 0.1001 | 25.65 | -0.59% | 0.37x | WEAK 13/100 | EXTREME 87/100 | Do nothing |
| 11 | CC/USD | 0.07031 | 23.24 | -1.12% | 0.48x | WEAK 17/100 | EXTREME 85/100 | Do nothing |
| 12 | ATOM/USD | 0.9795 | 22.76 | -1.12% | 1.06x | WEAK 16/100 | EXTREME 90/100 | Do nothing |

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
