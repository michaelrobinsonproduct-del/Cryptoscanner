# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T02:34:30.106794+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49056511789
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 61a7618de65901ee5d67c394353cf28f552abda5 (atomic ledger/results publication)
**Ledger generation:** 3961 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 60.02 | 79.206 | 62.785 | +1.23% | +0.28% | 2.67x | 1.7 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 724.04 | 77.608 | 62.159 | +1.41% | +0.09% | 7.46x | 5.4 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 57.52 | 73.591 | 59.403 | +0.75% | +0.24% | 2.30x | 1.7 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.78127 | 71.022 | 58.620 | +0.53% | +0.19% | 2.15x | 0.1 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.5118 | 67.959 | 58.882 | +1.56% | +0.44% | 1.69x | 4.0 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 6 | LTC/USD | 40.11 | 62.035 | 57.249 | +0.68% | -0.35% | 1.65x | 5.0 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5838 | 60.547 | 44.087 | +0.93% | +0.29% | 3.33x | 1.7 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XDG/USD | 0.048057 | 60.199 | 44.387 | +1.05% | +0.16% | 7.93x | 0.5 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 9 | UNI/USD | 3.9178 | 59.621 | 58.483 | +3.47% | +1.03% | 0.60x | 6.4 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1468.09 | 57.081 | 60.047 | +0.73% | +0.12% | 0.64x | 0.1 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 47884.2 | 55.185 | 59.129 | +0.59% | +0.03% | 0.59x | 0.0 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | MOG/USD | 4.849e-08 | 51.737 | 67.386 | +9.24% | -3.06% | 0.96x | 20.6 | 2026-12-13T02:34:21.013507+00:00 | Not calibrated | WEAK 21/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MOG/USD | 67.386 | 4.849e-08 | -3.06% | 0.96x |
| 2 | HYPE/USD | 62.785 | 60.02 | +0.28% | 2.67x |
| 3 | ZEC/USD | 62.159 | 724.04 | +0.09% | 7.46x |
| 4 | ETH/USD | 60.047 | 1468.09 | +0.12% | 0.64x |
| 5 | SOL/USD | 59.403 | 57.52 | +0.24% | 2.30x |
| 6 | XBT/USD | 59.129 | 47884.2 | +0.03% | 0.59x |
| 7 | NEAR/USD | 58.882 | 2.5118 | +0.44% | 1.69x |
| 8 | XRP/USD | 58.620 | 0.78127 | +0.19% | 2.15x |
| 9 | UNI/USD | 58.483 | 3.9178 | +1.03% | 0.60x |
| 10 | LTC/USD | 57.249 | 40.11 | -0.35% | 1.65x |
| 11 | XDG/USD | 44.387 | 0.048057 | +0.16% | 7.93x |
| 12 | SUI/USD | 44.087 | 0.5838 | +0.29% | 3.33x |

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

- Persisted scans: 3961; predictions: 37760; observations: 2396878.
- Matured sampled outcomes across 1/6/24/48h: 110154; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 888 (sampled only; not a success-rate estimate).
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

**Writer:** 49056511789 · **Generation:** 3961 · **Legacy run:** 49056511789
**Main quote time:** 2026-12-13T02:34:30.106794+00:00 · **Legacy report time:** 2026-12-13T02:35:13.212137+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.02 | 79.21 | +0.28% | 2.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 724.04 | 77.61 | +0.09% | 7.46x | STRONG 84/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 57.52 | 73.59 | +0.24% | 2.30x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD | 0.78127 | 71.02 | +0.19% | 2.15x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.5118 | 67.96 | +0.44% | 1.69x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 6 | LTC/USD | 40.11 | 62.04 | -0.35% | 1.65x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.5838 | 60.55 | +0.29% | 3.33x | STRONG 85/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD ⭐ | 0.048057 | 60.20 | +0.16% | 7.93x | STRONG 85/100 | HIGH 55/100 | Watch |
| 9 | UNI/USD | 3.9178 | 59.62 | +1.03% | 0.60x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1468.09 | 57.08 | +0.12% | 0.64x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 47884.2 | 55.18 | +0.03% | 0.59x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | MOG/USD | 4.849e-08 | 51.74 | -3.06% | 0.96x | WEAK 21/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.02 | 67.34 | +0.42% | 1.66x | 6602 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.5079 | 59.83 | +0.50% | 1.53x | 7588 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 3 | PONS/USD | 0.1532 | 59.11 | +0.07% | 2.05x | 6680 | STRONG 70/100 | HIGH 66/100 | Watch |
| 4 | XDG/USD ⭐ | 0.048057 | 58.02 | +0.10% | 2.11x | 3157 | STRONG 84/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD | 7.21235 | 54.66 | +0.08% | 1.31x | 4771 | MODERATE 62/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, NEAR/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
