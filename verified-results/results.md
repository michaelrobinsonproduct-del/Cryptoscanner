# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T00:30:52.799733+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49941015621
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e485b6ab1f7c255f7c710cff761c0d3895835f29 (atomic ledger/results publication)
**Ledger generation:** 4438 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1362.81 | 74.699 | 57.024 | +0.29% | +0.54% | 3.21x | 0.1 | 2026-12-17T00:30:46.600016+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 44171.8 | 64.763 | 56.997 | +0.43% | +0.41% | 1.57x | 2.1 | 2026-12-17T00:30:46.600016+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.65e-06 | 62.135 | 47.082 | +0.47% | +0.25% | 2.38x | 2.7 | 2026-12-17T00:30:46.600016+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03286 | 61.040 | 45.277 | +1.08% | +0.15% | 2.67x | 12.2 | 2026-12-17T00:30:46.600016+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 64.06 | 54.961 | 59.167 | +0.82% | +0.33% | 0.41x | 3.1 | 2026-12-17T00:30:46.600016+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | VVV/USD | 25.004 | 48.858 | 51.409 | +1.13% | +0.69% | 0.40x | 10.4 | 2026-12-17T00:30:46.600016+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SENT/USD | 0.027724 | 47.235 | 45.208 | +2.79% | +0.45% | 0.98x | 12.0 | 2026-12-17T00:30:46.600016+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | AUD/USD | 0.64104 | 46.377 | 39.909 | +0.29% | +0.04% | 1.63x | 4.2 | 2026-12-17T00:30:46.600016+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 9 | PONS/USD | 0.1434 | 37.262 | 29.401 | +0.70% | -0.07% | 1.82x | 14.0 | 2026-12-17T00:30:46.600016+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | BASED/USD | 0.06054 | 36.458 | 27.176 | +1.49% | +1.84% | 1.01x | 43.1 | 2026-12-17T00:30:46.600016+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 11 | FARTCOIN/USD | 0.06335 | 29.855 | 36.345 | +0.80% | +0.06% | 0.32x | 17.4 | 2026-12-17T00:30:46.600016+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 59.167 | 64.06 | +0.33% | 0.41x |
| 2 | ETH/USD | 57.024 | 1362.81 | +0.54% | 3.21x |
| 3 | XBT/USD | 56.997 | 44171.8 | +0.41% | 1.57x |
| 4 | VVV/USD | 51.409 | 25.004 | +0.69% | 0.40x |
| 5 | PEPE/USD | 47.082 | 3.65e-06 | +0.25% | 2.38x |
| 6 | NIGHT/USD | 45.277 | 0.03286 | +0.15% | 2.67x |
| 7 | SENT/USD | 45.208 | 0.027724 | +0.45% | 0.98x |
| 8 | AUD/USD | 39.909 | 0.64104 | +0.04% | 1.63x |
| 9 | FARTCOIN/USD | 36.345 | 0.06335 | +0.06% | 0.32x |
| 10 | PONS/USD | 29.401 | 0.1434 | -0.07% | 1.82x |
| 11 | BASED/USD | 27.176 | 0.06054 | +1.84% | 1.01x |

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

- Persisted scans: 4438; predictions: 43128; observations: 2682891.
- Matured sampled outcomes across 1/6/24/48h: 127027; gap abstentions: 40486. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49941015621 · **Generation:** 4438 · **Legacy run:** 49941015621
**Main quote time:** 2026-12-17T00:30:52.799733+00:00 · **Legacy report time:** 2026-12-17T00:31:30.336125+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1362.81 | 74.70 | +0.54% | 3.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 44171.8 | 64.76 | +0.41% | 1.57x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.65e-06 | 62.13 | +0.25% | 2.38x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.03286 | 61.04 | +0.15% | 2.67x | STRONG 81/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 64.06 | 54.96 | +0.33% | 0.41x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | VVV/USD | 25.004 | 48.86 | +0.69% | 0.40x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 7 | SENT/USD | 0.027724 | 47.23 | +0.45% | 0.98x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 8 | AUD/USD | 0.64104 | 46.38 | +0.04% | 1.63x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 9 | PONS/USD | 0.1434 | 37.26 | -0.07% | 1.82x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | BASED/USD ⭐ | 0.06054 | 36.46 | +1.84% | 1.01x | MODERATE 48/100 | VERY_HIGH 84/100 | Watch |
| 11 | FARTCOIN/USD | 0.06335 | 29.86 | +0.06% | 0.32x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1362.31 | 64.55 | +0.54% | 3.21x | 52148 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 44185.9 | 61.07 | +0.41% | 1.57x | 204790 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 3 | BASED/USD ⭐ | 0.06061 | 51.83 | +1.84% | 1.01x | 5922 | MODERATE 66/100 | HIGH 68/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.03286 | 50.36 | +0.15% | 2.67x | 18838 | STRONG 80/100 | HIGH 55/100 | Watch |
| 5 | PEPE/USD ⭐ | 3.65e-06 | 47.04 | +0.25% | 2.38x | 4793 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 6 | AVAX/USD | 5.69 | 38.79 | +0.05% | 3.68x | 3989 | MODERATE 64/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD, XBT/USD, PEPE/USD, NIGHT/USD, BASED/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
