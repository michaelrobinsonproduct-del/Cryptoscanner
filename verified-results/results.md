# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T13:51:13.761885+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49117099926
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6712384825a465dc64f5f4ca1341d46aa2f2c0a8 (atomic ledger/results publication)
**Ledger generation:** 4010 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5218 | 84.778 | 66.970 | +1.97% | +0.56% | 2.78x | 3.6 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 61.43 | 82.788 | 78.637 | +3.61% | +0.57% | 1.13x | 3.3 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1481.8 | 79.722 | 65.755 | +1.67% | +0.62% | 2.09x | 1.8 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LIGHTER/USD | 2.136 | 71.963 | 68.734 | +7.28% | +1.52% | 0.56x | 18.8 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | XBT/USD | 47952.1 | 70.049 | 59.481 | +0.73% | +0.53% | 1.79x | 1.3 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | DGAI/USD | 0.87259 | 67.157 | 65.086 | +5.64% | +0.59% | 0.91x | 38.8 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | ZEC/USD | 725.1 | 66.097 | 63.477 | +1.56% | +0.64% | 0.94x | 4.8 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 8 | UNI/USD | 3.9399 | 65.081 | 67.281 | +4.05% | +0.69% | 0.44x | 2.0 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.832 | 65.026 | 48.046 | +2.01% | +0.40% | 3.21x | 1.7 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 4.7427 | 63.698 | 70.262 | +11.12% | -0.19% | 0.44x | 15.6 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.5535 | 62.437 | 50.926 | +2.86% | +0.58% | 1.86x | 1.8 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SOL/USD | 57.48 | 61.876 | 58.042 | +0.68% | +0.30% | 1.24x | 3.5 | 2026-12-13T13:51:07.642635+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 78.637 | 61.43 | +0.57% | 1.13x |
| 2 | PIEVERSE/USD | 70.262 | 4.7427 | -0.19% | 0.44x |
| 3 | LIGHTER/USD | 68.734 | 2.136 | +1.52% | 0.56x |
| 4 | UNI/USD | 67.281 | 3.9399 | +0.69% | 0.44x |
| 5 | NEAR/USD | 66.970 | 2.5218 | +0.56% | 2.78x |
| 6 | ETH/USD | 65.755 | 1481.8 | +0.62% | 2.09x |
| 7 | DGAI/USD | 65.086 | 0.87259 | +0.59% | 0.91x |
| 8 | ZEC/USD | 63.477 | 725.1 | +0.64% | 0.94x |
| 9 | XBT/USD | 59.481 | 47952.1 | +0.53% | 1.79x |
| 10 | SOL/USD | 58.042 | 57.48 | +0.30% | 1.24x |
| 11 | DOT/USD | 50.926 | 0.5535 | +0.58% | 1.86x |
| 12 | AVAX/USD | 48.046 | 5.832 | +0.40% | 3.21x |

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

- Persisted scans: 4010; predictions: 38348; observations: 2426376.
- Matured sampled outcomes across 1/6/24/48h: 112531; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 952 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49117099926 · **Generation:** 4010 · **Legacy run:** 49117099926
**Main quote time:** 2026-12-13T13:51:13.761885+00:00 · **Legacy report time:** 2026-12-13T13:52:10.053783+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.5218 | 84.78 | +0.56% | 2.78x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 61.43 | 82.79 | +0.57% | 1.13x | STRONG 86/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD ⭐ | 1481.8 | 79.72 | +0.62% | 2.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LIGHTER/USD | 2.136 | 71.96 | +1.52% | 0.56x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 5 | XBT/USD | 47952.1 | 70.05 | +0.53% | 1.79x | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 6 | DGAI/USD | 0.87259 | 67.16 | +0.59% | 0.91x | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 7 | ZEC/USD | 725.1 | 66.10 | +0.64% | 0.94x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 8 | UNI/USD | 3.9399 | 65.08 | +0.69% | 0.44x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 9 | AVAX/USD | 5.832 | 65.03 | +0.40% | 3.21x | STRONG 88/100 | HIGH 60/100 | Watch |
| 10 | PIEVERSE/USD | 4.7427 | 63.70 | -0.19% | 0.44x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 11 | DOT/USD ⭐ | 0.5535 | 62.44 | +0.58% | 1.86x | STRONG 86/100 | HIGH 60/100 | Consider small entry |
| 12 | SOL/USD | 57.48 | 61.88 | +0.30% | 1.24x | MODERATE 66/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.38 | 90.02 | +0.57% | 1.13x | 7646 | STRONG 90/100 | HIGH 62/100 | Watch |
| 2 | PEPE/USD | 3.662e-06 | 80.61 | +1.10% | 3.67x | 2677 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1481.49 | 77.81 | +0.62% | 2.09x | 28422 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | DOT/USD ⭐ | 0.5529 | 72.65 | +0.58% | 1.86x | 8902 | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 5 | XLM/USD | 0.12539 | 71.46 | +0.66% | 1.32x | 6058 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, ETH/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
