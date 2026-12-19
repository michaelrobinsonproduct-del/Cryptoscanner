# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T04:57:39.116497+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50445383322
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e1e2c3cf3c6676ff78048a04ddf4e1ffc0417c6d (atomic ledger/results publication)
**Ledger generation:** 4649 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 4.094e-06 | 90.061 | 73.225 | +3.41% | +0.37% | 3.37x | 2.4 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03736 | 86.349 | 76.129 | +4.12% | -0.96% | 2.65x | 2.7 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6093 | 85.687 | 76.343 | +3.17% | +0.18% | 1.84x | 1.6 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 170.6105 | 80.542 | 79.836 | +3.89% | -0.22% | 1.18x | 4.8 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SOL/USD | 59.64 | 79.654 | 77.822 | +3.38% | -0.23% | 1.30x | 1.7 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2549 | 73.588 | 76.713 | +8.65% | +0.12% | 0.63x | 11.8 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.4341 | 73.225 | 77.380 | +3.40% | -0.26% | 0.72x | 2.9 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LTC/USD | 42.9 | 71.634 | 71.432 | +2.68% | +0.19% | 0.93x | 4.7 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XBT/USD | 46883 | 70.207 | 73.108 | +2.59% | -0.20% | 0.81x | 0.0 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1555.87 | 68.984 | 74.041 | +2.72% | -0.07% | 0.53x | 0.1 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.78996 | 65.546 | 72.656 | +2.59% | -0.37% | 0.47x | 0.9 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XLM/USD | 0.120495 | 65.317 | 69.499 | +2.08% | -0.03% | 0.60x | 0.1 | 2026-12-19T04:57:30.666013+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 79.836 | 170.6105 | -0.22% | 1.18x |
| 2 | SOL/USD | 77.822 | 59.64 | -0.23% | 1.30x |
| 3 | NEAR/USD | 77.380 | 2.4341 | -0.26% | 0.72x |
| 4 | WLD/USD | 76.713 | 0.2549 | +0.12% | 0.63x |
| 5 | SUI/USD | 76.343 | 0.6093 | +0.18% | 1.84x |
| 6 | NIGHT/USD | 76.129 | 0.03736 | -0.96% | 2.65x |
| 7 | ETH/USD | 74.041 | 1555.87 | -0.07% | 0.53x |
| 8 | PEPE/USD | 73.225 | 4.094e-06 | +0.37% | 3.37x |
| 9 | XBT/USD | 73.108 | 46883 | -0.20% | 0.81x |
| 10 | XRP/USD | 72.656 | 0.78996 | -0.37% | 0.47x |
| 11 | LTC/USD | 71.432 | 42.9 | +0.19% | 0.93x |
| 12 | XLM/USD | 69.499 | 0.120495 | -0.03% | 0.60x |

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

- Persisted scans: 4649; predictions: 45652; observations: 2809437.
- Matured sampled outcomes across 1/6/24/48h: 135286; gap abstentions: 43449. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50445383322 · **Generation:** 4649 · **Legacy run:** 50445383322
**Main quote time:** 2026-12-19T04:57:39.116497+00:00 · **Legacy report time:** 2026-12-19T04:58:17.786162+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.094e-06 | 90.06 | +0.37% | 3.37x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03736 | 86.35 | -0.96% | 2.65x | STRONG 73/100 | HIGH 61/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6093 | 85.69 | +0.18% | 1.84x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD | 170.6105 | 80.54 | -0.22% | 1.18x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 5 | SOL/USD | 59.64 | 79.65 | -0.23% | 1.30x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | WLD/USD | 0.2549 | 73.59 | +0.12% | 0.63x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 7 | NEAR/USD | 2.4341 | 73.23 | -0.26% | 0.72x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 8 | LTC/USD | 42.9 | 71.63 | +0.19% | 0.93x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 9 | XBT/USD | 46883 | 70.21 | -0.20% | 0.81x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD | 1555.87 | 68.98 | -0.07% | 0.53x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.78996 | 65.55 | -0.37% | 0.47x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | XLM/USD | 0.120495 | 65.32 | -0.03% | 0.60x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.094e-06 | 94.48 | +0.37% | 3.37x | 8388 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.609 | 86.74 | +0.18% | 1.84x | 6811 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
