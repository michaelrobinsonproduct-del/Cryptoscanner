# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T22:23:21.056324+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52626137372
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6959e9321ca0807f8b16c8a4c93288c3d27583c2 (atomic ledger/results publication)
**Ledger generation:** 5859 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 883.32 | 111.759 | 98.358 | +8.11% | +1.97% | 1.36x | 3.3 | 2026-12-29T22:23:12.763874+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11386 | 89.486 | 98.683 | +6.80% | -0.42% | 0.29x | 2.6 | 2026-12-29T22:23:12.763874+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05791 | 87.334 | 87.919 | +6.26% | -0.12% | 1.00x | 3.5 | 2026-12-29T22:23:12.763874+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 4 | CAP/USD | 0.103691 | 73.620 | 57.824 | +3.91% | +0.16% | 4.04x | 5.7 | 2026-12-29T22:23:12.763874+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 5 | BASED/USD | 0.06095 | 62.688 | 68.140 | +9.37% | -0.07% | 0.49x | 18.0 | 2026-12-29T22:23:12.763874+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | LTC/USD | 39.92 | 56.633 | 50.955 | +0.25% | +0.50% | 1.32x | 2.5 | 2026-12-29T22:23:12.763874+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XMR/USD | 394.57 | 48.807 | 45.067 | +0.35% | +0.01% | 1.37x | 4.8 | 2026-12-29T22:23:12.763874+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ICP/USD | 1.413 | 44.748 | 32.149 | +0.36% | +0.71% | 1.90x | 7.1 | 2026-12-29T22:23:12.763874+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TRX/USD | 0.286456 | 34.846 | 41.747 | +0.76% | +0.05% | 0.28x | 2.0 | 2026-12-29T22:23:12.763874+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 98.683 | 0.11386 | -0.42% | 0.29x |
| 2 | ZEC/USD | 98.358 | 883.32 | +1.97% | 1.36x |
| 3 | STRK/USD | 87.919 | 0.05791 | -0.12% | 1.00x |
| 4 | BASED/USD | 68.140 | 0.06095 | -0.07% | 0.49x |
| 5 | CAP/USD | 57.824 | 0.103691 | +0.16% | 4.04x |
| 6 | LTC/USD | 50.955 | 39.92 | +0.50% | 1.32x |
| 7 | XMR/USD | 45.067 | 394.57 | +0.01% | 1.37x |
| 8 | TRX/USD | 41.747 | 0.286456 | +0.05% | 0.28x |
| 9 | ICP/USD | 32.149 | 1.413 | +0.71% | 1.90x |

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

- Persisted scans: 5859; predictions: 56363; observations: 3538296.
- Matured sampled outcomes across 1/6/24/48h: 171661; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52626137372 · **Generation:** 5859 · **Legacy run:** 52626137372
**Main quote time:** 2026-12-29T22:23:21.056324+00:00 · **Legacy report time:** 2026-12-29T22:23:52.210923+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 883.32 | 111.76 | +1.97% | 1.36x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD | 0.11386 | 89.49 | -0.42% | 0.29x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD | 0.05791 | 87.33 | -0.12% | 1.00x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 4 | CAP/USD ⭐ | 0.103691 | 73.62 | +0.16% | 4.04x | STRONG 92/100 | HIGH 60/100 | Watch |
| 5 | BASED/USD | 0.06095 | 62.69 | -0.07% | 0.49x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 6 | LTC/USD | 39.92 | 56.63 | +0.50% | 1.32x | STRONG 73/100 | HIGH 55/100 | Watch |
| 7 | XMR/USD | 394.57 | 48.81 | +0.01% | 1.37x | MODERATE 59/100 | HIGH 55/100 | Watch |
| 8 | ICP/USD | 1.413 | 44.75 | +0.71% | 1.90x | MODERATE 67/100 | HIGH 60/100 | Watch |
| 9 | TRX/USD | 0.286456 | 34.85 | +0.05% | 0.28x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 882.51 | 92.33 | +1.97% | 1.36x | 47087 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PONS/USD | 0.1226 | 83.11 | +1.50% | 4.37x | 2742 | STRONG 92/100 | VERY_HIGH 73/100 | Watch |
| 3 | CAP/USD ⭐ | 0.103865 | 82.74 | +0.16% | 4.04x | 4988 | STRONG 96/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ZEC/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
