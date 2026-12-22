# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T08:38:38.582172+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51012023599
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 59c691979b04860daecc9c3364f8991bc1cd81fe (atomic ledger/results publication)
**Ledger generation:** 4994 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 45500 | 74.587 | 61.636 | +1.12% | +0.82% | 1.88x | 2.4 | 2026-12-22T08:38:30.619144+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ONDO/USD | 0.15453 | 73.987 | 82.287 | +4.64% | -0.82% | 0.58x | 10.4 | 2026-12-22T08:38:30.619144+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.73292 | 67.905 | 65.350 | +4.04% | +0.63% | 0.94x | 13.3 | 2026-12-22T08:38:30.619144+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 4 | CC/USD | 0.08363 | 60.482 | 62.085 | +4.20% | +0.49% | 0.59x | 8.4 | 2026-12-22T08:38:30.619144+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | DCR/USD | 7.448 | 53.059 | 43.896 | +2.03% | +0.26% | 1.79x | 2.7 | 2026-12-22T08:38:30.619144+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 6 | BCH/USD | 178.26 | 41.616 | 41.647 | +1.03% | +0.91% | 0.54x | 7.3 | 2026-12-22T08:38:30.619144+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PROS/USD | 0.6688 | 34.090 | 18.641 | +0.44% | +0.09% | 2.70x | 31.5 | 2026-12-22T08:38:30.619144+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 82.287 | 0.15453 | -0.82% | 0.58x |
| 2 | DGAI/USD | 65.350 | 0.73292 | +0.63% | 0.94x |
| 3 | CC/USD | 62.085 | 0.08363 | +0.49% | 0.59x |
| 4 | XBT/USD | 61.636 | 45500 | +0.82% | 1.88x |
| 5 | DCR/USD | 43.896 | 7.448 | +0.26% | 1.79x |
| 6 | BCH/USD | 41.647 | 178.26 | +0.91% | 0.54x |
| 7 | PROS/USD | 18.641 | 0.6688 | +0.09% | 2.70x |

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

- Persisted scans: 4994; predictions: 48589; observations: 3017487.
- Matured sampled outcomes across 1/6/24/48h: 142416; gap abstentions: 48722. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 997 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51012023599 · **Generation:** 4994 · **Legacy run:** 51012023599
**Main quote time:** 2026-12-22T08:38:38.582172+00:00 · **Legacy report time:** 2026-12-22T08:39:30.052426+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 45500 | 74.59 | +0.82% | 1.88x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD | 0.15453 | 73.99 | -0.82% | 0.58x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 3 | DGAI/USD | 0.73292 | 67.91 | +0.63% | 0.94x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 4 | CC/USD | 0.08363 | 60.48 | +0.49% | 0.59x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | DCR/USD ⭐ | 7.448 | 53.06 | +0.26% | 1.79x | STRONG 82/100 | HIGH 67/100 | Consider small entry |
| 6 | BCH/USD | 178.26 | 41.62 | +0.91% | 0.54x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 7 | PROS/USD | 0.6688 | 34.09 | +0.09% | 2.70x | MODERATE 52/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 45451 | 70.04 | +0.82% | 1.88x | 160660 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 2 | FUN/USD | 0.00874 | 65.73 | +1.04% | 2.17x | 3934 | STRONG 78/100 | VERY_HIGH 79/100 | Watch |
| 3 | DCR/USD ⭐ | 7.446 | 57.49 | +0.26% | 1.79x | 3079 | STRONG 84/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** XBT/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
