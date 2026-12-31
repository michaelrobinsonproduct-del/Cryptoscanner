# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T17:51:32.227150+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53010801976
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b81dd282ba58f62c565fd903f685e622c085b3ba (atomic ledger/results publication)
**Ledger generation:** 6073 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.7 | 92.254 | 90.908 | +5.33% | +0.72% | 0.77x | 2.9 | 2026-12-31T17:51:24.648921+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 1015.88 | 84.804 | 83.495 | +4.37% | +0.24% | 1.01x | 4.1 | 2026-12-31T17:51:24.648921+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ACU/USD | 0.1111 | 67.556 | 69.402 | +5.71% | -0.45% | 1.04x | 9.1 | 2026-12-31T17:51:24.648921+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | STRK/USD | 0.07546 | 67.307 | 66.156 | +2.54% | -0.12% | 1.17x | 13.3 | 2026-12-31T17:51:24.648921+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003608 | 63.722 | 69.753 | +3.62% | -0.14% | 0.47x | 13.9 | 2026-12-31T17:51:24.648921+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | ATOM/USD | 0.9452 | 51.555 | 47.630 | +3.21% | +0.05% | 1.37x | 14.8 | 2026-12-31T17:51:24.648921+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 7 | PAXG/USD | 3548.48 | 47.561 | 50.165 | +1.18% | -0.04% | 0.76x | 1.0 | 2026-12-31T17:51:24.648921+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 90.908 | 69.7 | +0.72% | 0.77x |
| 2 | ZEC/USD | 83.495 | 1015.88 | +0.24% | 1.01x |
| 3 | PUMP/USD | 69.753 | 0.003608 | -0.14% | 0.47x |
| 4 | ACU/USD | 69.402 | 0.1111 | -0.45% | 1.04x |
| 5 | STRK/USD | 66.156 | 0.07546 | -0.12% | 1.17x |
| 6 | PAXG/USD | 50.165 | 3548.48 | -0.04% | 0.76x |
| 7 | ATOM/USD | 47.630 | 0.9452 | +0.05% | 1.37x |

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

- Persisted scans: 6073; predictions: 58890; observations: 3667711.
- Matured sampled outcomes across 1/6/24/48h: 181567; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1286 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53010801976 · **Generation:** 6073 · **Legacy run:** 53010801976
**Main quote time:** 2026-12-31T17:51:32.227150+00:00 · **Legacy report time:** 2026-12-31T17:52:17.963216+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 69.7 | 92.25 | +0.72% | 0.77x | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD ⭐ | 1015.88 | 84.80 | +0.24% | 1.01x | STRONG 87/100 | HIGH 62/100 | Watch |
| 3 | ACU/USD | 0.1111 | 67.56 | -0.45% | 1.04x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 4 | STRK/USD | 0.07546 | 67.31 | -0.12% | 1.17x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 5 | PUMP/USD | 0.003608 | 63.72 | -0.14% | 0.47x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | ATOM/USD ⭐ | 0.9452 | 51.55 | +0.05% | 1.37x | MODERATE 66/100 | HIGH 66/100 | Watch |
| 7 | PAXG/USD | 3548.48 | 47.56 | -0.04% | 0.76x | WEAK 29/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1017.16 | 90.53 | +0.24% | 1.01x | 52314 | STRONG 90/100 | HIGH 62/100 | Watch |
| 2 | ATOM/USD ⭐ | 0.9448 | 63.14 | +0.05% | 1.37x | 2892 | STRONG 72/100 | HIGH 66/100 | Watch |

**Same-run overlap:** ZEC/USD, ATOM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
