# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T13:13:32.590859+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52527526218
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4d5049e2af592d3888ad4dd5b5b5eb2a28ccd519 (atomic ledger/results publication)
**Ledger generation:** 5806 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.822 | 105.716 | 90.767 | +5.74% | -0.01% | 3.79x | 8.8 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.09425 | 104.629 | 88.885 | +6.50% | +0.15% | 3.44x | 4.2 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | AKE/USD | 0.00039857 | 80.340 | 62.450 | +7.20% | +0.58% | 2.71x | 29.1 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | STRK/USD | 0.05654 | 73.261 | 53.964 | +3.74% | +2.58% | 1.64x | 23.0 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 5 | LTC/USD | 39.96 | 69.584 | 54.959 | +0.35% | -0.07% | 6.30x | 5.0 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10808 | 66.495 | 50.426 | +1.38% | +0.21% | 14.65x | 8.3 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2398 | 63.142 | 64.321 | +1.52% | -0.01% | 0.89x | 2.7 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ZEC/USD | 819.7 | 48.714 | 54.909 | +0.33% | -0.07% | 0.42x | 4.8 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.77e-06 | 48.185 | 38.288 | +0.43% | +0.05% | 1.96x | 2.7 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | MODERATE 59/100 | HIGH 60/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.003327 | 47.348 | 62.163 | +4.92% | -3.31% | 1.17x | 15.0 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.285678 | 41.256 | 40.926 | +0.49% | -0.05% | 1.06x | 0.7 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | ZAMA/USD | 0.02948 | 38.899 | 40.864 | +1.87% | -0.30% | 0.96x | 6.8 | 2026-12-29T13:13:25.791111+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.767 | 38.822 | -0.01% | 3.79x |
| 2 | CC/USD | 88.885 | 0.09425 | +0.15% | 3.44x |
| 3 | NEAR/USD | 64.321 | 2.2398 | -0.01% | 0.89x |
| 4 | AKE/USD | 62.450 | 0.00039857 | +0.58% | 2.71x |
| 5 | PENGU/USD | 62.163 | 0.003327 | -3.31% | 1.17x |
| 6 | LTC/USD | 54.959 | 39.96 | -0.07% | 6.30x |
| 7 | ZEC/USD | 54.909 | 819.7 | -0.07% | 0.42x |
| 8 | STRK/USD | 53.964 | 0.05654 | +2.58% | 1.64x |
| 9 | ALGO/USD | 50.426 | 0.10808 | +0.21% | 14.65x |
| 10 | TRX/USD | 40.926 | 0.285678 | -0.05% | 1.06x |
| 11 | ZAMA/USD | 40.864 | 0.02948 | -0.30% | 0.96x |
| 12 | PEPE/USD | 38.288 | 3.77e-06 | +0.05% | 1.96x |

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

- Persisted scans: 5806; predictions: 55754; observations: 3506248.
- Matured sampled outcomes across 1/6/24/48h: 169698; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52527526218 · **Generation:** 5806 · **Legacy run:** 52527526218
**Main quote time:** 2026-12-29T13:13:32.590859+00:00 · **Legacy report time:** 2026-12-29T13:14:14.390967+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 38.822 | 105.72 | -0.01% | 3.79x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | CC/USD ⭐ | 0.09425 | 104.63 | +0.15% | 3.44x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | AKE/USD ⭐ | 0.00039857 | 80.34 | +0.58% | 2.71x | STRONG 95/100 | VERY_HIGH 72/100 | Watch |
| 4 | STRK/USD ⭐ | 0.05654 | 73.26 | +2.58% | 1.64x | STRONG 82/100 | HIGH 67/100 | Consider small entry |
| 5 | LTC/USD | 39.96 | 69.58 | -0.07% | 6.30x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.10808 | 66.50 | +0.21% | 14.65x | STRONG 88/100 | HIGH 55/100 | Watch |
| 7 | NEAR/USD | 2.2398 | 63.14 | -0.01% | 0.89x | WEAK 37/100 | HIGH 68/100 | Watch |
| 8 | ZEC/USD | 819.7 | 48.71 | -0.07% | 0.42x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEPE/USD | 3.77e-06 | 48.19 | +0.05% | 1.96x | MODERATE 59/100 | HIGH 60/100 | Watch |
| 10 | PENGU/USD | 0.003327 | 47.35 | -3.31% | 1.17x | WEAK 29/100 | VERY_HIGH 83/100 | Do nothing |
| 11 | TRX/USD | 0.285678 | 41.26 | -0.05% | 1.06x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 12 | ZAMA/USD | 0.02948 | 38.90 | -0.30% | 0.96x | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09425 | 94.54 | +0.15% | 3.44x | 13305 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD ⭐ | 0.05694 | 85.92 | +2.58% | 1.64x | 6775 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 3 | AKE/USD ⭐ | 0.00039857 | 79.76 | +0.58% | 2.71x | 6105 | STRONG 95/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** CC/USD, AKE/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
