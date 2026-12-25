# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T14:46:25.622486+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51801103927
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 69e3caa4f1f0dc74f32b597971253c96d9420d9f (atomic ledger/results publication)
**Ledger generation:** 5386 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.70504 | 77.401 | 82.785 | +7.11% | -0.89% | 0.91x | 11.2 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | CAP/USD | 0.099471 | 76.316 | 61.964 | +3.78% | -0.13% | 15.62x | 0.1 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 3 | ETH/USD | 1578.53 | 74.940 | 61.957 | +1.16% | -0.40% | 2.54x | 2.3 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 49485.9 | 73.400 | 59.301 | +0.62% | -0.18% | 3.92x | 0.0 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03815 | 70.138 | 73.249 | +5.07% | -0.26% | 0.82x | 2.6 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XRP/USD | 0.81551 | 65.354 | 58.705 | +0.63% | -0.57% | 1.95x | 1.3 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRAC/USD | 0.2378 | 53.628 | 64.582 | +10.55% | -1.41% | 0.61x | 25.3 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | WEAK 22/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.08468 | 52.931 | 54.989 | +2.64% | -0.67% | 1.13x | 4.7 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | CRV/USD | 0.13949 | 52.845 | 55.345 | +3.72% | -0.30% | 0.90x | 7.9 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | BNB/USD | 466.36 | 51.514 | 39.542 | +0.64% | -0.61% | 4.18x | 2.4 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5869 | 50.246 | 57.617 | +0.62% | -0.90% | 0.71x | 3.4 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.953e-06 | 43.082 | 47.834 | +1.10% | -0.20% | 0.63x | 5.1 | 2026-12-25T14:46:16.933095+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 82.785 | 0.70504 | -0.89% | 0.91x |
| 2 | NIGHT/USD | 73.249 | 0.03815 | -0.26% | 0.82x |
| 3 | TRAC/USD | 64.582 | 0.2378 | -1.41% | 0.61x |
| 4 | CAP/USD | 61.964 | 0.099471 | -0.13% | 15.62x |
| 5 | ETH/USD | 61.957 | 1578.53 | -0.40% | 2.54x |
| 6 | XBT/USD | 59.301 | 49485.9 | -0.18% | 3.92x |
| 7 | XRP/USD | 58.705 | 0.81551 | -0.57% | 1.95x |
| 8 | SUI/USD | 57.617 | 0.5869 | -0.90% | 0.71x |
| 9 | CRV/USD | 55.345 | 0.13949 | -0.30% | 0.90x |
| 10 | CC/USD | 54.989 | 0.08468 | -0.67% | 1.13x |
| 11 | PEPE/USD | 47.834 | 3.953e-06 | -0.20% | 0.63x |
| 12 | BNB/USD | 39.542 | 466.36 | -0.61% | 4.18x |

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

- Persisted scans: 5386; predictions: 52330; observations: 3252568.
- Matured sampled outcomes across 1/6/24/48h: 155827; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51801103927 · **Generation:** 5386 · **Legacy run:** 51801103927
**Main quote time:** 2026-12-25T14:46:25.622486+00:00 · **Legacy report time:** 2026-12-25T14:46:56.011454+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.70504 | 77.40 | -0.89% | 0.91x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 2 | CAP/USD | 0.099471 | 76.32 | -0.13% | 15.62x | MODERATE 68/100 | HIGH 66/100 | Watch |
| 3 | ETH/USD | 1578.53 | 74.94 | -0.40% | 2.54x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 49485.9 | 73.40 | -0.18% | 3.92x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD | 0.03815 | 70.14 | -0.26% | 0.82x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD | 0.81551 | 65.35 | -0.57% | 1.95x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 7 | TRAC/USD | 0.2378 | 53.63 | -1.41% | 0.61x | WEAK 22/100 | EXTREME 97/100 | Do nothing |
| 8 | CC/USD | 0.08468 | 52.93 | -0.67% | 1.13x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | CRV/USD | 0.13949 | 52.85 | -0.30% | 0.90x | WEAK 31/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | BNB/USD | 466.36 | 51.51 | -0.61% | 4.18x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 11 | SUI/USD | 0.5869 | 50.25 | -0.90% | 0.71x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PEPE/USD | 3.953e-06 | 43.08 | -0.20% | 0.63x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |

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
