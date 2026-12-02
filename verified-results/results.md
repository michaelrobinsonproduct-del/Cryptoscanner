# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T23:17:02.230154+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46991970668
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 3b2ade89c983fee0a59a3a8074179317724d89d6 (atomic ledger/results publication)
**Ledger generation:** 2787 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 12s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00916 | 97.143 | 83.777 | +6.26% | -0.33% | 3.02x | 10.9 | 2026-12-02T23:16:50.670022+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PNUT/USD | 0.02955 | 78.888 | 67.417 | +6.83% | -0.71% | 5.14x | 16.9 | 2026-12-02T23:16:50.670022+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.1973 | 63.418 | 61.401 | +1.56% | -0.86% | 1.63x | 9.1 | 2026-12-02T23:16:50.670022+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XAUT/USD | 3645 | 58.415 | 43.758 | +1.55% | -0.07% | 7.80x | 0.3 | 2026-12-02T23:16:50.670022+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TAO/USD | 182.4211 | 55.782 | 48.598 | +0.43% | -0.77% | 2.10x | 6.5 | 2026-12-02T23:16:50.670022+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | AUD/USD | 0.66416 | 51.770 | 36.830 | +0.27% | -0.01% | 3.60x | 0.8 | 2026-12-02T23:16:50.670022+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 7 | PONS/USD | 0.121 | 47.549 | 55.090 | +4.58% | -1.22% | 0.86x | 16.5 | 2026-12-02T23:16:50.670022+00:00 | Not calibrated | WEAK 24/100 | EXTREME 90/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.291036 | 39.984 | 44.897 | +0.96% | -0.05% | 0.53x | 0.7 | 2026-12-02T23:16:50.670022+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.0755 | 28.775 | 35.659 | +0.65% | -0.47% | 0.55x | 9.3 | 2026-12-02T23:16:50.670022+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | SYRUP/USD | 0.07482 | 20.479 | 28.099 | +0.52% | -0.13% | 0.30x | 13.4 | 2026-12-02T23:16:50.670022+00:00 | Not calibrated | WEAK 10/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 83.777 | 0.00916 | -0.33% | 3.02x |
| 2 | PNUT/USD | 67.417 | 0.02955 | -0.71% | 5.14x |
| 3 | NEAR/USD | 61.401 | 3.1973 | -0.86% | 1.63x |
| 4 | PONS/USD | 55.090 | 0.121 | -1.22% | 0.86x |
| 5 | TAO/USD | 48.598 | 182.4211 | -0.77% | 2.10x |
| 6 | TRX/USD | 44.897 | 0.291036 | -0.05% | 0.53x |
| 7 | XAUT/USD | 43.758 | 3645 | -0.07% | 7.80x |
| 8 | AUD/USD | 36.830 | 0.66416 | -0.01% | 3.60x |
| 9 | CC/USD | 35.659 | 0.0755 | -0.47% | 0.55x |
| 10 | SYRUP/USD | 28.099 | 0.07482 | -0.13% | 0.30x |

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

- Persisted scans: 2787; predictions: 25507; observations: 1690159.
- Matured sampled outcomes across 1/6/24/48h: 70768; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 352 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46991970668 · **Generation:** 2787 · **Legacy run:** 46991970668
**Main quote time:** 2026-12-02T23:17:02.230154+00:00 · **Legacy report time:** 2026-12-02T23:18:21.708301+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00916 | 97.14 | -0.33% | 3.02x | STRONG 74/100 | HIGH 67/100 | Watch |
| 2 | PNUT/USD | 0.02955 | 78.89 | -0.71% | 5.14x | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |
| 3 | NEAR/USD | 3.1973 | 63.42 | -0.86% | 1.63x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 4 | XAUT/USD | 3645 | 58.42 | -0.07% | 7.80x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 5 | TAO/USD | 182.4211 | 55.78 | -0.77% | 2.10x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | AUD/USD | 0.66416 | 51.77 | -0.01% | 3.60x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 7 | PONS/USD | 0.121 | 47.55 | -1.22% | 0.86x | WEAK 24/100 | EXTREME 90/100 | Do nothing |
| 8 | TRX/USD | 0.291036 | 39.98 | -0.05% | 0.53x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | CC/USD | 0.0755 | 28.77 | -0.47% | 0.55x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | SYRUP/USD | 0.07482 | 20.48 | -0.13% | 0.30x | WEAK 10/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02707 | 90.44 | +0.44% | 3.71x | 11687 | STRONG 85/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
