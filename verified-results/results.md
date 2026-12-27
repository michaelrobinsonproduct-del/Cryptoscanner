# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T21:56:41.912605+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52176634307
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4d0a34bad6635dee6e29c3b78edd965bd5ca843a (atomic ledger/results publication)
**Ledger generation:** 5610 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 401.33 | 77.991 | 71.624 | +3.14% | -0.09% | 1.68x | 10.7 | 2026-12-27T21:56:34.462595+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.72143 | 72.973 | 73.082 | +4.69% | +0.09% | 0.95x | 6.0 | 2026-12-27T21:56:34.462595+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.003356 | 65.701 | 76.903 | +7.25% | -0.86% | 0.31x | 11.9 | 2026-12-27T21:56:34.462595+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | SOL/USD | 60.22 | 61.858 | 57.674 | +0.50% | +0.02% | 1.41x | 1.7 | 2026-12-27T21:56:34.462595+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 69.82 | 59.802 | 56.511 | +0.47% | +0.09% | 1.29x | 1.4 | 2026-12-27T21:56:34.462595+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03946 | 58.136 | 64.027 | +2.92% | -0.13% | 0.47x | 2.5 | 2026-12-27T21:56:34.462595+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XBT/USD | 49619.2 | 53.971 | 59.549 | +0.65% | +0.19% | 0.35x | 0.0 | 2026-12-27T21:56:34.462595+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1584.57 | 53.765 | 57.829 | +0.41% | +0.06% | 0.57x | 0.1 | 2026-12-27T21:56:34.462595+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | UNI/USD | 4.5596 | 43.409 | 41.786 | +0.34% | -0.13% | 1.23x | 6.6 | 2026-12-27T21:56:34.462595+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | SKY/USD | 0.04423 | 27.438 | 30.230 | +0.29% | -0.16% | 0.80x | 6.8 | 2026-12-27T21:56:34.462595+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 76.903 | 0.003356 | -0.86% | 0.31x |
| 2 | DGAI/USD | 73.082 | 0.72143 | +0.09% | 0.95x |
| 3 | XMR/USD | 71.624 | 401.33 | -0.09% | 1.68x |
| 4 | NIGHT/USD | 64.027 | 0.03946 | -0.13% | 0.47x |
| 5 | XBT/USD | 59.549 | 49619.2 | +0.19% | 0.35x |
| 6 | ETH/USD | 57.829 | 1584.57 | +0.06% | 0.57x |
| 7 | SOL/USD | 57.674 | 60.22 | +0.02% | 1.41x |
| 8 | HYPE/USD | 56.511 | 69.82 | +0.09% | 1.29x |
| 9 | UNI/USD | 41.786 | 4.5596 | -0.13% | 1.23x |
| 10 | SKY/USD | 30.230 | 0.04423 | -0.16% | 0.80x |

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

- Persisted scans: 5610; predictions: 54187; observations: 3387735.
- Matured sampled outcomes across 1/6/24/48h: 164422; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52176634307 · **Generation:** 5610 · **Legacy run:** 52176634307
**Main quote time:** 2026-12-27T21:56:41.912605+00:00 · **Legacy report time:** 2026-12-27T21:57:10.426356+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 401.33 | 77.99 | -0.09% | 1.68x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 2 | DGAI/USD | 0.72143 | 72.97 | +0.09% | 0.95x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 3 | PUMP/USD | 0.003356 | 65.70 | -0.86% | 0.31x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | SOL/USD | 60.22 | 61.86 | +0.02% | 1.41x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD ⭐ | 69.82 | 59.80 | +0.09% | 1.29x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD | 0.03946 | 58.14 | -0.13% | 0.47x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XBT/USD | 49619.2 | 53.97 | +0.19% | 0.35x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1584.57 | 53.77 | +0.06% | 0.57x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | UNI/USD | 4.5596 | 43.41 | -0.13% | 1.23x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 10 | SKY/USD | 0.04423 | 27.44 | -0.16% | 0.80x | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.82 | 55.58 | +0.09% | 1.29x | 6127 | MODERATE 63/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
