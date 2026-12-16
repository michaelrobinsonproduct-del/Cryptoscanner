# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T22:46:44.849767+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49923103607
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d36231c3ce25863f5bb33b862e63e673a82122c5 (atomic ledger/results publication)
**Ledger generation:** 4430 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 642.5 | 103.088 | 82.451 | +4.13% | +1.13% | 3.50x | 3.0 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 149.5175 | 93.165 | 76.538 | +3.54% | +0.33% | 2.60x | 6.4 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 24.594 | 88.249 | 90.436 | +6.85% | -0.25% | 0.91x | 6.9 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 4 | FARTCOIN/USD | 0.06471 | 84.485 | 77.362 | +11.26% | +1.46% | 0.98x | 10.8 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.594e-06 | 76.592 | 69.438 | +3.96% | +0.56% | 1.44x | 5.6 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TON/USD | 0.734 | 70.161 | 63.028 | +5.31% | +0.82% | 1.30x | 13.6 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 4.7373 | 63.943 | 71.025 | +7.73% | -0.17% | 0.38x | 13.3 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.1007 | 63.006 | 66.286 | +4.46% | +0.20% | 0.57x | 19.9 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | HYPE/USD | 62.98 | 58.651 | 64.926 | +1.53% | +0.32% | 0.21x | 1.6 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.279904 | 56.671 | 43.267 | +0.42% | -0.32% | 2.99x | 2.5 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | INJ/USD | 4.707 | 53.787 | 36.654 | +0.66% | +0.43% | 3.64x | 6.4 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.65 | 53.720 | 58.284 | +2.91% | +0.28% | 0.40x | 5.3 | 2026-12-16T22:46:36.592025+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.436 | 24.594 | -0.25% | 0.91x |
| 2 | ZEC/USD | 82.451 | 642.5 | +1.13% | 3.50x |
| 3 | FARTCOIN/USD | 77.362 | 0.06471 | +1.46% | 0.98x |
| 4 | TAO/USD | 76.538 | 149.5175 | +0.33% | 2.60x |
| 5 | PIEVERSE/USD | 71.025 | 4.7373 | -0.17% | 0.38x |
| 6 | PEPE/USD | 69.438 | 3.594e-06 | +0.56% | 1.44x |
| 7 | ENA/USD | 66.286 | 0.1007 | +0.20% | 0.57x |
| 8 | HYPE/USD | 64.926 | 62.98 | +0.32% | 0.21x |
| 9 | TON/USD | 63.028 | 0.734 | +0.82% | 1.30x |
| 10 | AVAX/USD | 58.284 | 5.65 | +0.28% | 0.40x |
| 11 | TRX/USD | 43.267 | 0.279904 | -0.32% | 2.99x |
| 12 | INJ/USD | 36.654 | 4.707 | +0.43% | 3.64x |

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

- Persisted scans: 4430; predictions: 43041; observations: 2678083.
- Matured sampled outcomes across 1/6/24/48h: 126727; gap abstentions: 40430. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49923103607 · **Generation:** 4430 · **Legacy run:** 49923103607
**Main quote time:** 2026-12-16T22:46:44.849767+00:00 · **Legacy report time:** 2026-12-16T22:47:21.968297+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 642.5 | 103.09 | +1.13% | 3.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 149.5175 | 93.16 | +0.33% | 2.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 24.594 | 88.25 | -0.25% | 0.91x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 4 | FARTCOIN/USD | 0.06471 | 84.48 | +1.46% | 0.98x | MODERATE 67/100 | HIGH 68/100 | Watch |
| 5 | PEPE/USD ⭐ | 3.594e-06 | 76.59 | +0.56% | 1.44x | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | TON/USD | 0.734 | 70.16 | +0.82% | 1.30x | STRONG 75/100 | HIGH 66/100 | Watch |
| 7 | PIEVERSE/USD | 4.7373 | 63.94 | -0.17% | 0.38x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 8 | ENA/USD | 0.1007 | 63.01 | +0.20% | 0.57x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 9 | HYPE/USD | 62.98 | 58.65 | +0.32% | 0.21x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.279904 | 56.67 | -0.32% | 2.99x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | INJ/USD | 4.707 | 53.79 | +0.43% | 3.64x | STRONG 82/100 | HIGH 60/100 | Watch |
| 12 | AVAX/USD | 5.65 | 53.72 | +0.28% | 0.40x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 642.06 | 100.00 | +1.13% | 3.50x | 26959 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 149.5175 | 89.21 | +0.33% | 2.60x | 8159 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.594e-06 | 85.52 | +0.56% | 1.44x | 4688 | STRONG 98/100 | HIGH 55/100 | Watch |
| 4 | FIL/USD | 0.3927 | 74.23 | +0.59% | 4.49x | 1836 | STRONG 92/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, TAO/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
