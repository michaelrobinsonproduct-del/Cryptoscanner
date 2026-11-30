# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T04:09:26.487480+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46350930584
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** a9db9a920c62e475c6059e6b781dba12c93f01f1 (atomic ledger/results publication)
**Ledger generation:** 2395 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.94298 | 72.586 | 58.586 | +0.56% | -0.20% | 3.01x | 0.6 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.9923 | 71.987 | 62.882 | +1.29% | +0.22% | 1.80x | 2.3 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.6585 | 66.692 | 56.577 | +0.44% | +0.08% | 1.97x | 3.0 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 769.35 | 66.039 | 72.008 | +2.52% | +0.05% | 0.38x | 1.3 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ADA/USD | 0.144595 | 65.188 | 50.782 | +0.32% | -0.12% | 3.28x | 0.1 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1675.5 | 61.362 | 63.838 | +1.27% | +0.08% | 0.71x | 0.1 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ZAMA/USD | 0.05465 | 61.059 | 65.253 | +5.38% | +0.04% | 0.56x | 7.3 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | HYPE/USD | 67.07 | 60.585 | 66.152 | +1.81% | -0.09% | 0.49x | 3.0 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0578044 | 59.674 | 57.945 | +0.64% | -0.02% | 1.18x | 0.5 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.546e-06 | 59.445 | 56.729 | +2.16% | +0.14% | 1.20x | 5.6 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SOL/USD | 71.9 | 58.679 | 59.997 | +0.81% | -0.01% | 0.88x | 1.4 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | XBT/USD | 60388.6 | 54.877 | 60.066 | +0.72% | +0.01% | 0.48x | 0.0 | 2026-11-30T04:09:17.449768+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 72.008 | 769.35 | +0.05% | 0.38x |
| 2 | HYPE/USD | 66.152 | 67.07 | -0.09% | 0.49x |
| 3 | ZAMA/USD | 65.253 | 0.05465 | +0.04% | 0.56x |
| 4 | ETH/USD | 63.838 | 1675.5 | +0.08% | 0.71x |
| 5 | NEAR/USD | 62.882 | 2.9923 | +0.22% | 1.80x |
| 6 | XBT/USD | 60.066 | 60388.6 | +0.01% | 0.48x |
| 7 | SOL/USD | 59.997 | 71.9 | -0.01% | 0.88x |
| 8 | XRP/USD | 58.586 | 0.94298 | -0.20% | 3.01x |
| 9 | XDG/USD | 57.945 | 0.0578044 | -0.02% | 1.18x |
| 10 | PEPE/USD | 56.729 | 3.546e-06 | +0.14% | 1.20x |
| 11 | SUI/USD | 56.577 | 0.6585 | +0.08% | 1.97x |
| 12 | ADA/USD | 50.782 | 0.144595 | -0.12% | 3.28x |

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

- Persisted scans: 2395; predictions: 21089; observations: 1450969.
- Matured sampled outcomes across 1/6/24/48h: 54208; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46350930584 · **Generation:** 2395 · **Legacy run:** 46350930584
**Main quote time:** 2026-11-30T04:09:26.487480+00:00 · **Legacy report time:** 2026-11-30T04:10:32.120445+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.94298 | 72.59 | -0.20% | 3.01x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.9923 | 71.99 | +0.22% | 1.80x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD | 0.6585 | 66.69 | +0.08% | 1.97x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 769.35 | 66.04 | +0.05% | 0.38x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 5 | ADA/USD | 0.144595 | 65.19 | -0.12% | 3.28x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1675.5 | 61.36 | +0.08% | 0.71x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 7 | ZAMA/USD | 0.05465 | 61.06 | +0.04% | 0.56x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 8 | HYPE/USD | 67.07 | 60.59 | -0.09% | 0.49x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0578044 | 59.67 | -0.02% | 1.18x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | PEPE/USD | 3.546e-06 | 59.45 | +0.14% | 1.20x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 11 | SOL/USD | 71.9 | 58.68 | -0.01% | 0.88x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 12 | XBT/USD | 60388.6 | 54.88 | +0.01% | 0.48x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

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
