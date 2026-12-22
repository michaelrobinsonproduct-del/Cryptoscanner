# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T02:28:11.098821+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50953645681
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8c96c713b67b00805306af55f828225be07fcf17 (atomic ledger/results publication)
**Ledger generation:** 4958 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.26 | 93.394 | 76.507 | +3.96% | +0.38% | 2.70x | 10.3 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | STRONG 97/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ONDO/USD | 0.15592 | 92.828 | 86.034 | +5.58% | +0.69% | 1.34x | 16.0 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09721 | 73.453 | 54.262 | +0.85% | +0.84% | 17.74x | 13.4 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | BCH/USD | 180.95 | 64.080 | 49.993 | +2.55% | -0.18% | 4.19x | 9.4 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 42.1 | 58.107 | 59.326 | +1.06% | +0.29% | 0.73x | 2.4 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1493.72 | 57.540 | 58.712 | +0.54% | +0.37% | 0.70x | 0.1 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XLM/USD | 0.111719 | 57.119 | 50.664 | +0.29% | +0.42% | 1.44x | 0.1 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XBT/USD | 45318.2 | 56.478 | 59.973 | +0.71% | +0.50% | 0.40x | 0.0 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ZEC/USD | 610.87 | 50.289 | 55.563 | +0.27% | +0.38% | 0.28x | 2.6 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.922e-06 | 38.036 | 35.095 | +0.26% | +0.36% | 1.11x | 5.1 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.002619 | 32.171 | 36.666 | +1.12% | +0.46% | 0.32x | 7.6 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | BNB/USD | 443.4 | 30.877 | 37.634 | +0.55% | +0.36% | 0.15x | 4.1 | 2026-12-22T02:28:02.590445+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 86.034 | 0.15592 | +0.69% | 1.34x |
| 2 | VVV/USD | 76.507 | 30.26 | +0.38% | 2.70x |
| 3 | XBT/USD | 59.973 | 45318.2 | +0.50% | 0.40x |
| 4 | LTC/USD | 59.326 | 42.1 | +0.29% | 0.73x |
| 5 | ETH/USD | 58.712 | 1493.72 | +0.37% | 0.70x |
| 6 | ZEC/USD | 55.563 | 610.87 | +0.38% | 0.28x |
| 7 | ALGO/USD | 54.262 | 0.09721 | +0.84% | 17.74x |
| 8 | XLM/USD | 50.664 | 0.111719 | +0.42% | 1.44x |
| 9 | BCH/USD | 49.993 | 180.95 | -0.18% | 4.19x |
| 10 | BNB/USD | 37.634 | 443.4 | +0.36% | 0.15x |
| 11 | PUMP/USD | 36.666 | 0.002619 | +0.46% | 0.32x |
| 12 | PEPE/USD | 35.095 | 3.922e-06 | +0.36% | 1.11x |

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

- Persisted scans: 4958; predictions: 48211; observations: 2995748.
- Matured sampled outcomes across 1/6/24/48h: 141787; gap abstentions: 48564. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50953645681 · **Generation:** 4958 · **Legacy run:** 50953645681
**Main quote time:** 2026-12-22T02:28:11.098821+00:00 · **Legacy report time:** 2026-12-22T02:29:01.062850+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.26 | 93.39 | +0.38% | 2.70x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.15592 | 92.83 | +0.69% | 1.34x | STRONG 96/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.09721 | 73.45 | +0.84% | 17.74x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 4 | BCH/USD | 180.95 | 64.08 | -0.18% | 4.19x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD | 42.1 | 58.11 | +0.29% | 0.73x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1493.72 | 57.54 | +0.37% | 0.70x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | XLM/USD ⭐ | 0.111719 | 57.12 | +0.42% | 1.44x | STRONG 84/100 | HIGH 55/100 | Watch |
| 8 | XBT/USD | 45318.2 | 56.48 | +0.50% | 0.40x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | ZEC/USD | 610.87 | 50.29 | +0.38% | 0.28x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEPE/USD | 3.922e-06 | 38.04 | +0.36% | 1.11x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 11 | PUMP/USD | 0.002619 | 32.17 | +0.46% | 0.32x | MODERATE 46/100 | VERY_HIGH 75/100 | Watch |
| 12 | BNB/USD | 443.4 | 30.88 | +0.36% | 0.15x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.1564 | 88.40 | +0.69% | 1.34x | 26607 | STRONG 89/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD ⭐ | 30.167 | 87.92 | +0.38% | 2.70x | 8219 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.097 | 55.11 | +0.84% | 17.74x | 9956 | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 4 | XLM/USD ⭐ | 0.111729 | 48.33 | +0.42% | 1.44x | 7998 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, ONDO/USD, ALGO/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
