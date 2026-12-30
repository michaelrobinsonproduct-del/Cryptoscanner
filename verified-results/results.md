# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T12:31:15.603838+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52749379599
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 28efd19b30bb8ac6b6a6ab01b76e794a341c2e4a (atomic ledger/results publication)
**Ledger generation:** 5940 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09899 | 108.394 | 95.158 | +10.50% | +0.53% | 2.06x | 6.1 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 945.48 | 101.693 | 99.260 | +9.32% | +0.43% | 1.03x | 1.5 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.4344 | 94.949 | 97.328 | +6.80% | -0.72% | 1.12x | 5.3 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003547 | 89.047 | 93.624 | +8.24% | -0.08% | 0.58x | 5.6 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ETH/USD | 1574.08 | 88.391 | 72.234 | +2.47% | +0.23% | 5.10x | 0.1 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | NIGHT/USD | 0.04318 | 84.453 | 94.495 | +5.81% | -0.80% | 0.40x | 2.3 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | DASH/USD | 32.29 | 83.520 | 85.845 | +10.57% | +0.02% | 0.76x | 11.2 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02525 | 82.114 | 70.106 | +6.72% | +0.28% | 2.06x | 11.9 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | ENA/USD | 0.125 | 76.508 | 79.185 | +7.02% | -0.64% | 1.05x | 8.0 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 10 | LTC/USD | 39.92 | 74.605 | 58.476 | +1.35% | +0.23% | 2.58x | 2.5 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | UNI/USD | 4.6505 | 73.998 | 68.790 | +3.04% | +0.07% | 1.49x | 6.2 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.11863 | 73.713 | 83.629 | +4.39% | -0.22% | 0.12x | 4.2 | 2026-12-30T12:31:06.804155+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 99.260 | 945.48 | +0.43% | 1.03x |
| 2 | NEAR/USD | 97.328 | 2.4344 | -0.72% | 1.12x |
| 3 | CC/USD | 95.158 | 0.09899 | +0.53% | 2.06x |
| 4 | NIGHT/USD | 94.495 | 0.04318 | -0.80% | 0.40x |
| 5 | PENGU/USD | 93.624 | 0.003547 | -0.08% | 0.58x |
| 6 | DASH/USD | 85.845 | 32.29 | +0.02% | 0.76x |
| 7 | ALGO/USD | 83.629 | 0.11863 | -0.22% | 0.12x |
| 8 | ENA/USD | 79.185 | 0.125 | -0.64% | 1.05x |
| 9 | ETH/USD | 72.234 | 1574.08 | +0.23% | 5.10x |
| 10 | XPL/USD | 70.106 | 0.02525 | +0.28% | 2.06x |
| 11 | UNI/USD | 68.790 | 4.6505 | +0.07% | 1.49x |
| 12 | LTC/USD | 58.476 | 39.92 | +0.23% | 2.58x |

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

- Persisted scans: 5940; predictions: 57310; observations: 3587240.
- Matured sampled outcomes across 1/6/24/48h: 174717; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52749379599 · **Generation:** 5940 · **Legacy run:** 52749379599
**Main quote time:** 2026-12-30T12:31:15.603838+00:00 · **Legacy report time:** 2026-12-30T12:31:52.113663+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09899 | 108.39 | +0.53% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 945.48 | 101.69 | +0.43% | 1.03x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | NEAR/USD | 2.4344 | 94.95 | -0.72% | 1.12x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 4 | PENGU/USD | 0.003547 | 89.05 | -0.08% | 0.58x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | ETH/USD ⭐ | 1574.08 | 88.39 | +0.23% | 5.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | NIGHT/USD | 0.04318 | 84.45 | -0.80% | 0.40x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 7 | DASH/USD | 32.29 | 83.52 | +0.02% | 0.76x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 8 | XPL/USD | 0.02525 | 82.11 | +0.28% | 2.06x | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 9 | ENA/USD | 0.125 | 76.51 | -0.64% | 1.05x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 10 | LTC/USD | 39.92 | 74.60 | +0.23% | 2.58x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 11 | UNI/USD ⭐ | 4.6505 | 74.00 | +0.07% | 1.49x | STRONG 82/100 | HIGH 55/100 | Watch |
| 12 | ALGO/USD | 0.11863 | 73.71 | -0.22% | 0.12x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.099 | 96.66 | +0.53% | 2.06x | 16952 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 946.34 | 92.95 | +0.43% | 1.03x | 60737 | STRONG 91/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD ⭐ | 1574.32 | 90.35 | +0.23% | 5.10x | 39784 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | UNI/USD ⭐ | 4.6487 | 77.24 | +0.07% | 1.49x | 5079 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, ZEC/USD, ETH/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
