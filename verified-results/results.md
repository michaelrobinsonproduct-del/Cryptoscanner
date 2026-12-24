# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T09:37:16.615128+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51555863729
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 28824baedaec7e2bd5b9a789b3bd3a6ef88217e4 (atomic ledger/results publication)
**Ledger generation:** 5259 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 742.57 | 94.087 | 82.838 | +4.33% | +2.03% | 1.11x | 5.0 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ETH/USD | 1569.14 | 90.295 | 74.804 | +2.92% | +0.10% | 2.58x | 1.3 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 3 | INJ/USD | 5.274 | 83.097 | 69.802 | +5.56% | -0.34% | 2.91x | 5.7 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 4 | STRK/USD | 0.0585 | 82.332 | 68.901 | +6.29% | +2.00% | 1.34x | 29.1 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1306 | 81.977 | 68.505 | +3.65% | -0.31% | 3.12x | 7.7 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 60.45 | 79.614 | 69.437 | +2.18% | +0.25% | 1.89x | 1.7 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PUMP/USD | 0.002978 | 79.080 | 82.829 | +6.66% | +0.61% | 0.32x | 10.1 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | VVV/USD | 33.894 | 78.274 | 83.155 | +4.61% | -0.02% | 0.52x | 8.2 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XBT/USD | 48175 | 72.523 | 72.419 | +2.49% | +0.12% | 0.95x | 0.0 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79083 | 70.796 | 69.655 | +2.14% | +0.01% | 1.11x | 0.6 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.03785 | 68.271 | 69.151 | +3.87% | +0.03% | 0.90x | 2.6 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | HYPE/USD | 69.73 | 65.515 | 70.723 | +2.35% | +0.30% | 0.33x | 1.4 | 2026-12-24T09:37:08.808673+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 83.155 | 33.894 | -0.02% | 0.52x |
| 2 | ZEC/USD | 82.838 | 742.57 | +2.03% | 1.11x |
| 3 | PUMP/USD | 82.829 | 0.002978 | +0.61% | 0.32x |
| 4 | ETH/USD | 74.804 | 1569.14 | +0.10% | 2.58x |
| 5 | XBT/USD | 72.419 | 48175 | +0.12% | 0.95x |
| 6 | HYPE/USD | 70.723 | 69.73 | +0.30% | 0.33x |
| 7 | INJ/USD | 69.802 | 5.274 | -0.34% | 2.91x |
| 8 | XRP/USD | 69.655 | 0.79083 | +0.01% | 1.11x |
| 9 | SOL/USD | 69.437 | 60.45 | +0.25% | 1.89x |
| 10 | NIGHT/USD | 69.151 | 0.03785 | +0.03% | 0.90x |
| 11 | STRK/USD | 68.901 | 0.0585 | +2.00% | 1.34x |
| 12 | ENA/USD | 68.505 | 0.1306 | -0.31% | 3.12x |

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

- Persisted scans: 5259; predictions: 50850; observations: 3175990.
- Matured sampled outcomes across 1/6/24/48h: 150206; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51555863729 · **Generation:** 5259 · **Legacy run:** 51555863729
**Main quote time:** 2026-12-24T09:37:16.615128+00:00 · **Legacy report time:** 2026-12-24T09:38:06.415766+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 742.57 | 94.09 | +2.03% | 1.11x | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD ⭐ | 1569.14 | 90.30 | +0.10% | 2.58x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | INJ/USD | 5.274 | 83.10 | -0.34% | 2.91x | STRONG 72/100 | HIGH 66/100 | Watch |
| 4 | STRK/USD ⭐ | 0.0585 | 82.33 | +2.00% | 1.34x | STRONG 86/100 | HIGH 67/100 | Watch |
| 5 | ENA/USD | 0.1306 | 81.98 | -0.31% | 3.12x | STRONG 71/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD ⭐ | 60.45 | 79.61 | +0.25% | 1.89x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | PUMP/USD | 0.002978 | 79.08 | +0.61% | 0.32x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 8 | VVV/USD | 33.894 | 78.27 | -0.02% | 0.52x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | XBT/USD | 48175 | 72.52 | +0.12% | 0.95x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 10 | XRP/USD | 0.79083 | 70.80 | +0.01% | 1.11x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 11 | NIGHT/USD | 0.03785 | 68.27 | +0.03% | 0.90x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 12 | HYPE/USD | 69.73 | 65.51 | +0.30% | 0.33x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 742.19 | 97.64 | +2.03% | 1.11x | 37619 | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD ⭐ | 1568.87 | 92.23 | +0.10% | 2.58x | 45206 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD ⭐ | 0.05924 | 83.11 | +2.00% | 1.34x | 5413 | STRONG 87/100 | HIGH 67/100 | Watch |
| 4 | SOL/USD ⭐ | 60.46 | 79.38 | +0.25% | 1.89x | 30352 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, ETH/USD, STRK/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
