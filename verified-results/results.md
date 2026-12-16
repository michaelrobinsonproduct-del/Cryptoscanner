# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T02:53:55.067789+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49704814324
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 214b839919c28f916378d907a359d81a57e15f10 (atomic ledger/results publication)
**Ledger generation:** 4327 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.58 | 114.998 | 87.783 | +4.85% | +2.44% | 4.10x | 2.3 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DOT/USD | 0.5528 | 85.354 | 60.374 | +3.60% | +2.00% | 3.91x | 1.8 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | STRONG 98/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 23.625 | 84.616 | 62.210 | +2.64% | +3.08% | 1.70x | 6.8 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | STRONG 87/100 | HIGH 65/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1397.27 | 81.177 | 64.156 | +1.31% | +1.07% | 2.17x | 0.1 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | TAO/USD | 147.5045 | 76.582 | 67.444 | +2.14% | +1.49% | 1.17x | 5.1 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 6 | LINK/USD | 7.03 | 76.429 | 62.936 | +1.55% | +1.13% | 1.78x | 3.2 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XBT/USD | 44847.3 | 76.363 | 64.619 | +1.38% | +0.78% | 1.78x | 0.0 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | PEPE/USD | 3.501e-06 | 72.941 | 50.289 | +1.27% | +1.53% | 2.81x | 2.9 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | SOL/USD | 55.58 | 66.797 | 63.805 | +1.39% | +1.13% | 0.74x | 1.8 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ZEC/USD | 625.28 | 66.075 | 62.714 | +1.34% | +1.28% | 0.70x | 3.4 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5369 | 63.679 | 64.120 | +1.44% | +1.00% | 0.46x | 1.9 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.74418 | 62.304 | 58.507 | +0.51% | +0.59% | 1.09x | 0.1 | 2026-12-16T02:53:46.734383+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 87.783 | 42.58 | +2.44% | 4.10x |
| 2 | TAO/USD | 67.444 | 147.5045 | +1.49% | 1.17x |
| 3 | XBT/USD | 64.619 | 44847.3 | +0.78% | 1.78x |
| 4 | ETH/USD | 64.156 | 1397.27 | +1.07% | 2.17x |
| 5 | SUI/USD | 64.120 | 0.5369 | +1.00% | 0.46x |
| 6 | SOL/USD | 63.805 | 55.58 | +1.13% | 0.74x |
| 7 | LINK/USD | 62.936 | 7.03 | +1.13% | 1.78x |
| 8 | ZEC/USD | 62.714 | 625.28 | +1.28% | 0.70x |
| 9 | VVV/USD | 62.210 | 23.625 | +3.08% | 1.70x |
| 10 | DOT/USD | 60.374 | 0.5528 | +2.00% | 3.91x |
| 11 | XRP/USD | 58.507 | 0.74418 | +0.59% | 1.09x |
| 12 | PEPE/USD | 50.289 | 3.501e-06 | +1.53% | 2.81x |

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

- Persisted scans: 4327; predictions: 41818; observations: 2616319.
- Matured sampled outcomes across 1/6/24/48h: 123347; gap abstentions: 38890. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49704814324 · **Generation:** 4327 · **Legacy run:** 49704814324
**Main quote time:** 2026-12-16T02:53:55.067789+00:00 · **Legacy report time:** 2026-12-16T02:54:26.211039+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.58 | 115.00 | +2.44% | 4.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5528 | 85.35 | +2.00% | 3.91x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 23.625 | 84.62 | +3.08% | 1.70x | STRONG 97/100 | HIGH 65/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1397.27 | 81.18 | +1.07% | 2.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TAO/USD ⭐ | 147.5045 | 76.58 | +1.49% | 1.17x | STRONG 83/100 | HIGH 62/100 | Watch |
| 6 | LINK/USD | 7.03 | 76.43 | +1.13% | 1.78x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 44847.3 | 76.36 | +0.78% | 1.78x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 8 | PEPE/USD | 3.501e-06 | 72.94 | +1.53% | 2.81x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 9 | SOL/USD | 55.58 | 66.80 | +1.13% | 0.74x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 10 | ZEC/USD | 625.28 | 66.07 | +1.28% | 0.70x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5369 | 63.68 | +1.00% | 0.46x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.74418 | 62.30 | +0.59% | 1.09x | MODERATE 66/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.54 | 100.00 | +2.44% | 4.10x | 18874 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5529 | 94.44 | +2.00% | 3.91x | 12188 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 147.7372 | 84.77 | +1.49% | 1.17x | 7738 | STRONG 87/100 | HIGH 62/100 | Watch |
| 4 | ZBCN/USD | 0.001455 | 82.00 | +2.54% | 1.67x | 6071 | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 5 | PONS/USD | 0.1442 | 81.73 | +0.98% | 3.10x | 4606 | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 6 | TRUMP/USD | 0.7957 | 80.68 | +2.60% | 1.34x | 4031 | STRONG 80/100 | HIGH 66/100 | Watch |
| 7 | ETH/USD ⭐ | 1397.79 | 75.95 | +1.07% | 2.17x | 45756 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | VVV/USD ⭐ | 23.647 | 75.89 | +3.08% | 1.70x | 8803 | STRONG 88/100 | VERY_HIGH 71/100 | Watch |
| 9 | XBT/USD ⭐ | 44841.6 | 73.79 | +0.78% | 1.78x | 197035 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD, DOT/USD, VVV/USD, ETH/USD, TAO/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
