# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T14:10:35.105533+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47528456106
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3b202840c6847a963f150fc2254287370fe05820 (atomic ledger/results publication)
**Ledger generation:** 3133 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.163 | 104.519 | 87.462 | +7.14% | +0.41% | 5.72x | 25.1 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | STRONG 95/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | TON/USD | 0.733 | 84.909 | 72.105 | +6.70% | -0.41% | 2.48x | 27.4 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.36992 | 79.329 | 77.462 | +8.66% | +0.38% | 1.00x | 16.0 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10639 | 75.584 | 49.758 | +1.06% | +3.31% | 1.93x | 25.4 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 5 | BILL/USD | 0.003397 | 67.904 | 65.921 | +6.82% | +0.56% | 0.92x | 23.5 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 6 | CT/USD | 0.1327 | 67.094 | 61.562 | +6.93% | +0.53% | 1.29x | 30.2 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.04449 | 65.112 | 59.103 | +1.07% | +0.86% | 1.17x | 6.7 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PEPE/USD | 2.848e-06 | 61.502 | 63.068 | +2.41% | +1.18% | 0.26x | 17.6 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XLM/USD | 0.105462 | 60.825 | 61.099 | +1.66% | +0.83% | 0.56x | 11.0 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SKY/USD | 0.04153 | 49.454 | 52.725 | +3.83% | +0.14% | 0.60x | 19.2 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | AUD/USD | 0.65803 | 49.081 | 55.888 | +0.28% | -0.01% | 0.32x | 2.1 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PI/USD | 0.04698 | 48.668 | 47.896 | +3.21% | +1.01% | 0.57x | 10.7 | 2026-12-05T14:10:29.023343+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 87.462 | 23.163 | +0.41% | 5.72x |
| 2 | ASTER/USD | 77.462 | 0.36992 | +0.38% | 1.00x |
| 3 | TON/USD | 72.105 | 0.733 | -0.41% | 2.48x |
| 4 | BILL/USD | 65.921 | 0.003397 | +0.56% | 0.92x |
| 5 | PEPE/USD | 63.068 | 2.848e-06 | +1.18% | 0.26x |
| 6 | CT/USD | 61.562 | 0.1327 | +0.53% | 1.29x |
| 7 | XLM/USD | 61.099 | 0.105462 | +0.83% | 0.56x |
| 8 | HBAR/USD | 59.103 | 0.04449 | +0.86% | 1.17x |
| 9 | AUD/USD | 55.888 | 0.65803 | -0.01% | 0.32x |
| 10 | SKY/USD | 52.725 | 0.04153 | +0.14% | 0.60x |
| 11 | ALGO/USD | 49.758 | 0.10639 | +3.31% | 1.93x |
| 12 | PI/USD | 47.896 | 0.04698 | +1.01% | 0.57x |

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

- Persisted scans: 3133; predictions: 28567; observations: 1900077.
- Matured sampled outcomes across 1/6/24/48h: 79038; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47528456106 · **Generation:** 3133 · **Legacy run:** 47528456106
**Main quote time:** 2026-12-05T14:10:35.105533+00:00 · **Legacy report time:** 2026-12-05T14:11:09.850567+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.163 | 104.52 | +0.41% | 5.72x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | TON/USD | 0.733 | 84.91 | -0.41% | 2.48x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 3 | ASTER/USD | 0.36992 | 79.33 | +0.38% | 1.00x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10639 | 75.58 | +3.31% | 1.93x | STRONG 83/100 | VERY_HIGH 77/100 | Watch |
| 5 | BILL/USD | 0.003397 | 67.90 | +0.56% | 0.92x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 6 | CT/USD ⭐ | 0.1327 | 67.09 | +0.53% | 1.29x | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |
| 7 | HBAR/USD ⭐ | 0.04449 | 65.11 | +0.86% | 1.17x | STRONG 78/100 | HIGH 62/100 | Watch |
| 8 | PEPE/USD | 2.848e-06 | 61.50 | +1.18% | 0.26x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |
| 9 | XLM/USD | 0.105462 | 60.83 | +0.83% | 0.56x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 10 | SKY/USD | 0.04153 | 49.45 | +0.14% | 0.60x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 11 | AUD/USD | 0.65803 | 49.08 | -0.01% | 0.32x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PI/USD | 0.04698 | 48.67 | +1.01% | 0.57x | MODERATE 49/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.26 | 94.23 | +0.41% | 5.72x | 16775 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 2 | ZEUS/USD | 0.00412 | 82.00 | +1.99% | 2.38x | 2652 | STRONG 81/100 | EXTREME 89/100 | Do nothing |
| 3 | CT/USD ⭐ | 0.1327 | 70.15 | +0.53% | 1.29x | 2208 | STRONG 70/100 | VERY_HIGH 72/100 | Watch |
| 4 | HBAR/USD ⭐ | 0.04485 | 62.89 | +0.86% | 1.17x | 33873 | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 5 | ALGO/USD ⭐ | 0.10585 | 55.31 | +3.31% | 1.93x | 36499 | MODERATE 68/100 | EXTREME 87/100 | Do nothing |

**Same-run overlap:** VVV/USD, ALGO/USD, CT/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
