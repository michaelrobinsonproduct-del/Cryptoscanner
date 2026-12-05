# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T11:25:14.422563+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47513878293
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** a92ff20d669b6a3c286bfd5f296bc6972b68399c (atomic ledger/results publication)
**Ledger generation:** 3119 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | EVAA/USD | 0.4833 | 83.666 | 63.291 | +4.50% | +3.03% | 1.52x | 4.1 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | VVV/USD | 22.755 | 79.212 | 86.287 | +5.25% | +0.19% | 0.20x | 11.0 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.36742 | 76.913 | 76.792 | +7.92% | +0.95% | 0.54x | 16.1 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | CT/USD | 0.1326 | 73.098 | 72.662 | +6.85% | +1.45% | 0.32x | 7.6 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | BILL/USD | 0.003443 | 72.062 | 70.462 | +8.27% | +0.85% | 0.74x | 14.5 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.83416 | 65.021 | 66.287 | +3.82% | -0.07% | 0.91x | 9.1 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XLM/USD | 0.106152 | 63.826 | 67.915 | +2.32% | +0.60% | 0.29x | 6.7 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TON/USD | 0.721 | 58.167 | 67.227 | +4.95% | -0.41% | 0.30x | 13.9 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | UNI/USD | 3.7843 | 57.054 | 63.913 | +1.76% | +0.37% | 0.13x | 6.9 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TAO/USD | 145.4706 | 53.338 | 60.578 | +1.53% | +0.16% | 0.19x | 10.2 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.74014 | 50.961 | 56.671 | +0.65% | -0.02% | 0.44x | 5.8 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BNB/USD | 433.67 | 49.241 | 56.950 | +0.92% | -0.05% | 0.26x | 9.0 | 2026-12-05T11:25:05.799188+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 86.287 | 22.755 | +0.19% | 0.20x |
| 2 | ASTER/USD | 76.792 | 0.36742 | +0.95% | 0.54x |
| 3 | CT/USD | 72.662 | 0.1326 | +1.45% | 0.32x |
| 4 | BILL/USD | 70.462 | 0.003443 | +0.85% | 0.74x |
| 5 | XLM/USD | 67.915 | 0.106152 | +0.60% | 0.29x |
| 6 | TON/USD | 67.227 | 0.721 | -0.41% | 0.30x |
| 7 | DGAI/USD | 66.287 | 0.83416 | -0.07% | 0.91x |
| 8 | UNI/USD | 63.913 | 3.7843 | +0.37% | 0.13x |
| 9 | EVAA/USD | 63.291 | 0.4833 | +3.03% | 1.52x |
| 10 | TAO/USD | 60.578 | 145.4706 | +0.16% | 0.19x |
| 11 | BNB/USD | 56.950 | 433.67 | -0.05% | 0.26x |
| 12 | XRP/USD | 56.671 | 0.74014 | -0.02% | 0.44x |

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

- Persisted scans: 3119; predictions: 28427; observations: 1891579.
- Matured sampled outcomes across 1/6/24/48h: 78506; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47513878293 · **Generation:** 3119 · **Legacy run:** 47513878293
**Main quote time:** 2026-12-05T11:25:14.422563+00:00 · **Legacy report time:** 2026-12-05T11:25:42.708204+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | EVAA/USD ⭐ | 0.4833 | 83.67 | +3.03% | 1.52x | STRONG 97/100 | VERY_HIGH 70/100 | Watch |
| 2 | VVV/USD | 22.755 | 79.21 | +0.19% | 0.20x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 3 | ASTER/USD | 0.36742 | 76.91 | +0.95% | 0.54x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 4 | CT/USD | 0.1326 | 73.10 | +1.45% | 0.32x | MODERATE 67/100 | VERY_HIGH 82/100 | Watch |
| 5 | BILL/USD | 0.003443 | 72.06 | +0.85% | 0.74x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 6 | DGAI/USD | 0.83416 | 65.02 | -0.07% | 0.91x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | XLM/USD | 0.106152 | 63.83 | +0.60% | 0.29x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 8 | TON/USD | 0.721 | 58.17 | -0.41% | 0.30x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | UNI/USD | 3.7843 | 57.05 | +0.37% | 0.13x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | TAO/USD | 145.4706 | 53.34 | +0.16% | 0.19x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.74014 | 50.96 | -0.02% | 0.44x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BNB/USD | 433.67 | 49.24 | -0.05% | 0.26x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | EVAA/USD ⭐ | 0.4827 | 89.14 | +3.03% | 1.52x | 21771 | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 2 | MEGA/USD | 0.03551 | 68.74 | +0.94% | 2.24x | 2075 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** EVAA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
