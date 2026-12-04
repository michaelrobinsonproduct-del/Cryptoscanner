# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T15:55:19.492860+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47369083140
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 1d89832163e553e663b67112f981c7aa6c959fbd (atomic ledger/results publication)
**Ledger generation:** 3017 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 597; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09834 | 83.620 | 81.952 | +4.65% | -0.36% | 1.35x | 11.2 | 2026-12-04T15:55:14.436044+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 2 | XDC/USD | 0.02618 | 72.854 | 79.462 | +9.08% | -0.23% | 0.45x | 15.3 | 2026-12-04T15:55:14.436044+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | STABLE/USD | 0.02283 | 68.627 | 59.576 | +5.45% | +1.47% | 1.17x | 21.9 | 2026-12-04T15:55:14.436044+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | XAUT/USD | 3717 | 41.606 | 46.760 | +0.26% | +0.25% | 0.36x | 0.3 | 2026-12-04T15:55:14.436044+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ARB/USD | 0.1206 | 31.967 | 40.269 | +0.50% | -0.08% | 0.21x | 8.3 | 2026-12-04T15:55:14.436044+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | WIF/USD | 0.136 | 28.938 | 22.214 | +0.74% | -0.29% | 1.82x | 29.5 | 2026-12-04T15:55:14.436044+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 7 | MEGA/USD | 0.03729 | 18.953 | 27.785 | +1.25% | -0.05% | 0.14x | 24.0 | 2026-12-04T15:55:14.436044+00:00 | Not calibrated | WEAK 4/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 81.952 | 0.09834 | -0.36% | 1.35x |
| 2 | XDC/USD | 79.462 | 0.02618 | -0.23% | 0.45x |
| 3 | STABLE/USD | 59.576 | 0.02283 | +1.47% | 1.17x |
| 4 | XAUT/USD | 46.760 | 3717 | +0.25% | 0.36x |
| 5 | ARB/USD | 40.269 | 0.1206 | -0.08% | 0.21x |
| 6 | MEGA/USD | 27.785 | 0.03729 | -0.05% | 0.14x |
| 7 | WIF/USD | 22.214 | 0.136 | -0.29% | 1.82x |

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

- Persisted scans: 3017; predictions: 27470; observations: 1829960.
- Matured sampled outcomes across 1/6/24/48h: 75650; gap abstentions: 30126. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47369083140 · **Generation:** 3017 · **Legacy run:** 47369083140
**Main quote time:** 2026-12-04T15:55:19.492860+00:00 · **Legacy report time:** 2026-12-04T15:55:53.208368+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09834 | 83.62 | -0.36% | 1.35x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 2 | XDC/USD | 0.02618 | 72.85 | -0.23% | 0.45x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 3 | STABLE/USD ⭐ | 0.02283 | 68.63 | +1.47% | 1.17x | MODERATE 69/100 | VERY_HIGH 79/100 | Watch |
| 4 | XAUT/USD | 3717 | 41.61 | +0.25% | 0.36x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 5 | ARB/USD | 0.1206 | 31.97 | -0.08% | 0.21x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | WIF/USD | 0.136 | 28.94 | -0.29% | 1.82x | WEAK 24/100 | VERY_HIGH 78/100 | Do nothing |
| 7 | MEGA/USD | 0.03729 | 18.95 | -0.05% | 0.14x | WEAK 4/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STABLE/USD ⭐ | 0.02313 | 76.53 | +1.47% | 1.17x | 5095 | MODERATE 68/100 | EXTREME 89/100 | Do nothing |
| 2 | PAXG/USD | 3713.79 | 49.63 | +0.18% | 1.07x | 5399 | MODERATE 50/100 | HIGH 62/100 | Watch |

**Same-run overlap:** STABLE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
