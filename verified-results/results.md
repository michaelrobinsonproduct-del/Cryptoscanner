# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T03:51:47.018225+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46571054720
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 66fad6903d36c5a0054a76df0dc00e96f44f3be8 (atomic ledger/results publication)
**Ledger generation:** 2534 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.804e-06 | 101.896 | 82.530 | +5.67% | +0.87% | 6.18x | 2.6 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ADA/USD | 0.151477 | 85.131 | 68.957 | +2.92% | +0.23% | 3.06x | 4.4 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.002991 | 84.992 | 91.476 | +6.71% | +0.03% | 0.33x | 6.7 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.3019 | 80.379 | 89.257 | +5.24% | -0.21% | 0.22x | 4.8 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.08872 | 74.722 | 72.224 | +6.28% | +1.14% | 0.68x | 16.9 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1095 | 74.632 | 74.810 | +5.49% | +0.92% | 0.52x | 9.1 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6846 | 71.688 | 69.648 | +2.30% | +0.22% | 1.09x | 2.9 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XBT/USD | 60410 | 71.274 | 65.244 | +1.46% | +0.07% | 1.57x | 0.0 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 9 | VVV/USD | 25.956 | 68.032 | 82.637 | +6.49% | -1.33% | 0.21x | 34.7 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | WEAK 29/100 | EXTREME 92/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1699.48 | 62.692 | 70.120 | +2.16% | -0.01% | 0.26x | 0.1 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | TRUMP/USD | 0.792 | 60.331 | 73.148 | +6.21% | -1.26% | 0.35x | 13.9 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | WEAK 30/100 | EXTREME 91/100 | Do nothing | WATCH |
| 12 | HBAR/USD | 0.05325 | 59.154 | 54.467 | +2.84% | +0.36% | 1.29x | 1.9 | 2026-12-01T03:51:38.846441+00:00 | Not calibrated | MODERATE 65/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 91.476 | 0.002991 | +0.03% | 0.33x |
| 2 | NEAR/USD | 89.257 | 3.3019 | -0.21% | 0.22x |
| 3 | VVV/USD | 82.637 | 25.956 | -1.33% | 0.21x |
| 4 | PEPE/USD | 82.530 | 3.804e-06 | +0.87% | 6.18x |
| 5 | ENA/USD | 74.810 | 0.1095 | +0.92% | 0.52x |
| 6 | TRUMP/USD | 73.148 | 0.792 | -1.26% | 0.35x |
| 7 | USELESS/USD | 72.224 | 0.08872 | +1.14% | 0.68x |
| 8 | ETH/USD | 70.120 | 1699.48 | -0.01% | 0.26x |
| 9 | SUI/USD | 69.648 | 0.6846 | +0.22% | 1.09x |
| 10 | ADA/USD | 68.957 | 0.151477 | +0.23% | 3.06x |
| 11 | XBT/USD | 65.244 | 60410 | +0.07% | 1.57x |
| 12 | HBAR/USD | 54.467 | 0.05325 | +0.36% | 1.29x |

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

- Persisted scans: 2534; predictions: 22604; observations: 1535685.
- Matured sampled outcomes across 1/6/24/48h: 59436; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46571054720 · **Generation:** 2534 · **Legacy run:** 46571054720
**Main quote time:** 2026-12-01T03:51:47.018225+00:00 · **Legacy report time:** 2026-12-01T03:52:36.669916+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.804e-06 | 101.90 | +0.87% | 6.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.151477 | 85.13 | +0.23% | 3.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD | 0.002991 | 84.99 | +0.03% | 0.33x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 4 | NEAR/USD | 3.3019 | 80.38 | -0.21% | 0.22x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 5 | USELESS/USD | 0.08872 | 74.72 | +1.14% | 0.68x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 6 | ENA/USD | 0.1095 | 74.63 | +0.92% | 0.52x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 7 | SUI/USD ⭐ | 0.6846 | 71.69 | +0.22% | 1.09x | STRONG 81/100 | HIGH 62/100 | Watch |
| 8 | XBT/USD ⭐ | 60410 | 71.27 | +0.07% | 1.57x | STRONG 81/100 | HIGH 55/100 | Watch |
| 9 | VVV/USD | 25.956 | 68.03 | -1.33% | 0.21x | WEAK 29/100 | EXTREME 92/100 | Do nothing |
| 10 | ETH/USD | 1699.48 | 62.69 | -0.01% | 0.26x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | TRUMP/USD | 0.792 | 60.33 | -1.26% | 0.35x | WEAK 30/100 | EXTREME 91/100 | Do nothing |
| 12 | HBAR/USD | 0.05325 | 59.15 | +0.36% | 1.29x | MODERATE 65/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.807e-06 | 93.65 | +0.87% | 6.18x | 5947 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.151625 | 87.13 | +0.23% | 3.06x | 7973 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SYRUP/USD | 0.07317 | 80.81 | +0.55% | 3.62x | 2955 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.6846 | 74.80 | +0.22% | 1.09x | 6819 | STRONG 82/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD ⭐ | 60410.7 | 72.03 | +0.07% | 1.57x | 168036 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, ADA/USD, SUI/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
