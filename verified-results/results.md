# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T06:00:55.949058+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52911849176
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d89b5cf0e0a1178a79aed91120e856c0c982e55f (atomic ledger/results publication)
**Ledger generation:** 6022 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10395 | 121.591 | 99.519 | +6.80% | +1.41% | 2.95x | 1.0 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DASH/USD | 36.44 | 98.270 | 93.127 | +6.50% | +0.04% | 1.49x | 13.7 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 1046.49 | 97.588 | 97.419 | +7.51% | +0.92% | 0.56x | 5.2 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 69.92 | 94.950 | 93.955 | +5.67% | +0.16% | 1.02x | 1.4 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 5 | LIGHTER/USD | 2.532 | 84.061 | 79.020 | +5.24% | -0.12% | 1.56x | 7.9 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1653.44 | 79.396 | 80.213 | +3.69% | +0.37% | 0.73x | 1.3 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 51370.9 | 79.311 | 74.939 | +2.85% | +0.35% | 1.26x | 0.0 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.00367 | 78.544 | 85.079 | +5.40% | +0.19% | 0.25x | 8.2 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LTC/USD | 41.44 | 78.126 | 74.895 | +3.19% | +0.41% | 1.12x | 4.8 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.003733 | 75.889 | 77.106 | +5.10% | +0.00% | 0.88x | 8.0 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XLM/USD | 0.11008 | 75.218 | 66.604 | +1.66% | +0.29% | 1.71x | 0.1 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XDG/USD | 0.0481997 | 71.387 | 71.162 | +2.48% | +0.42% | 0.81x | 0.5 | 2026-12-31T06:00:49.570342+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.519 | 0.10395 | +1.41% | 2.95x |
| 2 | ZEC/USD | 97.419 | 1046.49 | +0.92% | 0.56x |
| 3 | HYPE/USD | 93.955 | 69.92 | +0.16% | 1.02x |
| 4 | DASH/USD | 93.127 | 36.44 | +0.04% | 1.49x |
| 5 | PUMP/USD | 85.079 | 0.00367 | +0.19% | 0.25x |
| 6 | ETH/USD | 80.213 | 1653.44 | +0.37% | 0.73x |
| 7 | LIGHTER/USD | 79.020 | 2.532 | -0.12% | 1.56x |
| 8 | PENGU/USD | 77.106 | 0.003733 | +0.00% | 0.88x |
| 9 | XBT/USD | 74.939 | 51370.9 | +0.35% | 1.26x |
| 10 | LTC/USD | 74.895 | 41.44 | +0.41% | 1.12x |
| 11 | XDG/USD | 71.162 | 0.0481997 | +0.42% | 0.81x |
| 12 | XLM/USD | 66.604 | 0.11008 | +0.29% | 1.71x |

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

- Persisted scans: 6022; predictions: 58284; observations: 3636847.
- Matured sampled outcomes across 1/6/24/48h: 178767; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1200 (sampled only; not a success-rate estimate).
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

**Writer:** 52911849176 · **Generation:** 6022 · **Legacy run:** 52911849176
**Main quote time:** 2026-12-31T06:00:55.949058+00:00 · **Legacy report time:** 2026-12-31T06:01:46.654509+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10395 | 121.59 | +1.41% | 2.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DASH/USD | 36.44 | 98.27 | +0.04% | 1.49x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 1046.49 | 97.59 | +0.92% | 0.56x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD ⭐ | 69.92 | 94.95 | +0.16% | 1.02x | STRONG 82/100 | HIGH 62/100 | Watch |
| 5 | LIGHTER/USD | 2.532 | 84.06 | -0.12% | 1.56x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1653.44 | 79.40 | +0.37% | 0.73x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD ⭐ | 51370.9 | 79.31 | +0.35% | 1.26x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | PUMP/USD | 0.00367 | 78.54 | +0.19% | 0.25x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | LTC/USD ⭐ | 41.44 | 78.13 | +0.41% | 1.12x | STRONG 84/100 | HIGH 62/100 | Watch |
| 10 | PENGU/USD | 0.003733 | 75.89 | +0.00% | 0.88x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 11 | XLM/USD | 0.11008 | 75.22 | +0.29% | 1.71x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 12 | XDG/USD | 0.0481997 | 71.39 | +0.42% | 0.81x | MODERATE 66/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10372 | 100.00 | +1.41% | 2.95x | 17037 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 70.03 | 94.84 | +0.16% | 1.02x | 16827 | STRONG 82/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD ⭐ | 51361 | 88.02 | +0.35% | 1.26x | 162524 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | LTC/USD ⭐ | 41.39 | 85.62 | +0.41% | 1.12x | 18887 | STRONG 88/100 | HIGH 62/100 | Watch |
| 5 | BNB/USD | 478 | 73.39 | +0.13% | 1.11x | 3470 | MODERATE 62/100 | HIGH 67/100 | Watch |

**Same-run overlap:** CC/USD, HYPE/USD, XBT/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
