# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T23:28:49.382911+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46994337525
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9edef0bfab0508d6a5988b020afa8ae591bc6ff3 (atomic ledger/results publication)
**Ledger generation:** 2788 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00916 | 88.014 | 83.789 | +6.26% | +0.22% | 1.31x | 10.9 | 2026-12-02T23:28:43.321594+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PNUT/USD | 0.02948 | 79.887 | 70.797 | +6.58% | -1.18% | 4.37x | 10.2 | 2026-12-02T23:28:43.321594+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 3 | XAUT/USD | 3641.8 | 57.267 | 43.144 | +1.46% | -0.18% | 23.30x | 0.3 | 2026-12-02T23:28:43.321594+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 4 | CC/USD | 0.07548 | 50.381 | 38.155 | +0.63% | -0.55% | 3.25x | 4.0 | 2026-12-02T23:28:43.321594+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 5 | PONS/USD | 0.121 | 48.636 | 59.178 | +4.58% | -0.57% | 0.23x | 8.3 | 2026-12-02T23:28:43.321594+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 3.1653 | 47.570 | 58.192 | +0.55% | -1.12% | 0.50x | 1.3 | 2026-12-02T23:28:43.321594+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.290884 | 41.651 | 44.855 | +0.91% | -0.03% | 0.70x | 0.0 | 2026-12-02T23:28:43.321594+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | AUD/USD | 0.66436 | 32.925 | 37.114 | +0.30% | +0.03% | 0.57x | 0.8 | 2026-12-02T23:28:43.321594+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | BCH/USD | 213.2 | 28.147 | 36.393 | +0.40% | -0.22% | 0.29x | 2.8 | 2026-12-02T23:28:43.321594+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | SYRUP/USD | 0.07498 | 19.865 | 22.965 | +0.74% | +0.21% | 0.58x | 26.7 | 2026-12-02T23:28:43.321594+00:00 | Not calibrated | WEAK 30/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 83.789 | 0.00916 | +0.22% | 1.31x |
| 2 | PNUT/USD | 70.797 | 0.02948 | -1.18% | 4.37x |
| 3 | PONS/USD | 59.178 | 0.121 | -0.57% | 0.23x |
| 4 | NEAR/USD | 58.192 | 3.1653 | -1.12% | 0.50x |
| 5 | TRX/USD | 44.855 | 0.290884 | -0.03% | 0.70x |
| 6 | XAUT/USD | 43.144 | 3641.8 | -0.18% | 23.30x |
| 7 | CC/USD | 38.155 | 0.07548 | -0.55% | 3.25x |
| 8 | AUD/USD | 37.114 | 0.66436 | +0.03% | 0.57x |
| 9 | BCH/USD | 36.393 | 213.2 | -0.22% | 0.29x |
| 10 | SYRUP/USD | 22.965 | 0.07498 | +0.21% | 0.58x |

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

- Persisted scans: 2788; predictions: 25517; observations: 1690769.
- Matured sampled outcomes across 1/6/24/48h: 70828; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 352 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46994337525 · **Generation:** 2788 · **Legacy run:** 46994337525
**Main quote time:** 2026-12-02T23:28:49.382911+00:00 · **Legacy report time:** 2026-12-02T23:30:03.906017+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00916 | 88.01 | +0.22% | 1.31x | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | PNUT/USD | 0.02948 | 79.89 | -1.18% | 4.37x | MODERATE 65/100 | VERY_HIGH 83/100 | Watch |
| 3 | XAUT/USD | 3641.8 | 57.27 | -0.18% | 23.30x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 4 | CC/USD | 0.07548 | 50.38 | -0.55% | 3.25x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 5 | PONS/USD | 0.121 | 48.64 | -0.57% | 0.23x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 6 | NEAR/USD | 3.1653 | 47.57 | -1.12% | 0.50x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | TRX/USD | 0.290884 | 41.65 | -0.03% | 0.70x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | AUD/USD | 0.66436 | 32.92 | +0.03% | 0.57x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 9 | BCH/USD | 213.2 | 28.15 | -0.22% | 0.29x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | SYRUP/USD | 0.07498 | 19.86 | +0.21% | 0.58x | WEAK 30/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00917 | 80.58 | +0.22% | 1.17x | 14539 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
