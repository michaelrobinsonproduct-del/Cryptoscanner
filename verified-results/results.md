# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T11:34:49.530171+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47325695679
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** ad0f4d9f103c806e87eaa6a15efed3f21146b29a (atomic ledger/results publication)
**Ledger generation:** 2992 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1032 | 90.485 | 93.211 | +9.82% | -1.08% | 1.27x | 13.6 | 2026-12-04T11:34:44.703242+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | FIGHT/USD | 0.02241 | 78.483 | 60.567 | +11.88% | +4.80% | 0.39x | 44.5 | 2026-12-04T11:34:44.703242+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 100/100 | Do nothing | WATCH |
| 3 | RIVER/USD | 0.9088 | 69.837 | 66.395 | +7.35% | +2.17% | 0.26x | 26.4 | 2026-12-04T11:34:44.703242+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | PIEVERSE/USD | 2.8045 | 61.425 | 64.638 | +9.38% | +0.12% | 0.62x | 27.9 | 2026-12-04T11:34:44.703242+00:00 | Not calibrated | WEAK 41/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | STABLE/USD | 0.02344 | 58.555 | 57.897 | +8.27% | +1.70% | 0.22x | 38.4 | 2026-12-04T11:34:44.703242+00:00 | Not calibrated | WEAK 44/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | BASED/USD | 0.04269 | 44.018 | 49.803 | +4.22% | -0.86% | 0.85x | 21.1 | 2026-12-04T11:34:44.703242+00:00 | Not calibrated | WEAK 17/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | XPL/USD | 0.04599 | 39.822 | 35.667 | +0.61% | -0.41% | 1.62x | 4.3 | 2026-12-04T11:34:44.703242+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 8 | SPACE/USD | 0.006135 | 22.166 | 30.220 | +0.33% | -0.21% | 0.30x | 6.5 | 2026-12-04T11:34:44.703242+00:00 | Not calibrated | WEAK 16/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.211 | 0.1032 | -1.08% | 1.27x |
| 2 | RIVER/USD | 66.395 | 0.9088 | +2.17% | 0.26x |
| 3 | PIEVERSE/USD | 64.638 | 2.8045 | +0.12% | 0.62x |
| 4 | FIGHT/USD | 60.567 | 0.02241 | +4.80% | 0.39x |
| 5 | STABLE/USD | 57.897 | 0.02344 | +1.70% | 0.22x |
| 6 | BASED/USD | 49.803 | 0.04269 | -0.86% | 0.85x |
| 7 | XPL/USD | 35.667 | 0.04599 | -0.41% | 1.62x |
| 8 | SPACE/USD | 30.220 | 0.006135 | -0.21% | 0.30x |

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

- Persisted scans: 2992; predictions: 27289; observations: 1815089.
- Matured sampled outcomes across 1/6/24/48h: 75104; gap abstentions: 29822. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47325695679 · **Generation:** 2992 · **Legacy run:** 47325695679
**Main quote time:** 2026-12-04T11:34:49.530171+00:00 · **Legacy report time:** 2026-12-04T11:35:51.266872+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.1032 | 90.49 | -1.08% | 1.27x | MODERATE 50/100 | VERY_HIGH 71/100 | Watch |
| 2 | FIGHT/USD | 0.02241 | 78.48 | +4.80% | 0.39x | MODERATE 54/100 | EXTREME 100/100 | Do nothing |
| 3 | RIVER/USD | 0.9088 | 69.84 | +2.17% | 0.26x | MODERATE 55/100 | EXTREME 87/100 | Do nothing |
| 4 | PIEVERSE/USD | 2.8045 | 61.42 | +0.12% | 0.62x | WEAK 41/100 | EXTREME 87/100 | Do nothing |
| 5 | STABLE/USD | 0.02344 | 58.55 | +1.70% | 0.22x | WEAK 44/100 | EXTREME 87/100 | Do nothing |
| 6 | BASED/USD | 0.04269 | 44.02 | -0.86% | 0.85x | WEAK 17/100 | EXTREME 92/100 | Do nothing |
| 7 | XPL/USD | 0.04599 | 39.82 | -0.41% | 1.62x | WEAK 40/100 | HIGH 66/100 | Watch |
| 8 | SPACE/USD | 0.006135 | 22.17 | -0.21% | 0.30x | WEAK 16/100 | EXTREME 88/100 | Do nothing |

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
