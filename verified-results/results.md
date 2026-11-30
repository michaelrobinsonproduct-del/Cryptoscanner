# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T09:09:49.642446+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46387166241
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 04188bf0dde5aa5184ff25d2f48d67d601fe5374 (atomic ledger/results publication)
**Ledger generation:** 2424 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 4.1471 | 84.541 | 68.599 | +8.58% | +1.85% | 1.67x | 28.9 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | SKY/USD | 0.04918 | 66.387 | 63.091 | +4.97% | +0.89% | 0.88x | 10.2 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.0771 | 61.542 | 71.834 | +6.70% | -0.32% | 0.13x | 15.6 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | NEAR/USD | 2.9856 | 59.013 | 62.297 | +1.07% | -0.19% | 0.77x | 0.3 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 5 | AKT/USD | 0.4876 | 57.239 | 48.343 | +3.26% | +0.97% | 1.40x | 12.3 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 6 | HYPE/USD | 66.57 | 56.006 | 61.580 | +1.05% | +0.18% | 0.35x | 1.5 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.522e-06 | 52.824 | 52.193 | +1.47% | +0.11% | 1.01x | 2.8 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 8 | BAT/USD | 0.07468 | 52.093 | 38.029 | +1.56% | -0.19% | 9.29x | 8.0 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | RE/USD | 0.22088 | 46.730 | 57.038 | +11.30% | -0.58% | 0.26x | 38.1 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | WEAK 13/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | XLM/USD | 0.122362 | 45.616 | 47.149 | +0.28% | +0.22% | 0.73x | 2.4 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | MON/USD | 0.00925 | 45.275 | 30.817 | +0.43% | -0.11% | 6.67x | 10.8 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | PONS/USD | 0.1205 | 40.261 | 33.084 | +0.75% | +1.17% | 1.13x | 8.3 | 2026-11-30T09:09:40.134621+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 71.834 | 0.0771 | -0.32% | 0.13x |
| 2 | PIEVERSE/USD | 68.599 | 4.1471 | +1.85% | 1.67x |
| 3 | SKY/USD | 63.091 | 0.04918 | +0.89% | 0.88x |
| 4 | NEAR/USD | 62.297 | 2.9856 | -0.19% | 0.77x |
| 5 | HYPE/USD | 61.580 | 66.57 | +0.18% | 0.35x |
| 6 | RE/USD | 57.038 | 0.22088 | -0.58% | 0.26x |
| 7 | PEPE/USD | 52.193 | 3.522e-06 | +0.11% | 1.01x |
| 8 | AKT/USD | 48.343 | 0.4876 | +0.97% | 1.40x |
| 9 | XLM/USD | 47.149 | 0.122362 | +0.22% | 0.73x |
| 10 | BAT/USD | 38.029 | 0.07468 | -0.19% | 9.29x |
| 11 | PONS/USD | 33.084 | 0.1205 | +1.17% | 1.13x |
| 12 | MON/USD | 30.817 | 0.00925 | -0.11% | 6.67x |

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

- Persisted scans: 2424; predictions: 21435; observations: 1468628.
- Matured sampled outcomes across 1/6/24/48h: 55286; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46387166241 · **Generation:** 2424 · **Legacy run:** 46387166241
**Main quote time:** 2026-11-30T09:09:49.642446+00:00 · **Legacy report time:** 2026-11-30T09:10:49.300694+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 4.1471 | 84.54 | +1.85% | 1.67x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04918 | 66.39 | +0.89% | 0.88x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 3 | USELESS/USD | 0.0771 | 61.54 | -0.32% | 0.13x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 4 | NEAR/USD | 2.9856 | 59.01 | -0.19% | 0.77x | WEAK 35/100 | HIGH 68/100 | Watch |
| 5 | AKT/USD | 0.4876 | 57.24 | +0.97% | 1.40x | MODERATE 69/100 | HIGH 66/100 | Watch |
| 6 | HYPE/USD | 66.57 | 56.01 | +0.18% | 0.35x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | PEPE/USD | 3.522e-06 | 52.82 | +0.11% | 1.01x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 8 | BAT/USD | 0.07468 | 52.09 | -0.19% | 9.29x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 9 | RE/USD | 0.22088 | 46.73 | -0.58% | 0.26x | WEAK 13/100 | EXTREME 100/100 | Do nothing |
| 10 | XLM/USD | 0.122362 | 45.62 | +0.22% | 0.73x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | MON/USD | 0.00925 | 45.27 | -0.11% | 6.67x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 12 | PONS/USD | 0.1205 | 40.26 | +1.17% | 1.13x | MODERATE 55/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04879 | 82.87 | +2.18% | 2.08x | 4100 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | PIEVERSE/USD ⭐ | 4.1213 | 74.90 | +1.39% | 1.27x | 2021 | STRONG 72/100 | HIGH 67/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
