# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T19:52:19.626486+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47561324625
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3712528bf8bd143e976d56d4c559967cabbe897f (atomic ledger/results publication)
**Ledger generation:** 3160 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.324 | 96.039 | 98.284 | +7.89% | -1.08% | 1.32x | 3.4 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | MODERATE 68/100 | HIGH 65/100 | Watch | WATCH |
| 2 | PEPE/USD | 2.945e-06 | 89.016 | 92.882 | +5.90% | -0.61% | 0.92x | 6.8 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 3 | HBAR/USD | 0.04535 | 86.305 | 72.843 | +3.02% | -0.31% | 2.59x | 6.6 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XLM/USD | 0.10709 | 86.143 | 75.771 | +3.23% | -0.43% | 2.25x | 3.6 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TON/USD | 0.766 | 77.057 | 72.333 | +11.50% | +0.13% | 1.41x | 26.0 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7379 | 73.358 | 78.647 | +7.07% | -0.58% | 0.76x | 5.4 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | ENA/USD | 0.0869 | 69.536 | 59.113 | +2.24% | -0.92% | 4.79x | 23.1 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | AUD/USD | 0.65791 | 64.101 | 54.848 | +0.26% | +0.02% | 1.91x | 4.0 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 9 | BILL/USD | 0.003318 | 62.179 | 56.587 | +4.34% | -0.12% | 1.62x | 12.1 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | CC/USD | 0.06528 | 46.228 | 53.478 | +1.13% | -0.98% | 0.77x | 9.2 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | WEAK 28/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PIEVERSE/USD | 2.8478 | 31.764 | 43.736 | +2.80% | -1.71% | 0.66x | 16.9 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | WEAK 16/100 | EXTREME 91/100 | Do nothing | WATCH |
| 12 | PONS/USD | 0.0797 | 25.794 | 28.590 | +0.50% | -1.85% | 1.64x | 12.5 | 2026-12-05T19:52:11.213686+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 83/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 98.284 | 23.324 | -1.08% | 1.32x |
| 2 | PEPE/USD | 92.882 | 2.945e-06 | -0.61% | 0.92x |
| 3 | TRUMP/USD | 78.647 | 0.7379 | -0.58% | 0.76x |
| 4 | XLM/USD | 75.771 | 0.10709 | -0.43% | 2.25x |
| 5 | HBAR/USD | 72.843 | 0.04535 | -0.31% | 2.59x |
| 6 | TON/USD | 72.333 | 0.766 | +0.13% | 1.41x |
| 7 | ENA/USD | 59.113 | 0.0869 | -0.92% | 4.79x |
| 8 | BILL/USD | 56.587 | 0.003318 | -0.12% | 1.62x |
| 9 | AUD/USD | 54.848 | 0.65791 | +0.02% | 1.91x |
| 10 | CC/USD | 53.478 | 0.06528 | -0.98% | 0.77x |
| 11 | PIEVERSE/USD | 43.736 | 2.8478 | -1.71% | 0.66x |
| 12 | PONS/USD | 28.590 | 0.0797 | -1.85% | 1.64x |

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

- Persisted scans: 3160; predictions: 28883; observations: 1916466.
- Matured sampled outcomes across 1/6/24/48h: 80311; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 432 (sampled only; not a success-rate estimate).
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

**Writer:** 47561324625 · **Generation:** 3160 · **Legacy run:** 47561324625
**Main quote time:** 2026-12-05T19:52:19.626486+00:00 · **Legacy report time:** 2026-12-05T19:52:56.755151+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 23.324 | 96.04 | -1.08% | 1.32x | MODERATE 68/100 | HIGH 65/100 | Watch |
| 2 | PEPE/USD | 2.945e-06 | 89.02 | -0.61% | 0.92x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 3 | HBAR/USD | 0.04535 | 86.30 | -0.31% | 2.59x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | XLM/USD | 0.10709 | 86.14 | -0.43% | 2.25x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | TON/USD ⭐ | 0.766 | 77.06 | +0.13% | 1.41x | STRONG 74/100 | HIGH 67/100 | Watch |
| 6 | TRUMP/USD | 0.7379 | 73.36 | -0.58% | 0.76x | WEAK 42/100 | VERY_HIGH 73/100 | Watch |
| 7 | ENA/USD | 0.0869 | 69.54 | -0.92% | 4.79x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 8 | AUD/USD | 0.65791 | 64.10 | +0.02% | 1.91x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 9 | BILL/USD | 0.003318 | 62.18 | -0.12% | 1.62x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 10 | CC/USD | 0.06528 | 46.23 | -0.98% | 0.77x | WEAK 28/100 | HIGH 68/100 | Do nothing |
| 11 | PIEVERSE/USD | 2.8478 | 31.76 | -1.71% | 0.66x | WEAK 16/100 | EXTREME 91/100 | Do nothing |
| 12 | PONS/USD | 0.0797 | 25.79 | -1.85% | 1.64x | WEAK 28/100 | VERY_HIGH 83/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD ⭐ | 0.77 | 78.29 | +0.13% | 1.41x | 7225 | STRONG 79/100 | HIGH 61/100 | Watch |

**Same-run overlap:** TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
