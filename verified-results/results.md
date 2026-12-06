# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T07:26:21.443832+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47622718635
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** fa4f7aabcb77c57607b72ea24a4e8cb418a40b0c (atomic ledger/results publication)
**Ledger generation:** 3213 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1385.96 | 101.555 | 85.576 | +4.37% | +0.20% | 7.26x | 0.1 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.172e-06 | 100.652 | 82.637 | +5.52% | +0.60% | 3.99x | 15.8 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 58.64 | 97.332 | 80.018 | +3.70% | +0.46% | 3.28x | 1.7 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XDG/USD | 0.0458522 | 92.824 | 75.711 | +3.06% | +0.42% | 3.21x | 1.4 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XMR/USD | 262.86 | 92.437 | 91.504 | +6.19% | +1.08% | 0.55x | 13.7 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | HYPE/USD | 59.9 | 90.085 | 67.274 | +1.99% | +1.56% | 4.23x | 3.3 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | DRV/USD | 0.3487 | 87.308 | 77.329 | +5.80% | +0.73% | 1.63x | 0.3 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | BCH/USD | 164.81 | 85.907 | 71.634 | +4.40% | -0.15% | 4.92x | 8.5 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 9 | BNB/USD | 435.76 | 84.581 | 67.564 | +2.59% | +0.40% | 3.58x | 2.1 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | PEAQ/USD | 0.02034 | 83.080 | 68.571 | +7.79% | -0.10% | 30.95x | 14.8 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | XBT/USD | 43597.7 | 77.130 | 64.260 | +1.32% | +0.38% | 2.10x | 0.0 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | AVAX/USD | 5.409 | 71.832 | 58.130 | +1.16% | +0.19% | 2.28x | 1.8 | 2026-12-06T07:26:13.875865+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 91.504 | 262.86 | +1.08% | 0.55x |
| 2 | ETH/USD | 85.576 | 1385.96 | +0.20% | 7.26x |
| 3 | PEPE/USD | 82.637 | 3.172e-06 | +0.60% | 3.99x |
| 4 | SOL/USD | 80.018 | 58.64 | +0.46% | 3.28x |
| 5 | DRV/USD | 77.329 | 0.3487 | +0.73% | 1.63x |
| 6 | XDG/USD | 75.711 | 0.0458522 | +0.42% | 3.21x |
| 7 | BCH/USD | 71.634 | 164.81 | -0.15% | 4.92x |
| 8 | PEAQ/USD | 68.571 | 0.02034 | -0.10% | 30.95x |
| 9 | BNB/USD | 67.564 | 435.76 | +0.40% | 3.58x |
| 10 | HYPE/USD | 67.274 | 59.9 | +1.56% | 4.23x |
| 11 | XBT/USD | 64.260 | 43597.7 | +0.38% | 2.10x |
| 12 | AVAX/USD | 58.130 | 5.409 | +0.19% | 2.28x |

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

- Persisted scans: 3213; predictions: 29517; observations: 1948637.
- Matured sampled outcomes across 1/6/24/48h: 82698; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 497 (sampled only; not a success-rate estimate).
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

**Writer:** 47622718635 · **Generation:** 3213 · **Legacy run:** 47622718635
**Main quote time:** 2026-12-06T07:26:21.443832+00:00 · **Legacy report time:** 2026-12-06T07:26:51.584054+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1385.96 | 101.56 | +0.20% | 7.26x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.172e-06 | 100.65 | +0.60% | 3.99x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 58.64 | 97.33 | +0.46% | 3.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0458522 | 92.82 | +0.42% | 3.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XMR/USD | 262.86 | 92.44 | +1.08% | 0.55x | STRONG 71/100 | VERY_HIGH 76/100 | Watch |
| 6 | HYPE/USD ⭐ | 59.9 | 90.09 | +1.56% | 4.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | DRV/USD ⭐ | 0.3487 | 87.31 | +0.73% | 1.63x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 8 | BCH/USD | 164.81 | 85.91 | -0.15% | 4.92x | STRONG 73/100 | HIGH 61/100 | Watch |
| 9 | BNB/USD ⭐ | 435.76 | 84.58 | +0.40% | 3.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | PEAQ/USD | 0.02034 | 83.08 | -0.10% | 30.95x | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |
| 11 | XBT/USD | 43597.7 | 77.13 | +0.38% | 2.10x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 12 | AVAX/USD | 5.409 | 71.83 | +0.19% | 2.28x | STRONG 81/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1386.05 | 100.00 | +0.20% | 7.26x | 99105 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 58.64 | 100.00 | +0.46% | 3.28x | 77016 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0458545 | 97.13 | +0.42% | 3.21x | 25368 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | DRV/USD ⭐ | 0.3487 | 93.26 | +0.73% | 1.63x | 6517 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD ⭐ | 3.172e-06 | 92.93 | +0.60% | 3.99x | 10410 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | BNB/USD ⭐ | 435.76 | 85.45 | +0.40% | 3.58x | 14240 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | HYPE/USD ⭐ | 59.81 | 83.41 | +1.56% | 4.23x | 49458 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | SPACE/USD | 0.004498 | 74.90 | +0.86% | 1.45x | 2808 | STRONG 72/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ETH/USD, PEPE/USD, SOL/USD, XDG/USD, HYPE/USD, DRV/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
