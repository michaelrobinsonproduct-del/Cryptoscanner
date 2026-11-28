# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T19:53:07.199083+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46183172068
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 51a45f4b1cf901bca7554536c272a680c6a44022 (atomic ledger/results publication)
**Ledger generation:** 2199 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05244 | 79.111 | 82.471 | +4.38% | +0.11% | 0.61x | 3.8 | 2026-11-28T19:53:02.190841+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | MNT/USD | 0.3924 | 63.711 | 70.861 | +6.57% | -0.13% | 0.35x | 10.2 | 2026-11-28T19:53:02.190841+00:00 | Not calibrated | WEAK 32/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | CC/USD | 0.07536 | 55.634 | 44.261 | +1.63% | -0.73% | 3.06x | 4.0 | 2026-11-28T19:53:02.190841+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 4 | XMR/USD | 420.51 | 53.976 | 61.108 | +3.25% | -0.61% | 0.59x | 33.3 | 2026-11-28T19:53:02.190841+00:00 | Not calibrated | WEAK 22/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | VVV/USD | 26.4 | 53.776 | 55.607 | +2.53% | +0.15% | 0.74x | 7.6 | 2026-11-28T19:53:02.190841+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LUNA/USD | 4.708e-05 | 40.411 | 48.521 | +3.27% | +0.21% | 0.08x | 10.6 | 2026-11-28T19:53:02.190841+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | AKE/USD | 0.00112543 | 38.085 | 43.775 | +3.58% | -1.16% | 1.01x | 31.0 | 2026-11-28T19:53:02.190841+00:00 | Not calibrated | WEAK 19/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | BCH/USD | 209.18 | 32.277 | 38.934 | +1.05% | +0.15% | 0.26x | 4.3 | 2026-11-28T19:53:02.190841+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.719 | 30.827 | 34.069 | +1.12% | +0.66% | 0.35x | 14.0 | 2026-11-28T19:53:02.190841+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 82.471 | 0.05244 | +0.11% | 0.61x |
| 2 | MNT/USD | 70.861 | 0.3924 | -0.13% | 0.35x |
| 3 | XMR/USD | 61.108 | 420.51 | -0.61% | 0.59x |
| 4 | VVV/USD | 55.607 | 26.4 | +0.15% | 0.74x |
| 5 | LUNA/USD | 48.521 | 4.708e-05 | +0.21% | 0.08x |
| 6 | CC/USD | 44.261 | 0.07536 | -0.73% | 3.06x |
| 7 | AKE/USD | 43.775 | 0.00112543 | -1.16% | 1.01x |
| 8 | BCH/USD | 38.934 | 209.18 | +0.15% | 0.26x |
| 9 | PEARL/USD | 34.069 | 1.719 | +0.66% | 0.35x |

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

- Persisted scans: 2199; predictions: 19420; observations: 1331660.
- Matured sampled outcomes across 1/6/24/48h: 47397; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46183172068 · **Generation:** 2199 · **Legacy run:** 46183172068
**Main quote time:** 2026-11-28T19:53:07.199083+00:00 · **Legacy report time:** 2026-11-28T19:53:55.473531+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05244 | 79.11 | +0.11% | 0.61x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 2 | MNT/USD | 0.3924 | 63.71 | -0.13% | 0.35x | WEAK 32/100 | EXTREME 94/100 | Do nothing |
| 3 | CC/USD | 0.07536 | 55.63 | -0.73% | 3.06x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 4 | XMR/USD | 420.51 | 53.98 | -0.61% | 0.59x | WEAK 22/100 | EXTREME 88/100 | Do nothing |
| 5 | VVV/USD | 26.4 | 53.78 | +0.15% | 0.74x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | LUNA/USD | 4.708e-05 | 40.41 | +0.21% | 0.08x | MODERATE 45/100 | EXTREME 88/100 | Do nothing |
| 7 | AKE/USD | 0.00112543 | 38.09 | -1.16% | 1.01x | WEAK 19/100 | EXTREME 89/100 | Do nothing |
| 8 | BCH/USD | 209.18 | 32.28 | +0.15% | 0.26x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 9 | PEARL/USD | 1.719 | 30.83 | +0.66% | 0.35x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |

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
