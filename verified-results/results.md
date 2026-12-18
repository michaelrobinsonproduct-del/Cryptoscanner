# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T16:48:47.011611+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50340458905
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bc859e0923d53f6c8a4b416ca50e1cd5cb2c95a1 (atomic ledger/results publication)
**Ledger generation:** 4602 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0087 | 117.980 | 87.775 | +9.16% | +3.04% | 3.10x | 23.0 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | VVV/USD | 28.119 | 100.592 | 92.329 | +7.79% | -0.40% | 2.02x | 14.6 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 3 | HYPE/USD | 65.69 | 86.604 | 89.089 | +5.09% | +0.06% | 0.72x | 3.0 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TAO/USD | 163.4106 | 85.790 | 69.555 | +2.70% | +0.61% | 2.32x | 8.7 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SUI/USD | 0.5815 | 84.064 | 83.620 | +4.21% | +0.22% | 0.93x | 1.7 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1502.06 | 84.001 | 86.261 | +4.64% | +0.40% | 0.58x | 2.5 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.331 | 82.181 | 83.119 | +4.54% | +0.44% | 0.69x | 7.3 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 7.80652 | 80.998 | 84.323 | +4.80% | +0.65% | 0.34x | 6.8 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | EIGEN/USD | 0.0763 | 79.549 | 70.670 | +6.86% | -0.13% | 1.95x | 13.1 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | CC/USD | 0.0765 | 74.689 | 71.192 | +4.52% | +0.30% | 1.20x | 1.3 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XBT/USD | 45665.9 | 71.679 | 68.924 | +1.99% | +0.25% | 1.15x | 0.0 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SOL/USD | 57.04 | 71.255 | 65.865 | +1.80% | +0.74% | 1.17x | 3.5 | 2026-12-18T16:48:39.037670+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 92.329 | 28.119 | -0.40% | 2.02x |
| 2 | HYPE/USD | 89.089 | 65.69 | +0.06% | 0.72x |
| 3 | MON/USD | 87.775 | 0.0087 | +3.04% | 3.10x |
| 4 | ETH/USD | 86.261 | 1502.06 | +0.40% | 0.58x |
| 5 | LINK/USD | 84.323 | 7.80652 | +0.65% | 0.34x |
| 6 | SUI/USD | 83.620 | 0.5815 | +0.22% | 0.93x |
| 7 | NEAR/USD | 83.119 | 2.331 | +0.44% | 0.69x |
| 8 | CC/USD | 71.192 | 0.0765 | +0.30% | 1.20x |
| 9 | EIGEN/USD | 70.670 | 0.0763 | -0.13% | 1.95x |
| 10 | TAO/USD | 69.555 | 163.4106 | +0.61% | 2.32x |
| 11 | XBT/USD | 68.924 | 45665.9 | +0.25% | 1.15x |
| 12 | SOL/USD | 65.865 | 57.04 | +0.74% | 1.17x |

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

- Persisted scans: 4602; predictions: 45088; observations: 2781143.
- Matured sampled outcomes across 1/6/24/48h: 134628; gap abstentions: 41770. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50340458905 · **Generation:** 4602 · **Legacy run:** 50340458905
**Main quote time:** 2026-12-18T16:48:47.011611+00:00 · **Legacy report time:** 2026-12-18T16:49:25.289078+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0087 | 117.98 | +3.04% | 3.10x | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | VVV/USD | 28.119 | 100.59 | -0.40% | 2.02x | STRONG 75/100 | HIGH 67/100 | Watch |
| 3 | HYPE/USD | 65.69 | 86.60 | +0.06% | 0.72x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 4 | TAO/USD ⭐ | 163.4106 | 85.79 | +0.61% | 2.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD | 0.5815 | 84.06 | +0.22% | 0.93x | STRONG 72/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD | 1502.06 | 84.00 | +0.40% | 0.58x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.331 | 82.18 | +0.44% | 0.69x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 7.80652 | 81.00 | +0.65% | 0.34x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 9 | EIGEN/USD | 0.0763 | 79.55 | -0.13% | 1.95x | MODERATE 55/100 | VERY_HIGH 72/100 | Watch |
| 10 | CC/USD ⭐ | 0.0765 | 74.69 | +0.30% | 1.20x | STRONG 82/100 | HIGH 62/100 | Watch |
| 11 | XBT/USD ⭐ | 45665.9 | 71.68 | +0.25% | 1.15x | STRONG 81/100 | HIGH 62/100 | Watch |
| 12 | SOL/USD | 57.04 | 71.25 | +0.74% | 1.17x | STRONG 71/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00874 | 100.00 | +3.04% | 3.10x | 12072 | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | CC/USD ⭐ | 0.07665 | 85.00 | +0.30% | 1.20x | 7662 | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | TAO/USD ⭐ | 163.8 | 84.06 | +0.61% | 2.32x | 8239 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | AAVE/USD | 95.5 | 80.35 | +0.69% | 1.76x | 3648 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 45675.8 | 75.88 | +0.25% | 1.15x | 181311 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** MON/USD, TAO/USD, CC/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
