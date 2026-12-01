# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T09:07:09.449395+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46612898340
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 564c5d9dc86fdb60fa6e6ce2e9fb6daadc649b39 (atomic ledger/results publication)
**Ledger generation:** 2566 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.909 | 99.037 | 95.967 | +6.29% | -0.13% | 1.37x | 6.2 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2736 | 95.572 | 83.990 | +4.34% | +0.85% | 1.73x | 2.7 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 61066.4 | 89.449 | 72.962 | +2.57% | +0.30% | 2.73x | 0.0 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1711.43 | 89.294 | 74.272 | +2.88% | +0.36% | 2.32x | 1.8 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | QNT/USD | 145.88 | 86.654 | 67.671 | +4.24% | +0.80% | 3.00x | 6.2 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 73.61 | 81.775 | 65.136 | +1.54% | +0.33% | 2.59x | 1.4 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PUMP/USD | 0.002933 | 81.133 | 82.091 | +4.64% | +0.48% | 0.66x | 6.8 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.05283 | 78.681 | 58.310 | +1.87% | +1.07% | 8.35x | 1.9 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ADA/USD | 0.1512 | 69.154 | 69.834 | +2.73% | +0.53% | 0.67x | 4.1 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XLM/USD | 0.12517 | 66.106 | 60.196 | +0.85% | +0.39% | 1.40x | 1.5 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.9593 | 64.903 | 67.574 | +1.85% | +0.32% | 0.57x | 0.7 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 9.39202 | 62.939 | 68.713 | +2.09% | +0.14% | 0.35x | 1.8 | 2026-12-01T09:07:01.626214+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.967 | 25.909 | -0.13% | 1.37x |
| 2 | NEAR/USD | 83.990 | 3.2736 | +0.85% | 1.73x |
| 3 | PUMP/USD | 82.091 | 0.002933 | +0.48% | 0.66x |
| 4 | ETH/USD | 74.272 | 1711.43 | +0.36% | 2.32x |
| 5 | XBT/USD | 72.962 | 61066.4 | +0.30% | 2.73x |
| 6 | ADA/USD | 69.834 | 0.1512 | +0.53% | 0.67x |
| 7 | LINK/USD | 68.713 | 9.39202 | +0.14% | 0.35x |
| 8 | QNT/USD | 67.671 | 145.88 | +0.80% | 3.00x |
| 9 | XRP/USD | 67.574 | 0.9593 | +0.32% | 0.57x |
| 10 | SOL/USD | 65.136 | 73.61 | +0.33% | 2.59x |
| 11 | XLM/USD | 60.196 | 0.12517 | +0.39% | 1.40x |
| 12 | NIGHT/USD | 58.310 | 0.05283 | +1.07% | 8.35x |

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

- Persisted scans: 2566; predictions: 22988; observations: 1555204.
- Matured sampled outcomes across 1/6/24/48h: 60701; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46612898340 · **Generation:** 2566 · **Legacy run:** 46612898340
**Main quote time:** 2026-12-01T09:07:09.449395+00:00 · **Legacy report time:** 2026-12-01T09:08:05.685089+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.909 | 99.04 | -0.13% | 1.37x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD ⭐ | 3.2736 | 95.57 | +0.85% | 1.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 61066.4 | 89.45 | +0.30% | 2.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1711.43 | 89.29 | +0.36% | 2.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | QNT/USD ⭐ | 145.88 | 86.65 | +0.80% | 3.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 73.61 | 81.78 | +0.33% | 2.59x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | PUMP/USD | 0.002933 | 81.13 | +0.48% | 0.66x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD | 0.05283 | 78.68 | +1.07% | 8.35x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 9 | ADA/USD | 0.1512 | 69.15 | +0.53% | 0.67x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 10 | XLM/USD | 0.12517 | 66.11 | +0.39% | 1.40x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.9593 | 64.90 | +0.32% | 0.57x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 9.39202 | 62.94 | +0.14% | 0.35x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2781 | 99.39 | +0.85% | 1.73x | 17548 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | QNT/USD ⭐ | 145.87 | 91.08 | +0.80% | 3.00x | 5881 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 61004.5 | 89.33 | +0.30% | 2.73x | 170642 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1708.6 | 87.99 | +0.36% | 2.32x | 49429 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SENT/USD | 0.026071 | 81.74 | +1.49% | 2.01x | 4162 | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 6 | TRUMP/USD | 0.778 | 79.41 | +0.17% | 2.11x | 6128 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, XBT/USD, ETH/USD, QNT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
