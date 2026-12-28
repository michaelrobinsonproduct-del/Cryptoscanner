# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T21:49:39.070077+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52392033193
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6b723e87c71dac529cc38373c2ff4f57b4184164 (atomic ledger/results publication)
**Ledger generation:** 5715 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LAPTOP/USD | 0.01064 | 86.597 | 55.045 | +4.83% | +4.49% | 1.91x | 18.8 | 2026-12-28T21:49:33.091027+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10533 | 71.480 | 56.564 | +3.05% | +0.24% | 2.37x | 12.3 | 2026-12-28T21:49:33.091027+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | TRUMP/USD | 0.7586 | 69.735 | 52.290 | +3.65% | +0.49% | 3.40x | 11.9 | 2026-12-28T21:49:33.091027+00:00 | Not calibrated | STRONG 85/100 | HIGH 66/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003505 | 69.624 | 72.494 | +4.75% | +0.83% | 0.30x | 17.1 | 2026-12-28T21:49:33.091027+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | MON/USD | 0.00927 | 65.263 | 72.844 | +5.58% | -0.43% | 0.46x | 10.8 | 2026-12-28T21:49:33.091027+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 804.19 | 56.019 | 62.337 | +1.15% | -0.39% | 0.56x | 1.4 | 2026-12-28T21:49:33.091027+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | NIGHT/USD | 0.03985 | 51.498 | 53.138 | +1.71% | +0.20% | 0.74x | 2.5 | 2026-12-28T21:49:33.091027+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.3696 | 34.850 | 32.900 | +1.90% | +0.21% | 1.09x | 32.9 | 2026-12-28T21:49:33.091027+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.71889 | 32.291 | 32.599 | +0.84% | -0.06% | 1.00x | 33.6 | 2026-12-28T21:49:33.091027+00:00 | Not calibrated | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 72.844 | 0.00927 | -0.43% | 0.46x |
| 2 | PUMP/USD | 72.494 | 0.003505 | +0.83% | 0.30x |
| 3 | ZEC/USD | 62.337 | 804.19 | -0.39% | 0.56x |
| 4 | ALGO/USD | 56.564 | 0.10533 | +0.24% | 2.37x |
| 5 | LAPTOP/USD | 55.045 | 0.01064 | +4.49% | 1.91x |
| 6 | NIGHT/USD | 53.138 | 0.03985 | +0.20% | 0.74x |
| 7 | TRUMP/USD | 52.290 | 0.7586 | +0.49% | 3.40x |
| 8 | PEARL/USD | 32.900 | 1.3696 | +0.21% | 1.09x |
| 9 | DGAI/USD | 32.599 | 0.71889 | -0.06% | 1.00x |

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

- Persisted scans: 5715; predictions: 54757; observations: 3451203.
- Matured sampled outcomes across 1/6/24/48h: 167194; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52392033193 · **Generation:** 5715 · **Legacy run:** 52392033193
**Main quote time:** 2026-12-28T21:49:39.070077+00:00 · **Legacy report time:** 2026-12-28T21:50:07.233359+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LAPTOP/USD ⭐ | 0.01064 | 86.60 | +4.49% | 1.91x | STRONG 93/100 | VERY_HIGH 83/100 | Watch |
| 2 | ALGO/USD | 0.10533 | 71.48 | +0.24% | 2.37x | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 3 | TRUMP/USD ⭐ | 0.7586 | 69.73 | +0.49% | 3.40x | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 4 | PUMP/USD | 0.003505 | 69.62 | +0.83% | 0.30x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 5 | MON/USD | 0.00927 | 65.26 | -0.43% | 0.46x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | ZEC/USD | 804.19 | 56.02 | -0.39% | 0.56x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | NIGHT/USD | 0.03985 | 51.50 | +0.20% | 0.74x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEARL/USD | 1.3696 | 34.85 | +0.21% | 1.09x | WEAK 42/100 | VERY_HIGH 79/100 | Watch |
| 9 | DGAI/USD | 0.71889 | 32.29 | -0.06% | 1.00x | WEAK 11/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LAPTOP/USD ⭐ | 0.01074 | 77.09 | +0.94% | 1.97x | 12476 | STRONG 89/100 | VERY_HIGH 73/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7586 | 64.71 | +0.54% | 1.47x | 1898 | STRONG 82/100 | HIGH 66/100 | Watch |

**Same-run overlap:** LAPTOP/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
