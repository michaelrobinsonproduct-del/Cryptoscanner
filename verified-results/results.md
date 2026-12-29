# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T20:30:13.023060+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52606528839
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ef9081d372639183ac3ed9216aa0a4c5d111c054 (atomic ledger/results publication)
**Ledger generation:** 5848 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEARL/USD | 1.4386 | 89.279 | 76.333 | +5.94% | +1.41% | 1.59x | 4.2 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.11257 | 83.991 | 91.023 | +5.59% | -0.64% | 0.61x | 6.2 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05871 | 80.787 | 82.137 | +7.72% | -0.12% | 0.92x | 18.8 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ZEC/USD | 845.01 | 76.968 | 76.723 | +3.42% | -0.11% | 1.08x | 4.5 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 5 | GENIUS/USD | 0.21 | 63.723 | 61.684 | +10.94% | -0.38% | 1.39x | 28.7 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | WEAK 42/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 2.2493 | 62.967 | 65.112 | +1.95% | -0.08% | 0.83x | 7.1 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 7 | WIF/USD | 0.1144 | 59.691 | 54.131 | +4.57% | +1.15% | 0.98x | 17.5 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | ZRX/USD | 0.06486 | 59.191 | 57.600 | +6.94% | -0.83% | 1.57x | 40.2 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.286602 | 47.770 | 41.511 | +0.81% | +0.05% | 1.60x | 2.2 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.003185 | 46.224 | 41.943 | +0.44% | -1.06% | 1.96x | 3.1 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | WEAK 43/100 | HIGH 65/100 | Watch | WATCH |
| 11 | ZAMA/USD | 0.02974 | 42.114 | 48.878 | +2.76% | -0.17% | 0.41x | 3.4 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | ANTS/USD | 0.4629 | 32.424 | 40.943 | +2.05% | -0.69% | 0.49x | 8.6 | 2026-12-29T20:30:04.406147+00:00 | Not calibrated | WEAK 21/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.023 | 0.11257 | -0.64% | 0.61x |
| 2 | STRK/USD | 82.137 | 0.05871 | -0.12% | 0.92x |
| 3 | ZEC/USD | 76.723 | 845.01 | -0.11% | 1.08x |
| 4 | PEARL/USD | 76.333 | 1.4386 | +1.41% | 1.59x |
| 5 | NEAR/USD | 65.112 | 2.2493 | -0.08% | 0.83x |
| 6 | GENIUS/USD | 61.684 | 0.21 | -0.38% | 1.39x |
| 7 | ZRX/USD | 57.600 | 0.06486 | -0.83% | 1.57x |
| 8 | WIF/USD | 54.131 | 0.1144 | +1.15% | 0.98x |
| 9 | ZAMA/USD | 48.878 | 0.02974 | -0.17% | 0.41x |
| 10 | PENGU/USD | 41.943 | 0.003185 | -1.06% | 1.96x |
| 11 | TRX/USD | 41.511 | 0.286602 | +0.05% | 1.60x |
| 12 | ANTS/USD | 40.943 | 0.4629 | -0.69% | 0.49x |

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

- Persisted scans: 5848; predictions: 56243; observations: 3531641.
- Matured sampled outcomes across 1/6/24/48h: 171247; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1152 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52606528839 · **Generation:** 5848 · **Legacy run:** 52606528839
**Main quote time:** 2026-12-29T20:30:13.023060+00:00 · **Legacy report time:** 2026-12-29T20:30:46.385886+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4386 | 89.28 | +1.41% | 1.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.11257 | 83.99 | -0.64% | 0.61x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD | 0.05871 | 80.79 | -0.12% | 0.92x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 4 | ZEC/USD | 845.01 | 76.97 | -0.11% | 1.08x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 5 | GENIUS/USD | 0.21 | 63.72 | -0.38% | 1.39x | WEAK 42/100 | EXTREME 85/100 | Do nothing |
| 6 | NEAR/USD | 2.2493 | 62.97 | -0.08% | 0.83x | WEAK 36/100 | HIGH 68/100 | Watch |
| 7 | WIF/USD | 0.1144 | 59.69 | +1.15% | 0.98x | MODERATE 55/100 | VERY_HIGH 80/100 | Watch |
| 8 | ZRX/USD | 0.06486 | 59.19 | -0.83% | 1.57x | WEAK 35/100 | EXTREME 88/100 | Do nothing |
| 9 | TRX/USD | 0.286602 | 47.77 | +0.05% | 1.60x | MODERATE 59/100 | HIGH 55/100 | Watch |
| 10 | PENGU/USD | 0.003185 | 46.22 | -1.06% | 1.96x | WEAK 43/100 | HIGH 65/100 | Watch |
| 11 | ZAMA/USD | 0.02974 | 42.11 | -0.17% | 0.41x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 12 | ANTS/USD | 0.4629 | 32.42 | -0.69% | 0.49x | WEAK 21/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4413 | 84.59 | +1.41% | 1.59x | 12824 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | RIVER/USD | 1.587 | 77.33 | +1.30% | 1.37x | 3642 | MODERATE 69/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
