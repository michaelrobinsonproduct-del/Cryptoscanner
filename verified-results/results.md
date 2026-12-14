# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T17:32:53.528795+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49348332181
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ce7c2a772bd2b3b32c21ef61a761860ef82fdd96 (atomic ledger/results publication)
**Ledger generation:** 4138 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00738 | 72.218 | 72.220 | +9.17% | +0.13% | 0.93x | 27.2 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | TAO/USD | 150.4637 | 65.192 | 59.880 | +1.48% | -1.94% | 2.71x | 10.9 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | SAPIEN/USD | 0.03902 | 62.508 | 70.608 | +8.48% | -0.45% | 0.42x | 12.8 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | XDC/USD | 0.02461 | 61.544 | 43.884 | +2.84% | +0.53% | 5.28x | 16.3 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Watch | WATCH |
| 5 | FIGHT/USD | 0.04192 | 60.186 | 60.522 | +10.84% | +0.85% | 0.54x | 35.9 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | TRUMP/USD | 0.7683 | 57.928 | 64.426 | +4.86% | -0.89% | 0.80x | 7.8 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.277962 | 56.362 | 41.691 | +0.64% | -0.07% | 2.61x | 0.5 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | HYPE/USD | 62.07 | 53.404 | 60.451 | +1.01% | -0.13% | 0.36x | 3.2 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | STRK/USD | 0.03918 | 51.912 | 45.880 | +2.00% | +0.92% | 1.14x | 12.7 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 10 | MORPHO/USD | 1.33992 | 33.947 | 41.770 | +2.24% | +0.10% | 0.17x | 10.9 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | WEAK 32/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | XPL/USD | 0.02653 | 32.936 | 38.395 | +0.91% | -0.38% | 0.64x | 3.8 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.07059 | 30.964 | 36.996 | +0.66% | +0.09% | 0.35x | 4.3 | 2026-12-14T17:32:44.750770+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 72.220 | 0.00738 | +0.13% | 0.93x |
| 2 | SAPIEN/USD | 70.608 | 0.03902 | -0.45% | 0.42x |
| 3 | TRUMP/USD | 64.426 | 0.7683 | -0.89% | 0.80x |
| 4 | FIGHT/USD | 60.522 | 0.04192 | +0.85% | 0.54x |
| 5 | HYPE/USD | 60.451 | 62.07 | -0.13% | 0.36x |
| 6 | TAO/USD | 59.880 | 150.4637 | -1.94% | 2.71x |
| 7 | STRK/USD | 45.880 | 0.03918 | +0.92% | 1.14x |
| 8 | XDC/USD | 43.884 | 0.02461 | +0.53% | 5.28x |
| 9 | MORPHO/USD | 41.770 | 1.33992 | +0.10% | 0.17x |
| 10 | TRX/USD | 41.691 | 0.277962 | -0.07% | 2.61x |
| 11 | XPL/USD | 38.395 | 0.02653 | -0.38% | 0.64x |
| 12 | CC/USD | 36.996 | 0.07059 | +0.09% | 0.35x |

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

- Persisted scans: 4138; predictions: 39828; observations: 2503431.
- Matured sampled outcomes across 1/6/24/48h: 118268; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49348332181 · **Generation:** 4138 · **Legacy run:** 49348332181
**Main quote time:** 2026-12-14T17:32:53.528795+00:00 · **Legacy report time:** 2026-12-14T17:33:20.716051+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00738 | 72.22 | +0.13% | 0.93x | MODERATE 46/100 | VERY_HIGH 74/100 | Watch |
| 2 | TAO/USD | 150.4637 | 65.19 | -1.94% | 2.71x | MODERATE 58/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | SAPIEN/USD | 0.03902 | 62.51 | -0.45% | 0.42x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 4 | XDC/USD ⭐ | 0.02461 | 61.54 | +0.53% | 5.28x | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 5 | FIGHT/USD | 0.04192 | 60.19 | +0.85% | 0.54x | MODERATE 45/100 | EXTREME 87/100 | Do nothing |
| 6 | TRUMP/USD | 0.7683 | 57.93 | -0.89% | 0.80x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | TRX/USD | 0.277962 | 56.36 | -0.07% | 2.61x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | HYPE/USD | 62.07 | 53.40 | -0.13% | 0.36x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | STRK/USD ⭐ | 0.03918 | 51.91 | +0.92% | 1.14x | MODERATE 66/100 | HIGH 68/100 | Watch |
| 10 | MORPHO/USD | 1.33992 | 33.95 | +0.10% | 0.17x | WEAK 32/100 | EXTREME 88/100 | Do nothing |
| 11 | XPL/USD | 0.02653 | 32.94 | -0.38% | 0.64x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | CC/USD | 0.07059 | 30.96 | +0.09% | 0.35x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02461 | 66.97 | +0.53% | 5.28x | 2979 | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.03943 | 62.15 | +0.92% | 1.14x | 4175 | STRONG 71/100 | HIGH 68/100 | Watch |

**Same-run overlap:** XDC/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
