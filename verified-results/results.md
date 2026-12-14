# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T19:57:33.614635+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49378259970
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2b68687087a6c3042a36ed2471ff07e2f71a7bd1 (atomic ledger/results publication)
**Ledger generation:** 4152 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CRO/USD | 0.03667 | 71.815 | 70.014 | +11.22% | +0.05% | 1.15x | 16.4 | 2026-12-14T19:57:24.863839+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04114 | 71.662 | 79.169 | +7.11% | -0.56% | 0.53x | 14.5 | 2026-12-14T19:57:24.863839+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | HYPE/USD | 62.23 | 70.037 | 62.278 | +1.27% | -0.34% | 1.94x | 3.2 | 2026-12-14T19:57:24.863839+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7588 | 57.883 | 48.661 | +3.56% | +0.01% | 1.92x | 19.8 | 2026-12-14T19:57:24.863839+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TAO/USD | 148.9429 | 54.155 | 55.104 | +0.45% | -0.49% | 1.15x | 6.1 | 2026-12-14T19:57:24.863839+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 6 | LTC/USD | 40.35 | 51.505 | 59.314 | +0.82% | -0.72% | 0.58x | 2.5 | 2026-12-14T19:57:24.863839+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.278302 | 42.690 | 42.484 | +0.76% | +0.12% | 0.96x | 0.9 | 2026-12-14T19:57:24.863839+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 8 | FIGHT/USD | 0.0393 | 41.024 | 40.549 | +3.91% | +1.20% | 0.45x | 40.7 | 2026-12-14T19:57:24.863839+00:00 | Not calibrated | WEAK 36/100 | EXTREME 97/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.09361 | 38.787 | 40.853 | +0.71% | -0.26% | 0.92x | 11.8 | 2026-12-14T19:57:24.863839+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.07048 | 36.266 | 35.147 | +0.50% | -0.01% | 1.12x | 7.1 | 2026-12-14T19:57:24.863839+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 79.169 | 0.04114 | -0.56% | 0.53x |
| 2 | CRO/USD | 70.014 | 0.03667 | +0.05% | 1.15x |
| 3 | HYPE/USD | 62.278 | 62.23 | -0.34% | 1.94x |
| 4 | LTC/USD | 59.314 | 40.35 | -0.72% | 0.58x |
| 5 | TAO/USD | 55.104 | 148.9429 | -0.49% | 1.15x |
| 6 | TRUMP/USD | 48.661 | 0.7588 | +0.01% | 1.92x |
| 7 | TRX/USD | 42.484 | 0.278302 | +0.12% | 0.96x |
| 8 | ALGO/USD | 40.853 | 0.09361 | -0.26% | 0.92x |
| 9 | FIGHT/USD | 40.549 | 0.0393 | +1.20% | 0.45x |
| 10 | CC/USD | 35.147 | 0.07048 | -0.01% | 1.12x |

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

- Persisted scans: 4152; predictions: 39980; observations: 2511850.
- Matured sampled outcomes across 1/6/24/48h: 118829; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49378259970 · **Generation:** 4152 · **Legacy run:** 49378259970
**Main quote time:** 2026-12-14T19:57:33.614635+00:00 · **Legacy report time:** 2026-12-14T19:57:58.323015+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CRO/USD ⭐ | 0.03667 | 71.82 | +0.05% | 1.15x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 2 | STRK/USD | 0.04114 | 71.66 | -0.56% | 0.53x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 3 | HYPE/USD | 62.23 | 70.04 | -0.34% | 1.94x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | TRUMP/USD | 0.7588 | 57.88 | +0.01% | 1.92x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 5 | TAO/USD | 148.9429 | 54.16 | -0.49% | 1.15x | WEAK 37/100 | HIGH 68/100 | Watch |
| 6 | LTC/USD | 40.35 | 51.51 | -0.72% | 0.58x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | TRX/USD | 0.278302 | 42.69 | +0.12% | 0.96x | WEAK 41/100 | HIGH 62/100 | Watch |
| 8 | FIGHT/USD | 0.0393 | 41.02 | +1.20% | 0.45x | WEAK 36/100 | EXTREME 97/100 | Do nothing |
| 9 | ALGO/USD | 0.09361 | 38.79 | -0.26% | 0.92x | WEAK 19/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | CC/USD | 0.07048 | 36.27 | -0.01% | 1.12x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CRO/USD ⭐ | 0.03667 | 72.67 | +0.05% | 1.15x | 3931 | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** CRO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
