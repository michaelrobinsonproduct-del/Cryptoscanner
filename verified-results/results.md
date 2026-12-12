# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T23:15:37.662779+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49038474123
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f4631c4d34ba9b5aaf977b8fd8a275c7e1de5d53 (atomic ledger/results publication)
**Ledger generation:** 3946 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 123.46 | 87.424 | 86.274 | +8.42% | -2.06% | 2.15x | 9.7 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | STRONG 74/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | XBT/USD | 47513.3 | 73.115 | 63.649 | +1.24% | -1.11% | 2.56x | 0.0 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | MODERATE 67/100 | HIGH 65/100 | Watch | WATCH |
| 3 | FLR/USD | 0.004299 | 72.711 | 66.186 | +7.13% | -1.58% | 2.44x | 21.0 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | LTC/USD | 39.65 | 70.272 | 68.907 | +2.56% | -1.35% | 1.81x | 7.6 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | MODERATE 55/100 | HIGH 65/100 | Do nothing | WATCH |
| 5 | MON/USD | 0.00722 | 67.696 | 72.753 | +11.08% | -0.41% | 0.70x | 27.7 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1454 | 65.820 | 55.965 | +0.36% | -1.03% | 3.52x | 3.1 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | MODERATE 63/100 | HIGH 65/100 | Watch | WATCH |
| 7 | TNSR/USD | 0.01589 | 58.481 | 66.502 | +7.44% | -0.06% | 0.23x | 18.8 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | AAVE/USD | 89.4 | 53.421 | 43.623 | +1.07% | -1.04% | 3.16x | 4.5 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | MODERATE 57/100 | HIGH 65/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.704 | 51.084 | 40.517 | +0.42% | -0.89% | 4.18x | 5.3 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 10 | SKY/USD | 0.04144 | 49.117 | 39.133 | +1.77% | -1.00% | 12.72x | 9.7 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 11 | ZEC/USD | 719.04 | 43.017 | 53.223 | +0.29% | -1.25% | 0.60x | 7.7 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.272727 | 42.716 | 47.189 | +1.90% | -0.10% | 0.60x | 3.2 | 2026-12-12T23:15:30.089115+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 86.274 | 123.46 | -2.06% | 2.15x |
| 2 | MON/USD | 72.753 | 0.00722 | -0.41% | 0.70x |
| 3 | LTC/USD | 68.907 | 39.65 | -1.35% | 1.81x |
| 4 | TNSR/USD | 66.502 | 0.01589 | -0.06% | 0.23x |
| 5 | FLR/USD | 66.186 | 0.004299 | -1.58% | 2.44x |
| 6 | XBT/USD | 63.649 | 47513.3 | -1.11% | 2.56x |
| 7 | ETH/USD | 55.965 | 1454 | -1.03% | 3.52x |
| 8 | ZEC/USD | 53.223 | 719.04 | -1.25% | 0.60x |
| 9 | TRX/USD | 47.189 | 0.272727 | -0.10% | 0.60x |
| 10 | AAVE/USD | 43.623 | 89.4 | -1.04% | 3.16x |
| 11 | AVAX/USD | 40.517 | 5.704 | -0.89% | 4.18x |
| 12 | SKY/USD | 39.133 | 0.04144 | -1.00% | 12.72x |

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

- Persisted scans: 3946; predictions: 37589; observations: 2387848.
- Matured sampled outcomes across 1/6/24/48h: 109542; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 882 (sampled only; not a success-rate estimate).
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

**Writer:** 49038474123 · **Generation:** 3946 · **Legacy run:** 49038474123
**Main quote time:** 2026-12-12T23:15:37.662779+00:00 · **Legacy report time:** 2026-12-12T23:16:22.200900+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 123.46 | 87.42 | -2.06% | 2.15x | STRONG 74/100 | HIGH 65/100 | Do nothing |
| 2 | XBT/USD | 47513.3 | 73.12 | -1.11% | 2.56x | MODERATE 67/100 | HIGH 65/100 | Watch |
| 3 | FLR/USD | 0.004299 | 72.71 | -1.58% | 2.44x | MODERATE 56/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | LTC/USD | 39.65 | 70.27 | -1.35% | 1.81x | MODERATE 55/100 | HIGH 65/100 | Do nothing |
| 5 | MON/USD | 0.00722 | 67.70 | -0.41% | 0.70x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 6 | ETH/USD | 1454 | 65.82 | -1.03% | 3.52x | MODERATE 63/100 | HIGH 65/100 | Watch |
| 7 | TNSR/USD | 0.01589 | 58.48 | -0.06% | 0.23x | WEAK 29/100 | EXTREME 94/100 | Do nothing |
| 8 | AAVE/USD | 89.4 | 53.42 | -1.04% | 3.16x | MODERATE 57/100 | HIGH 65/100 | Watch |
| 9 | AVAX/USD | 5.704 | 51.08 | -0.89% | 4.18x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 10 | SKY/USD | 0.04144 | 49.12 | -1.00% | 12.72x | MODERATE 55/100 | VERY_HIGH 77/100 | Watch |
| 11 | ZEC/USD | 719.04 | 43.02 | -1.25% | 0.60x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | TRX/USD | 0.272727 | 42.72 | -0.10% | 0.60x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
