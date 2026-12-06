# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T02:50:49.582889+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47599759502
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 22af29ba37a60956566ffc1921d2c4171c2dfc55 (atomic ledger/results publication)
**Ledger generation:** 3191 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 59.5 | 90.829 | 90.676 | +5.22% | +1.12% | 0.46x | 1.7 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.54 | 85.322 | 74.921 | +3.08% | +0.48% | 1.80x | 3.3 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1369.17 | 72.939 | 75.482 | +3.11% | +0.56% | 0.47x | 2.6 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XMR/USD | 253.08 | 71.509 | 70.498 | +2.24% | +0.40% | 0.90x | 0.4 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0450864 | 66.689 | 64.271 | +1.34% | +0.29% | 1.10x | 0.2 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 6 | LINK/USD | 7.39476 | 66.671 | 63.993 | +1.70% | +0.29% | 1.12x | 5.8 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 146.9675 | 66.614 | 67.184 | +1.97% | +0.17% | 0.86x | 3.2 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 8 | BNB/USD | 435.47 | 66.489 | 68.218 | +2.52% | +0.37% | 0.64x | 2.5 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 43763.4 | 62.851 | 65.528 | +1.71% | +0.33% | 0.57x | 2.9 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LTC/USD | 32.74 | 60.322 | 64.328 | +1.55% | +0.49% | 0.35x | 3.1 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DCR/USD | 9.103 | 55.261 | 42.811 | +1.70% | -0.05% | 2.27x | 2.2 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XRP/USD | 0.74208 | 54.275 | 59.075 | +0.68% | +0.17% | 0.44x | 1.3 | 2026-12-06T02:50:41.765850+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 90.676 | 59.5 | +1.12% | 0.46x |
| 2 | ETH/USD | 75.482 | 1369.17 | +0.56% | 0.47x |
| 3 | HYPE/USD | 74.921 | 60.54 | +0.48% | 1.80x |
| 4 | XMR/USD | 70.498 | 253.08 | +0.40% | 0.90x |
| 5 | BNB/USD | 68.218 | 435.47 | +0.37% | 0.64x |
| 6 | TAO/USD | 67.184 | 146.9675 | +0.17% | 0.86x |
| 7 | XBT/USD | 65.528 | 43763.4 | +0.33% | 0.57x |
| 8 | LTC/USD | 64.328 | 32.74 | +0.49% | 0.35x |
| 9 | XDG/USD | 64.271 | 0.0450864 | +0.29% | 1.10x |
| 10 | LINK/USD | 63.993 | 7.39476 | +0.29% | 1.12x |
| 11 | XRP/USD | 59.075 | 0.74208 | +0.17% | 0.44x |
| 12 | DCR/USD | 42.811 | 9.103 | -0.05% | 2.27x |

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

- Persisted scans: 3191; predictions: 29253; observations: 1935283.
- Matured sampled outcomes across 1/6/24/48h: 81736; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 461 (sampled only; not a success-rate estimate).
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

**Writer:** 47599759502 · **Generation:** 3191 · **Legacy run:** 47599759502
**Main quote time:** 2026-12-06T02:50:49.582889+00:00 · **Legacy report time:** 2026-12-06T02:51:20.238070+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 59.5 | 90.83 | +1.12% | 0.46x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | HYPE/USD ⭐ | 60.54 | 85.32 | +0.48% | 1.80x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD | 1369.17 | 72.94 | +0.56% | 0.47x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 4 | XMR/USD | 253.08 | 71.51 | +0.40% | 0.90x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0450864 | 66.69 | +0.29% | 1.10x | STRONG 78/100 | HIGH 62/100 | Watch |
| 6 | LINK/USD | 7.39476 | 66.67 | +0.29% | 1.12x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD | 146.9675 | 66.61 | +0.17% | 0.86x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 8 | BNB/USD | 435.47 | 66.49 | +0.37% | 0.64x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 43763.4 | 62.85 | +0.33% | 0.57x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 10 | LTC/USD | 32.74 | 60.32 | +0.49% | 0.35x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 11 | DCR/USD | 9.103 | 55.26 | -0.05% | 2.27x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 12 | XRP/USD | 0.74208 | 54.27 | +0.17% | 0.44x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.78 | 91.94 | +0.48% | 1.80x | 55517 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AAVE/USD | 78.07 | 71.17 | +0.18% | 10.07x | 10704 | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0451159 | 66.08 | +0.29% | 1.10x | 26476 | STRONG 78/100 | HIGH 62/100 | Watch |

**Same-run overlap:** HYPE/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
