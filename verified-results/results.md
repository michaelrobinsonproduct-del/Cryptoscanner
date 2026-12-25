# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T15:25:56.345750+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51806060442
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f145f0966dc11a5b7ad56723d408954a753d872c (atomic ledger/results publication)
**Ledger generation:** 5389 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03783 | 64.141 | 66.480 | +4.19% | -0.16% | 0.85x | 2.6 | 2026-12-25T15:25:49.372005+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XBT/USD | 49348.2 | 57.491 | 57.341 | +0.34% | +0.11% | 0.96x | 0.0 | 2026-12-25T15:25:49.372005+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1569.99 | 56.187 | 59.266 | +0.61% | +0.09% | 0.65x | 0.1 | 2026-12-25T15:25:49.372005+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | CC/USD | 0.08401 | 52.073 | 51.041 | +1.83% | -0.08% | 1.14x | 1.2 | 2026-12-25T15:25:49.372005+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CRV/USD | 0.13863 | 48.959 | 47.407 | +3.08% | +0.82% | 0.74x | 14.4 | 2026-12-25T15:25:49.372005+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5655 | 38.979 | 41.960 | +1.16% | +0.14% | 0.63x | 5.3 | 2026-12-25T15:25:49.372005+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | BNB/USD | 465.28 | 33.344 | 36.766 | +0.41% | +0.32% | 0.50x | 3.9 | 2026-12-25T15:25:49.372005+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | AAVE/USD | 94.67 | 32.470 | 38.329 | +0.36% | +0.19% | 0.32x | 6.3 | 2026-12-25T15:25:49.372005+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 66.480 | 0.03783 | -0.16% | 0.85x |
| 2 | ETH/USD | 59.266 | 1569.99 | +0.09% | 0.65x |
| 3 | XBT/USD | 57.341 | 49348.2 | +0.11% | 0.96x |
| 4 | CC/USD | 51.041 | 0.08401 | -0.08% | 1.14x |
| 5 | CRV/USD | 47.407 | 0.13863 | +0.82% | 0.74x |
| 6 | DOT/USD | 41.960 | 0.5655 | +0.14% | 0.63x |
| 7 | AAVE/USD | 38.329 | 94.67 | +0.19% | 0.32x |
| 8 | BNB/USD | 36.766 | 465.28 | +0.32% | 0.50x |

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

- Persisted scans: 5389; predictions: 52358; observations: 3254377.
- Matured sampled outcomes across 1/6/24/48h: 155949; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51806060442 · **Generation:** 5389 · **Legacy run:** 51806060442
**Main quote time:** 2026-12-25T15:25:56.345750+00:00 · **Legacy report time:** 2026-12-25T15:26:21.697486+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03783 | 64.14 | -0.16% | 0.85x | WEAK 37/100 | HIGH 68/100 | Watch |
| 2 | XBT/USD | 49348.2 | 57.49 | +0.11% | 0.96x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD | 1569.99 | 56.19 | +0.09% | 0.65x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 4 | CC/USD | 0.08401 | 52.07 | -0.08% | 1.14x | WEAK 36/100 | HIGH 68/100 | Watch |
| 5 | CRV/USD | 0.13863 | 48.96 | +0.82% | 0.74x | MODERATE 49/100 | VERY_HIGH 81/100 | Watch |
| 6 | DOT/USD | 0.5655 | 38.98 | +0.14% | 0.63x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |
| 7 | BNB/USD | 465.28 | 33.34 | +0.32% | 0.50x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 8 | AAVE/USD | 94.67 | 32.47 | +0.19% | 0.32x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |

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
