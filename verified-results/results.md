# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T04:05:39.992962+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52445209405
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ca1814cf09368ac7f79159fdca6601eda5be8c06 (atomic ledger/results publication)
**Ledger generation:** 5752 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KMNO/USD | 0.01948 | 73.398 | 68.016 | +10.87% | +1.72% | 0.68x | 15.4 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | MODERATE 62/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | XBT/USD | 49131.6 | 73.375 | 57.323 | +0.33% | +0.21% | 2.67x | 0.0 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | UNI/USD | 4.8204 | 73.362 | 66.885 | +3.96% | +0.22% | 1.54x | 5.8 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1580.29 | 73.296 | 58.172 | +0.46% | +0.02% | 3.02x | 0.1 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | VVV/USD | 37.329 | 69.538 | 62.130 | +1.67% | +0.58% | 1.45x | 9.1 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.251 | 65.046 | 66.772 | +2.03% | -0.12% | 0.89x | 4.9 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.11124 | 59.670 | 68.141 | +4.34% | -0.59% | 0.45x | 10.8 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | AKE/USD | 0.00039382 | 58.611 | 63.943 | +5.93% | -1.68% | 1.31x | 18.3 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 9 | ZEC/USD | 828.42 | 58.133 | 62.887 | +1.39% | +0.62% | 0.21x | 3.7 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRAC/USD | 0.2322 | 54.113 | 62.888 | +5.83% | -0.26% | 0.25x | 17.3 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | WEAK 27/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | WLD/USD | 0.2543 | 52.377 | 52.891 | +3.04% | +0.04% | 0.93x | 3.9 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5623 | 52.234 | 60.032 | +1.13% | -0.12% | 0.28x | 3.6 | 2026-12-29T04:05:32.013142+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 68.141 | 0.11124 | -0.59% | 0.45x |
| 2 | KMNO/USD | 68.016 | 0.01948 | +1.72% | 0.68x |
| 3 | UNI/USD | 66.885 | 4.8204 | +0.22% | 1.54x |
| 4 | NEAR/USD | 66.772 | 2.251 | -0.12% | 0.89x |
| 5 | AKE/USD | 63.943 | 0.00039382 | -1.68% | 1.31x |
| 6 | TRAC/USD | 62.888 | 0.2322 | -0.26% | 0.25x |
| 7 | ZEC/USD | 62.887 | 828.42 | +0.62% | 0.21x |
| 8 | VVV/USD | 62.130 | 37.329 | +0.58% | 1.45x |
| 9 | SUI/USD | 60.032 | 0.5623 | -0.12% | 0.28x |
| 10 | ETH/USD | 58.172 | 1580.29 | +0.02% | 3.02x |
| 11 | XBT/USD | 57.323 | 49131.6 | +0.21% | 2.67x |
| 12 | WLD/USD | 52.891 | 0.2543 | +0.04% | 0.93x |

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

- Persisted scans: 5752; predictions: 55133; observations: 3473580.
- Matured sampled outcomes across 1/6/24/48h: 168003; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1138 (sampled only; not a success-rate estimate).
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

**Writer:** 52445209405 · **Generation:** 5752 · **Legacy run:** 52445209405
**Main quote time:** 2026-12-29T04:05:39.992962+00:00 · **Legacy report time:** 2026-12-29T04:06:16.755073+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KMNO/USD | 0.01948 | 73.40 | +1.72% | 0.68x | MODERATE 62/100 | EXTREME 88/100 | Do nothing |
| 2 | XBT/USD | 49131.6 | 73.37 | +0.21% | 2.67x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | UNI/USD ⭐ | 4.8204 | 73.36 | +0.22% | 1.54x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1580.29 | 73.30 | +0.02% | 3.02x | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | VVV/USD ⭐ | 37.329 | 69.54 | +0.58% | 1.45x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | NEAR/USD | 2.251 | 65.05 | -0.12% | 0.89x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | ALGO/USD | 0.11124 | 59.67 | -0.59% | 0.45x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | AKE/USD | 0.00039382 | 58.61 | -1.68% | 1.31x | WEAK 44/100 | VERY_HIGH 83/100 | Do nothing |
| 9 | ZEC/USD | 828.42 | 58.13 | +0.62% | 0.21x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRAC/USD | 0.2322 | 54.11 | -0.26% | 0.25x | WEAK 27/100 | EXTREME 94/100 | Do nothing |
| 11 | WLD/USD | 0.2543 | 52.38 | +0.04% | 0.93x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 12 | SUI/USD | 0.5623 | 52.23 | -0.12% | 0.28x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.8164 | 78.50 | +0.22% | 1.54x | 5611 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.08998 | 66.83 | +0.27% | 3.50x | 10686 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD ⭐ | 37.39 | 62.57 | +0.58% | 1.45x | 14435 | STRONG 81/100 | HIGH 61/100 | Watch |

**Same-run overlap:** UNI/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
