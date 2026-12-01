# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T10:37:11.030440+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46627946865
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 1b3b82573cbd6f56bb83793cfa9d3b129f56595f (atomic ledger/results publication)
**Ledger generation:** 2575 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.15 | 98.877 | 95.596 | +7.28% | +0.68% | 0.99x | 8.8 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 2 | SKY/USD | 0.0532 | 92.078 | 78.104 | +6.76% | -0.21% | 3.11x | 7.5 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.3013 | 87.689 | 89.575 | +5.22% | +0.28% | 0.67x | 3.9 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SUI/USD | 0.683 | 83.630 | 68.703 | +2.06% | -0.01% | 3.98x | 1.5 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 61113.4 | 81.900 | 73.514 | +2.65% | +0.09% | 1.79x | 0.0 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.69 | 79.806 | 71.996 | +2.53% | +0.10% | 1.73x | 1.4 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1706.06 | 74.253 | 72.889 | +2.56% | -0.01% | 1.14x | 0.1 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.7868 | 73.235 | 69.300 | +5.51% | +1.58% | 0.60x | 14.0 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | GBP/USD | 1.30886 | 72.744 | 57.603 | +0.38% | +0.03% | 12.34x | 0.1 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ONDO/USD | 0.28694 | 67.869 | 53.822 | +2.65% | -0.13% | 2.47x | 0.3 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 11 | QNT/USD | 146.31 | 65.233 | 70.462 | +4.54% | +0.35% | 0.30x | 5.5 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ADA/USD | 0.151404 | 65.009 | 70.809 | +2.87% | -0.14% | 0.49x | 4.4 | 2026-12-01T10:37:03.270203+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.596 | 26.15 | +0.68% | 0.99x |
| 2 | NEAR/USD | 89.575 | 3.3013 | +0.28% | 0.67x |
| 3 | SKY/USD | 78.104 | 0.0532 | -0.21% | 3.11x |
| 4 | XBT/USD | 73.514 | 61113.4 | +0.09% | 1.79x |
| 5 | ETH/USD | 72.889 | 1706.06 | -0.01% | 1.14x |
| 6 | HYPE/USD | 71.996 | 69.69 | +0.10% | 1.73x |
| 7 | ADA/USD | 70.809 | 0.151404 | -0.14% | 0.49x |
| 8 | QNT/USD | 70.462 | 146.31 | +0.35% | 0.30x |
| 9 | TRUMP/USD | 69.300 | 0.7868 | +1.58% | 0.60x |
| 10 | SUI/USD | 68.703 | 0.683 | -0.01% | 3.98x |
| 11 | GBP/USD | 57.603 | 1.30886 | +0.03% | 12.34x |
| 12 | ONDO/USD | 53.822 | 0.28694 | -0.13% | 2.47x |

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

- Persisted scans: 2575; predictions: 23096; observations: 1560694.
- Matured sampled outcomes across 1/6/24/48h: 61063; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 202 (sampled only; not a success-rate estimate).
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

**Writer:** 46627946865 · **Generation:** 2575 · **Legacy run:** 46627946865
**Main quote time:** 2026-12-01T10:37:11.030440+00:00 · **Legacy report time:** 2026-12-01T10:38:05.185508+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.15 | 98.88 | +0.68% | 0.99x | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | SKY/USD | 0.0532 | 92.08 | -0.21% | 3.11x | STRONG 76/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 3.3013 | 87.69 | +0.28% | 0.67x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 4 | SUI/USD | 0.683 | 83.63 | -0.01% | 3.98x | STRONG 72/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD ⭐ | 61113.4 | 81.90 | +0.09% | 1.79x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD ⭐ | 69.69 | 79.81 | +0.10% | 1.73x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1706.06 | 74.25 | -0.01% | 1.14x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 8 | TRUMP/USD | 0.7868 | 73.23 | +1.58% | 0.60x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 9 | GBP/USD | 1.30886 | 72.74 | +0.03% | 12.34x | STRONG 81/100 | HIGH 55/100 | Watch |
| 10 | ONDO/USD | 0.28694 | 67.87 | -0.13% | 2.47x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 11 | QNT/USD | 146.31 | 65.23 | +0.35% | 0.30x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 12 | ADA/USD | 0.151404 | 65.01 | -0.14% | 0.49x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 61125 | 87.40 | +0.09% | 1.79x | 172052 | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | WLFI/USD | 0.01368 | 86.23 | +1.80% | 3.02x | 4105 | STRONG 83/100 | VERY_HIGH 82/100 | Watch |
| 3 | HYPE/USD ⭐ | 69.67 | 79.50 | +0.10% | 1.73x | 21861 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
