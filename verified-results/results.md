# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T09:38:03.369553+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49255622271
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 864d7bcdcaed6e56ef1e1b691530b43abe94b10f (atomic ledger/results publication)
**Ledger generation:** 4093 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0075 | 76.096 | 70.207 | +10.95% | +0.14% | 1.52x | 26.7 | 2026-12-14T09:37:55.425578+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 2 | TIA/USD | 0.2415 | 57.383 | 48.619 | +2.63% | +0.46% | 1.65x | 4.1 | 2026-12-14T09:37:55.425578+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.85795 | 50.749 | 48.772 | +1.12% | +0.35% | 1.02x | 6.4 | 2026-12-14T09:37:55.425578+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.09511 | 50.664 | 54.354 | +2.32% | +1.15% | 0.06x | 5.3 | 2026-12-14T09:37:55.425578+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CC/USD | 0.07163 | 46.427 | 44.750 | +2.14% | +0.67% | 0.83x | 5.6 | 2026-12-14T09:37:55.425578+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 6 | UNI/USD | 4.0143 | 41.226 | 46.059 | +1.48% | -0.42% | 0.73x | 5.2 | 2026-12-14T09:37:55.425578+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XDC/USD | 0.02473 | 40.097 | 48.893 | +3.34% | -0.12% | 0.18x | 12.2 | 2026-12-14T09:37:55.425578+00:00 | Not calibrated | WEAK 20/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.277762 | 37.644 | 38.212 | +0.57% | -0.08% | 0.98x | 0.9 | 2026-12-14T09:37:55.425578+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | DOT/USD | 0.5588 | 31.643 | 32.088 | +0.45% | +0.14% | 0.88x | 7.2 | 2026-12-14T09:37:55.425578+00:00 | Not calibrated | WEAK 36/100 | HIGH 67/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.634e-06 | 29.108 | 35.900 | +0.41% | +0.36% | 0.14x | 5.5 | 2026-12-14T09:37:55.425578+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 70.207 | 0.0075 | +0.14% | 1.52x |
| 2 | ALGO/USD | 54.354 | 0.09511 | +1.15% | 0.06x |
| 3 | XDC/USD | 48.893 | 0.02473 | -0.12% | 0.18x |
| 4 | DGAI/USD | 48.772 | 0.85795 | +0.35% | 1.02x |
| 5 | TIA/USD | 48.619 | 0.2415 | +0.46% | 1.65x |
| 6 | UNI/USD | 46.059 | 4.0143 | -0.42% | 0.73x |
| 7 | CC/USD | 44.750 | 0.07163 | +0.67% | 0.83x |
| 8 | TRX/USD | 38.212 | 0.277762 | -0.08% | 0.98x |
| 9 | PEPE/USD | 35.900 | 3.634e-06 | +0.36% | 0.14x |
| 10 | DOT/USD | 32.088 | 0.5588 | +0.14% | 0.88x |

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

- Persisted scans: 4093; predictions: 39299; observations: 2476342.
- Matured sampled outcomes across 1/6/24/48h: 116516; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49255622271 · **Generation:** 4093 · **Legacy run:** 49255622271
**Main quote time:** 2026-12-14T09:38:03.369553+00:00 · **Legacy report time:** 2026-12-14T09:39:00.562246+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0075 | 76.10 | +0.14% | 1.52x | STRONG 73/100 | HIGH 67/100 | Watch |
| 2 | TIA/USD ⭐ | 0.2415 | 57.38 | +0.46% | 1.65x | STRONG 84/100 | HIGH 60/100 | Consider small entry |
| 3 | DGAI/USD | 0.85795 | 50.75 | +0.35% | 1.02x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 4 | ALGO/USD | 0.09511 | 50.66 | +1.15% | 0.06x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 5 | CC/USD | 0.07163 | 46.43 | +0.67% | 0.83x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 6 | UNI/USD | 4.0143 | 41.23 | -0.42% | 0.73x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XDC/USD | 0.02473 | 40.10 | -0.12% | 0.18x | WEAK 20/100 | EXTREME 94/100 | Do nothing |
| 8 | TRX/USD | 0.277762 | 37.64 | -0.08% | 0.98x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | DOT/USD | 0.5588 | 31.64 | +0.14% | 0.88x | WEAK 36/100 | HIGH 67/100 | Watch |
| 10 | PEPE/USD | 3.634e-06 | 29.11 | +0.36% | 0.14x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00747 | 77.61 | +0.14% | 1.52x | 4695 | STRONG 74/100 | HIGH 67/100 | Watch |
| 2 | TIA/USD ⭐ | 0.2414 | 58.66 | +0.46% | 1.65x | 1863 | STRONG 84/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** MON/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
