# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T00:26:22.766343+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50558628906
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f419a37ef7f4d0fef135149694e91da51d8e13e3 (atomic ledger/results publication)
**Ledger generation:** 4731 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.133 | 66.097 | 52.346 | +1.95% | -0.25% | 11.36x | 8.6 | 2026-12-20T00:26:14.967577+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DCR/USD | 7.673 | 48.076 | 35.110 | +0.83% | +0.43% | 2.08x | 3.9 | 2026-12-20T00:26:14.967577+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 3.622 | 45.171 | 36.223 | +0.74% | +0.24% | 1.77x | 4.4 | 2026-12-20T00:26:14.967577+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1563 | 41.342 | 36.486 | +1.63% | +0.64% | 1.16x | 12.8 | 2026-12-20T00:26:14.967577+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.00292 | 35.908 | 41.143 | +0.69% | +0.14% | 0.41x | 3.4 | 2026-12-20T00:26:14.967577+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5968 | 31.491 | 34.338 | +0.29% | +0.03% | 0.70x | 1.7 | 2026-12-20T00:26:14.967577+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | AAVE/USD | 96.71 | 28.355 | 34.650 | +0.32% | +0.01% | 0.37x | 6.2 | 2026-12-20T00:26:14.967577+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |
| 8 | PEAQ/USD | 0.01737 | 27.151 | 32.612 | +0.64% | +0.29% | 0.31x | 5.8 | 2026-12-20T00:26:14.967577+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 52.346 | 29.133 | -0.25% | 11.36x |
| 2 | PUMP/USD | 41.143 | 0.00292 | +0.14% | 0.41x |
| 3 | PONS/USD | 36.486 | 0.1563 | +0.64% | 1.16x |
| 4 | PIEVERSE/USD | 36.223 | 3.622 | +0.24% | 1.77x |
| 5 | DCR/USD | 35.110 | 7.673 | +0.43% | 2.08x |
| 6 | AAVE/USD | 34.650 | 96.71 | +0.01% | 0.37x |
| 7 | DOT/USD | 34.338 | 0.5968 | +0.03% | 0.70x |
| 8 | PEAQ/USD | 32.612 | 0.01737 | +0.29% | 0.31x |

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

- Persisted scans: 4731; predictions: 46628; observations: 2858773.
- Matured sampled outcomes across 1/6/24/48h: 137398; gap abstentions: 45134. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50558628906 · **Generation:** 4731 · **Legacy run:** 50558628906
**Main quote time:** 2026-12-20T00:26:22.766343+00:00 · **Legacy report time:** 2026-12-20T00:26:51.992062+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.133 | 66.10 | -0.25% | 11.36x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 2 | DCR/USD ⭐ | 7.673 | 48.08 | +0.43% | 2.08x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 3 | PIEVERSE/USD ⭐ | 3.622 | 45.17 | +0.24% | 1.77x | STRONG 78/100 | HIGH 60/100 | Consider small entry |
| 4 | PONS/USD ⭐ | 0.1563 | 41.34 | +0.64% | 1.16x | MODERATE 61/100 | VERY_HIGH 80/100 | Watch |
| 5 | PUMP/USD | 0.00292 | 35.91 | +0.14% | 0.41x | WEAK 38/100 | VERY_HIGH 70/100 | Watch |
| 6 | DOT/USD | 0.5968 | 31.49 | +0.03% | 0.70x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 7 | AAVE/USD | 96.71 | 28.35 | +0.01% | 0.37x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |
| 8 | PEAQ/USD | 0.01737 | 27.15 | +0.29% | 0.31x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DCR/USD ⭐ | 7.673 | 45.49 | +0.43% | 2.08x | 2916 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 2 | PONS/USD ⭐ | 0.1563 | 44.99 | +0.64% | 1.16x | 5055 | MODERATE 62/100 | VERY_HIGH 80/100 | Watch |
| 3 | PIEVERSE/USD ⭐ | 3.622 | 40.57 | +0.24% | 1.77x | 2907 | STRONG 75/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** DCR/USD, PIEVERSE/USD, PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
