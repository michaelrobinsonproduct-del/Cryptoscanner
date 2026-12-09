# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T00:23:39.477020+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48194983548
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3969adc7d53a499cb9b7d417994d897f3426a9a9 (atomic ledger/results publication)
**Ledger generation:** 3473 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1121 | 75.928 | 61.378 | +2.19% | +1.45% | 1.73x | 17.9 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 59.61 | 72.764 | 56.745 | +0.49% | +0.51% | 2.35x | 3.4 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ADA/USD | 0.12805 | 72.567 | 56.414 | +0.41% | +0.23% | 9.18x | 3.0 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LTC/USD | 35.13 | 66.733 | 57.382 | +0.54% | +0.46% | 1.71x | 2.8 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.9487 | 65.743 | 55.864 | +0.51% | +0.07% | 1.95x | 5.4 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 59.94 | 59.625 | 57.215 | +0.44% | +0.20% | 1.14x | 1.7 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XLM/USD | 0.121843 | 57.526 | 50.479 | +0.47% | +0.08% | 1.67x | 2.1 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ZEC/USD | 774.24 | 56.765 | 57.171 | +0.59% | -0.11% | 1.01x | 3.9 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 9 | AAVE/USD | 88.8 | 56.733 | 40.320 | +0.33% | +0.28% | 15.97x | 3.4 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XBT/USD | 47415.6 | 50.982 | 56.792 | +0.26% | +0.11% | 0.36x | 0.0 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ETH/USD | 1433.13 | 50.106 | 57.293 | +0.33% | +0.07% | 0.25x | 0.1 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.048654 | 49.670 | 55.913 | +0.27% | +0.24% | 0.25x | 0.4 | 2026-12-09T00:23:32.795856+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 61.378 | 0.1121 | +1.45% | 1.73x |
| 2 | LTC/USD | 57.382 | 35.13 | +0.46% | 1.71x |
| 3 | ETH/USD | 57.293 | 1433.13 | +0.07% | 0.25x |
| 4 | SOL/USD | 57.215 | 59.94 | +0.20% | 1.14x |
| 5 | ZEC/USD | 57.171 | 774.24 | -0.11% | 1.01x |
| 6 | XBT/USD | 56.792 | 47415.6 | +0.11% | 0.36x |
| 7 | HYPE/USD | 56.745 | 59.61 | +0.51% | 2.35x |
| 8 | ADA/USD | 56.414 | 0.12805 | +0.23% | 9.18x |
| 9 | XDG/USD | 55.913 | 0.048654 | +0.24% | 0.25x |
| 10 | NEAR/USD | 55.864 | 2.9487 | +0.07% | 1.95x |
| 11 | XLM/USD | 50.479 | 0.121843 | +0.08% | 1.67x |
| 12 | AAVE/USD | 40.320 | 88.8 | +0.28% | 15.97x |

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

- Persisted scans: 3473; predictions: 32587; observations: 2105626.
- Matured sampled outcomes across 1/6/24/48h: 92150; gap abstentions: 35154. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48194983548 · **Generation:** 3473 · **Legacy run:** 48194983548
**Main quote time:** 2026-12-09T00:23:39.477020+00:00 · **Legacy report time:** 2026-12-09T00:24:09.579630+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1121 | 75.93 | +1.45% | 1.73x | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 59.61 | 72.76 | +0.51% | 2.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ADA/USD ⭐ | 0.12805 | 72.57 | +0.23% | 9.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 35.13 | 66.73 | +0.46% | 1.71x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 5 | NEAR/USD ⭐ | 2.9487 | 65.74 | +0.07% | 1.95x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD ⭐ | 59.94 | 59.63 | +0.20% | 1.14x | STRONG 75/100 | HIGH 62/100 | Watch |
| 7 | XLM/USD ⭐ | 0.121843 | 57.53 | +0.08% | 1.67x | STRONG 74/100 | HIGH 55/100 | Watch |
| 8 | ZEC/USD | 774.24 | 56.76 | -0.11% | 1.01x | WEAK 38/100 | HIGH 68/100 | Watch |
| 9 | AAVE/USD | 88.8 | 56.73 | +0.28% | 15.97x | STRONG 83/100 | HIGH 55/100 | Watch |
| 10 | XBT/USD | 47415.6 | 50.98 | +0.11% | 0.36x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 11 | ETH/USD | 1433.13 | 50.11 | +0.07% | 0.25x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.048654 | 49.67 | +0.24% | 0.25x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1121 | 70.53 | +1.45% | 1.73x | 8719 | STRONG 85/100 | HIGH 61/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.128034 | 61.45 | +0.23% | 9.18x | 8879 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 35.12 | 56.68 | +0.46% | 1.71x | 12746 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 59.64 | 55.33 | +0.51% | 2.35x | 13374 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | LINK/USD | 7.27737 | 54.94 | +0.05% | 3.82x | 5607 | STRONG 72/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD ⭐ | 59.93 | 54.85 | +0.20% | 1.14x | 39845 | STRONG 72/100 | HIGH 62/100 | Watch |
| 7 | XLM/USD ⭐ | 0.121829 | 51.94 | +0.08% | 1.67x | 7412 | STRONG 71/100 | HIGH 55/100 | Watch |
| 8 | NEAR/USD ⭐ | 2.9462 | 49.59 | +0.07% | 1.95x | 16986 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD, HYPE/USD, ADA/USD, LTC/USD, NEAR/USD, SOL/USD, XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
