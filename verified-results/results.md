# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T22:19:43.738400+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47436309292
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** af3aad648f44446ec9590599e0dbc516d0accd30 (atomic ledger/results publication)
**Ledger generation:** 3049 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02532 | 72.085 | 70.965 | +5.50% | +0.48% | 0.87x | 15.8 | 2026-12-04T22:19:40.792948+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09517 | 70.942 | 59.208 | +1.28% | +1.62% | 1.36x | 9.5 | 2026-12-04T22:19:40.792948+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XAUT/USD | 3766 | 68.202 | 53.136 | +1.59% | +0.01% | 4.52x | 0.3 | 2026-12-04T22:19:40.792948+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PAXG/USD | 3764.82 | 57.828 | 65.579 | +1.51% | -0.04% | 0.24x | 0.0 | 2026-12-04T22:19:40.792948+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | MEGA/USD | 0.03697 | 29.684 | 28.400 | +0.38% | -0.22% | 1.24x | 10.9 | 2026-12-04T22:19:40.792948+00:00 | Not calibrated | WEAK 20/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | BTR/USD | 0.0437 | 13.500 | 20.413 | +1.44% | +0.14% | 0.24x | 41.2 | 2026-12-04T22:19:40.792948+00:00 | Not calibrated | WEAK 12/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 70.965 | 0.02532 | +0.48% | 0.87x |
| 2 | PAXG/USD | 65.579 | 3764.82 | -0.04% | 0.24x |
| 3 | ALGO/USD | 59.208 | 0.09517 | +1.62% | 1.36x |
| 4 | XAUT/USD | 53.136 | 3766 | +0.01% | 4.52x |
| 5 | MEGA/USD | 28.400 | 0.03697 | -0.22% | 1.24x |
| 6 | BTR/USD | 20.413 | 0.0437 | +0.14% | 0.24x |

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

- Persisted scans: 3049; predictions: 27717; observations: 1849197.
- Matured sampled outcomes across 1/6/24/48h: 76580; gap abstentions: 30558. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47436309292 · **Generation:** 3049 · **Legacy run:** 47436309292
**Main quote time:** 2026-12-04T22:19:43.738400+00:00 · **Legacy report time:** 2026-12-04T22:20:09.684535+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02532 | 72.09 | +0.48% | 0.87x | MODERATE 61/100 | HIGH 68/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09517 | 70.94 | +1.62% | 1.36x | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | XAUT/USD | 3766 | 68.20 | +0.01% | 4.52x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | PAXG/USD | 3764.82 | 57.83 | -0.04% | 0.24x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | MEGA/USD | 0.03697 | 29.68 | -0.22% | 1.24x | WEAK 20/100 | EXTREME 86/100 | Do nothing |
| 6 | BTR/USD | 0.0437 | 13.50 | +0.14% | 0.24x | WEAK 12/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09527 | 56.86 | +0.97% | 1.09x | 30375 | MODERATE 68/100 | HIGH 68/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
