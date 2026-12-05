# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T23:15:09.893925+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47580876431
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bb2fdcf7bfd75c49a61f145cb939d6715bc278dd (atomic ledger/results publication)
**Ledger generation:** 3175 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.115868 | 120.414 | 98.489 | +11.69% | +1.39% | 3.96x | 3.0 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 23.424 | 113.382 | 95.721 | +8.35% | +0.53% | 4.53x | 8.6 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 2.982e-06 | 103.235 | 96.644 | +7.23% | +0.51% | 1.41x | 6.7 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7405 | 86.269 | 76.582 | +7.44% | +0.39% | 1.77x | 5.4 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | TON/USD | 0.765 | 84.675 | 69.020 | +11.35% | +0.13% | 5.77x | 26.2 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Watch | WATCH |
| 6 | SKY/USD | 0.04368 | 81.695 | 74.526 | +9.20% | +0.51% | 1.46x | 9.2 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 7 | ENA/USD | 0.0884 | 76.312 | 71.636 | +4.00% | +1.03% | 0.95x | 22.7 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | BILL/USD | 0.003483 | 75.954 | 72.684 | +9.53% | -0.66% | 1.65x | 8.6 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SEI/USD | 0.02917 | 59.698 | 43.968 | +1.85% | +0.86% | 2.14x | 6.9 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 10 | ICP/USD | 1.54 | 57.613 | 42.288 | +1.65% | +0.07% | 22.19x | 13.0 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PIEVERSE/USD | 3.013 | 57.148 | 66.347 | +8.76% | -0.27% | 0.22x | 21.9 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | WEAK 24/100 | EXTREME 93/100 | Do nothing | WATCH |
| 12 | XDC/USD | 0.02381 | 52.630 | 37.840 | +0.80% | -0.04% | 4.59x | 8.4 | 2026-12-05T23:15:01.947088+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 98.489 | 0.115868 | +1.39% | 3.96x |
| 2 | PEPE/USD | 96.644 | 2.982e-06 | +0.51% | 1.41x |
| 3 | VVV/USD | 95.721 | 23.424 | +0.53% | 4.53x |
| 4 | TRUMP/USD | 76.582 | 0.7405 | +0.39% | 1.77x |
| 5 | SKY/USD | 74.526 | 0.04368 | +0.51% | 1.46x |
| 6 | BILL/USD | 72.684 | 0.003483 | -0.66% | 1.65x |
| 7 | ENA/USD | 71.636 | 0.0884 | +1.03% | 0.95x |
| 8 | TON/USD | 69.020 | 0.765 | +0.13% | 5.77x |
| 9 | PIEVERSE/USD | 66.347 | 3.013 | -0.27% | 0.22x |
| 10 | SEI/USD | 43.968 | 0.02917 | +0.86% | 2.14x |
| 11 | ICP/USD | 42.288 | 1.54 | +0.07% | 22.19x |
| 12 | XDC/USD | 37.840 | 0.02381 | -0.04% | 4.59x |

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

- Persisted scans: 3175; predictions: 29061; observations: 1925571.
- Matured sampled outcomes across 1/6/24/48h: 80986; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 437 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47580876431 · **Generation:** 3175 · **Legacy run:** 47580876431
**Main quote time:** 2026-12-05T23:15:09.893925+00:00 · **Legacy report time:** 2026-12-05T23:15:34.219766+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.115868 | 120.41 | +1.39% | 3.96x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 23.424 | 113.38 | +0.53% | 4.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 2.982e-06 | 103.24 | +0.51% | 1.41x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.7405 | 86.27 | +0.39% | 1.77x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 5 | TON/USD ⭐ | 0.765 | 84.67 | +0.13% | 5.77x | STRONG 87/100 | HIGH 67/100 | Watch |
| 6 | SKY/USD ⭐ | 0.04368 | 81.69 | +0.51% | 1.46x | STRONG 96/100 | HIGH 60/100 | Watch |
| 7 | ENA/USD | 0.0884 | 76.31 | +1.03% | 0.95x | MODERATE 58/100 | VERY_HIGH 74/100 | Watch |
| 8 | BILL/USD | 0.003483 | 75.95 | -0.66% | 1.65x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 9 | SEI/USD | 0.02917 | 59.70 | +0.86% | 2.14x | STRONG 85/100 | HIGH 60/100 | Watch |
| 10 | ICP/USD | 1.54 | 57.61 | +0.07% | 22.19x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 11 | PIEVERSE/USD | 3.013 | 57.15 | -0.27% | 0.22x | WEAK 24/100 | EXTREME 93/100 | Do nothing |
| 12 | XDC/USD | 0.02381 | 52.63 | -0.04% | 4.59x | MODERATE 56/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.115458 | 97.16 | +1.39% | 3.96x | 27949 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 23.3 | 94.60 | +0.53% | 4.53x | 19042 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 2.975e-06 | 88.14 | +0.51% | 1.41x | 13652 | STRONG 94/100 | HIGH 61/100 | Watch |
| 4 | TON/USD ⭐ | 0.765 | 82.66 | +0.13% | 5.77x | 5470 | STRONG 86/100 | HIGH 67/100 | Watch |
| 5 | ATOM/USD | 0.9833 | 80.95 | +0.78% | 3.93x | 4038 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 6 | TRUMP/USD ⭐ | 0.7389 | 76.83 | +0.39% | 1.77x | 4287 | STRONG 88/100 | HIGH 66/100 | Consider small entry |
| 7 | SKY/USD ⭐ | 0.04351 | 75.83 | +0.51% | 1.46x | 5239 | STRONG 88/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XLM/USD, VVV/USD, PEPE/USD, TRUMP/USD, TON/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
