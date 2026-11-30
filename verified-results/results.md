# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T21:21:18.840291+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46515527524
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** fe8e97729fe6c32ffd5fdf71cc8c264f358d93b3 (atomic ledger/results publication)
**Ledger generation:** 2495 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04989 | 100.635 | 78.022 | +6.49% | +1.52% | 2.52x | 6.0 | 2026-11-30T21:21:09.713778+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 777.66 | 89.354 | 77.897 | +3.63% | -0.71% | 4.10x | 5.0 | 2026-11-30T21:21:09.713778+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0579234 | 66.109 | 59.349 | +0.85% | -0.03% | 1.69x | 0.0 | 2026-11-30T21:21:09.713778+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.489e-06 | 57.166 | 43.493 | +0.52% | +0.06% | 2.34x | 2.9 | 2026-11-30T21:21:09.713778+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.739 | 54.223 | 56.424 | +4.23% | +0.20% | 0.68x | 17.6 | 2026-11-30T21:21:09.713778+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.9683 | 48.381 | 55.500 | +0.48% | -0.13% | 0.35x | 5.7 | 2026-11-30T21:21:09.713778+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | BAT/USD | 0.07416 | 47.812 | 33.486 | +0.86% | -0.13% | 3.40x | 6.8 | 2026-11-30T21:21:09.713778+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | UNI/USD | 4.661 | 47.668 | 33.759 | +0.27% | -0.22% | 8.88x | 9.0 | 2026-11-30T21:21:09.713778+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 9 | DOT/USD | 0.6403 | 36.448 | 42.520 | +1.52% | -0.36% | 0.57x | 3.1 | 2026-11-30T21:21:09.713778+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SKY/USD | 78.022 | 0.04989 | +1.52% | 2.52x |
| 2 | ZEC/USD | 77.897 | 777.66 | -0.71% | 4.10x |
| 3 | XDG/USD | 59.349 | 0.0579234 | -0.03% | 1.69x |
| 4 | TRUMP/USD | 56.424 | 0.739 | +0.20% | 0.68x |
| 5 | NEAR/USD | 55.500 | 2.9683 | -0.13% | 0.35x |
| 6 | PEPE/USD | 43.493 | 3.489e-06 | +0.06% | 2.34x |
| 7 | DOT/USD | 42.520 | 0.6403 | -0.36% | 0.57x |
| 8 | UNI/USD | 33.759 | 4.661 | -0.22% | 8.88x |
| 9 | BAT/USD | 33.486 | 0.07416 | -0.13% | 3.40x |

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

- Persisted scans: 2495; predictions: 22244; observations: 1511898.
- Matured sampled outcomes across 1/6/24/48h: 58046; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46515527524 · **Generation:** 2495 · **Legacy run:** 46515527524
**Main quote time:** 2026-11-30T21:21:18.840291+00:00 · **Legacy report time:** 2026-11-30T21:22:17.835583+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04989 | 100.63 | +1.52% | 2.52x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | ZEC/USD | 777.66 | 89.35 | -0.71% | 4.10x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0579234 | 66.11 | -0.03% | 1.69x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD | 3.489e-06 | 57.17 | +0.06% | 2.34x | STRONG 74/100 | HIGH 55/100 | Watch |
| 5 | TRUMP/USD | 0.739 | 54.22 | +0.20% | 0.68x | MODERATE 52/100 | VERY_HIGH 81/100 | Watch |
| 6 | NEAR/USD | 2.9683 | 48.38 | -0.13% | 0.35x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | BAT/USD | 0.07416 | 47.81 | -0.13% | 3.40x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 8 | UNI/USD | 4.661 | 47.67 | -0.22% | 8.88x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 9 | DOT/USD | 0.6403 | 36.45 | -0.36% | 0.57x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04964 | 84.27 | +1.52% | 2.52x | 6486 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | AAVE/USD | 93.44 | 59.81 | +0.30% | 2.70x | 3419 | STRONG 85/100 | HIGH 60/100 | Watch |

**Same-run overlap:** SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
