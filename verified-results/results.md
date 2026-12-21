# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T08:37:53.640211+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50761314141
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** de27bc2f0dae683a6b94ef936dbffba2b2beca60 (atomic ledger/results publication)
**Ledger generation:** 4863 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 169.8933 | 68.559 | 51.325 | +0.33% | +0.45% | 8.82x | 7.4 | 2026-12-21T08:37:47.750530+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | GEN/USD | 0.02716 | 56.896 | 65.298 | +6.84% | -1.02% | 0.67x | 25.8 | 2026-12-21T08:37:47.750530+00:00 | Not calibrated | WEAK 23/100 | EXTREME 97/100 | Do nothing | WATCH |
| 3 | SKY/USD | 0.04528 | 50.272 | 39.107 | +1.57% | -0.77% | 8.64x | 6.6 | 2026-12-21T08:37:47.750530+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | DCR/USD | 7.506 | 48.712 | 36.060 | +0.85% | +0.68% | 1.93x | 2.7 | 2026-12-21T08:37:47.750530+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 5 | INJ/USD | 5.047 | 48.503 | 52.191 | +3.00% | +0.24% | 0.51x | 9.9 | 2026-12-21T08:37:47.750530+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.8138 | 35.678 | 35.873 | +1.22% | -0.09% | 1.03x | 12.4 | 2026-12-21T08:37:47.750530+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | UNI/USD | 4.4382 | 35.671 | 41.185 | +0.69% | +0.32% | 0.29x | 6.5 | 2026-12-21T08:37:47.750530+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | AUD/USD | 0.64803 | 35.470 | 37.581 | +0.26% | +0.07% | 0.75x | 0.8 | 2026-12-21T08:37:47.750530+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 9 | AKE/USD | 0.00039995 | 25.983 | 18.341 | +1.00% | +0.64% | 1.45x | 41.5 | 2026-12-21T08:37:47.750530+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GEN/USD | 65.298 | 0.02716 | -1.02% | 0.67x |
| 2 | INJ/USD | 52.191 | 5.047 | +0.24% | 0.51x |
| 3 | TAO/USD | 51.325 | 169.8933 | +0.45% | 8.82x |
| 4 | UNI/USD | 41.185 | 4.4382 | +0.32% | 0.29x |
| 5 | SKY/USD | 39.107 | 0.04528 | -0.77% | 8.64x |
| 6 | AUD/USD | 37.581 | 0.64803 | +0.07% | 0.75x |
| 7 | DCR/USD | 36.060 | 7.506 | +0.68% | 1.93x |
| 8 | PIEVERSE/USD | 35.873 | 3.8138 | -0.09% | 1.03x |
| 9 | AKE/USD | 18.341 | 0.00039995 | +0.64% | 1.45x |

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

- Persisted scans: 4863; predictions: 47685; observations: 2938373.
- Matured sampled outcomes across 1/6/24/48h: 140735; gap abstentions: 47031. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50761314141 · **Generation:** 4863 · **Legacy run:** 50761314141
**Main quote time:** 2026-12-21T08:37:53.640211+00:00 · **Legacy report time:** 2026-12-21T08:38:38.638209+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 169.8933 | 68.56 | +0.45% | 8.82x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | GEN/USD | 0.02716 | 56.90 | -1.02% | 0.67x | WEAK 23/100 | EXTREME 97/100 | Do nothing |
| 3 | SKY/USD | 0.04528 | 50.27 | -0.77% | 8.64x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 4 | DCR/USD ⭐ | 7.506 | 48.71 | +0.68% | 1.93x | STRONG 79/100 | HIGH 67/100 | Consider small entry |
| 5 | INJ/USD | 5.047 | 48.50 | +0.24% | 0.51x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 6 | PIEVERSE/USD | 3.8138 | 35.68 | -0.09% | 1.03x | WEAK 23/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | UNI/USD | 4.4382 | 35.67 | +0.32% | 0.29x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | AUD/USD | 0.64803 | 35.47 | +0.07% | 0.75x | WEAK 38/100 | HIGH 67/100 | Watch |
| 9 | AKE/USD ⭐ | 0.00039995 | 25.98 | +0.64% | 1.45x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 169.8033 | 50.57 | +0.45% | 8.82x | 7739 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 2 | DCR/USD ⭐ | 7.528 | 42.33 | +0.68% | 1.93x | 2895 | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 3 | AKE/USD ⭐ | 0.00039995 | 38.97 | +0.64% | 1.45x | 6007 | MODERATE 59/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** TAO/USD, DCR/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
