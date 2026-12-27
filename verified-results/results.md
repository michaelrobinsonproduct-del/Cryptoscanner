# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T14:13:36.271999+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52119922794
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a8b8253ff7975a1d61bac8e99e9d1adab88c326a (atomic ledger/results publication)
**Ledger generation:** 5578 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 807.93 | 65.270 | 56.136 | +0.53% | +0.49% | 1.67x | 5.2 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 2 | UNI/USD | 4.6191 | 59.804 | 52.305 | +1.65% | +0.63% | 1.43x | 6.7 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XBT/USD | 49754.5 | 56.448 | 61.471 | +0.93% | +0.36% | 0.32x | 0.0 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ETH/USD | 1592.03 | 55.146 | 60.479 | +0.88% | +0.43% | 0.25x | 1.4 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 60.37 | 53.443 | 59.429 | +0.75% | +0.33% | 0.23x | 1.7 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CC/USD | 0.09071 | 49.900 | 35.562 | +0.48% | -0.13% | 6.61x | 3.3 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03894 | 48.233 | 49.292 | +1.56% | -0.18% | 0.98x | 2.6 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | LTC/USD | 42.72 | 46.394 | 52.540 | +1.28% | +0.21% | 0.28x | 4.7 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 186.8871 | 46.316 | 54.088 | +0.64% | -0.14% | 0.29x | 10.8 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5741 | 40.572 | 45.964 | +0.68% | +0.30% | 0.31x | 3.5 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 7.8604 | 37.300 | 40.282 | +0.56% | +0.34% | 0.53x | 4.4 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | STRK/USD | 0.06122 | 35.947 | 31.635 | +0.34% | -0.11% | 1.49x | 19.6 | 2026-12-27T14:13:28.053941+00:00 | Not calibrated | WEAK 33/100 | HIGH 67/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 61.471 | 49754.5 | +0.36% | 0.32x |
| 2 | ETH/USD | 60.479 | 1592.03 | +0.43% | 0.25x |
| 3 | SOL/USD | 59.429 | 60.37 | +0.33% | 0.23x |
| 4 | ZEC/USD | 56.136 | 807.93 | +0.49% | 1.67x |
| 5 | TAO/USD | 54.088 | 186.8871 | -0.14% | 0.29x |
| 6 | LTC/USD | 52.540 | 42.72 | +0.21% | 0.28x |
| 7 | UNI/USD | 52.305 | 4.6191 | +0.63% | 1.43x |
| 8 | NIGHT/USD | 49.292 | 0.03894 | -0.18% | 0.98x |
| 9 | SUI/USD | 45.964 | 0.5741 | +0.30% | 0.31x |
| 10 | LINK/USD | 40.282 | 7.8604 | +0.34% | 0.53x |
| 11 | CC/USD | 35.562 | 0.09071 | -0.13% | 6.61x |
| 12 | STRK/USD | 31.635 | 0.06122 | -0.11% | 1.49x |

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

- Persisted scans: 5578; predictions: 53808; observations: 3368407.
- Matured sampled outcomes across 1/6/24/48h: 163130; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52119922794 · **Generation:** 5578 · **Legacy run:** 52119922794
**Main quote time:** 2026-12-27T14:13:36.271999+00:00 · **Legacy report time:** 2026-12-27T14:14:08.954435+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 807.93 | 65.27 | +0.49% | 1.67x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 4.6191 | 59.80 | +0.63% | 1.43x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD | 49754.5 | 56.45 | +0.36% | 0.32x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 4 | ETH/USD | 1592.03 | 55.15 | +0.43% | 0.25x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD | 60.37 | 53.44 | +0.33% | 0.23x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | CC/USD | 0.09071 | 49.90 | -0.13% | 6.61x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 7 | NIGHT/USD | 0.03894 | 48.23 | -0.18% | 0.98x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 8 | LTC/USD | 42.72 | 46.39 | +0.21% | 0.28x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 186.8871 | 46.32 | -0.14% | 0.29x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | SUI/USD | 0.5741 | 40.57 | +0.30% | 0.31x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 7.8604 | 37.30 | +0.34% | 0.53x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | STRK/USD | 0.06122 | 35.95 | -0.11% | 1.49x | WEAK 33/100 | HIGH 67/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.6191 | 53.92 | +0.63% | 1.43x | 6055 | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 807.56 | 52.83 | +0.49% | 1.67x | 14571 | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 3 | MON/USD | 0.00924 | 48.07 | +0.77% | 1.05x | 2883 | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ZEC/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
