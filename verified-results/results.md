# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T20:44:22.485024+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48156277427
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 22ac032221801a21a0581c1b4327ed95acaf25ee (atomic ledger/results publication)
**Ledger generation:** 3451 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 341.13 | 95.192 | 90.760 | +8.01% | -0.03% | 1.46x | 18.5 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 2 | HYPE/USD | 59.71 | 90.624 | 77.544 | +3.34% | -0.38% | 3.27x | 1.7 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 762.8 | 84.391 | 71.876 | +3.13% | -0.50% | 3.22x | 10.1 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 4 | LTC/USD | 35.34 | 73.320 | 59.779 | +0.89% | +0.17% | 2.27x | 2.8 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.76e-06 | 71.131 | 77.332 | +4.74% | +0.00% | 0.38x | 5.3 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SENT/USD | 0.023917 | 69.623 | 72.951 | +7.31% | -0.25% | 0.79x | 5.4 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79154 | 58.034 | 59.154 | +0.60% | -0.19% | 0.98x | 0.1 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | SOL/USD | 59.95 | 57.620 | 64.234 | +1.44% | -0.22% | 0.45x | 1.7 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XBT/USD | 47635 | 54.392 | 58.460 | +0.50% | +0.11% | 0.54x | 0.0 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0489573 | 53.623 | 61.008 | +0.86% | -0.10% | 0.31x | 0.0 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.53 | 40.770 | 35.934 | +0.53% | -0.09% | 1.53x | 1.9 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 12 | TRX/USD | 0.268344 | 38.512 | 42.279 | +0.93% | -0.04% | 0.64x | 1.6 | 2026-12-08T20:44:13.286237+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 90.760 | 341.13 | -0.03% | 1.46x |
| 2 | HYPE/USD | 77.544 | 59.71 | -0.38% | 3.27x |
| 3 | PEPE/USD | 77.332 | 3.76e-06 | +0.00% | 0.38x |
| 4 | SENT/USD | 72.951 | 0.023917 | -0.25% | 0.79x |
| 5 | ZEC/USD | 71.876 | 762.8 | -0.50% | 3.22x |
| 6 | SOL/USD | 64.234 | 59.95 | -0.22% | 0.45x |
| 7 | XDG/USD | 61.008 | 0.0489573 | -0.10% | 0.31x |
| 8 | LTC/USD | 59.779 | 35.34 | +0.17% | 2.27x |
| 9 | XRP/USD | 59.154 | 0.79154 | -0.19% | 0.98x |
| 10 | XBT/USD | 58.460 | 47635 | +0.11% | 0.54x |
| 11 | TRX/USD | 42.279 | 0.268344 | -0.04% | 0.64x |
| 12 | DOT/USD | 35.934 | 0.53 | -0.09% | 1.53x |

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

- Persisted scans: 3451; predictions: 32332; observations: 2092593.
- Matured sampled outcomes across 1/6/24/48h: 91879; gap abstentions: 34890. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48156277427 · **Generation:** 3451 · **Legacy run:** 48156277427
**Main quote time:** 2026-12-08T20:44:22.485024+00:00 · **Legacy report time:** 2026-12-08T20:44:52.385030+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 341.13 | 95.19 | -0.03% | 1.46x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 2 | HYPE/USD | 59.71 | 90.62 | -0.38% | 3.27x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 762.8 | 84.39 | -0.50% | 3.22x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 4 | LTC/USD | 35.34 | 73.32 | +0.17% | 2.27x | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | PEPE/USD | 3.76e-06 | 71.13 | +0.00% | 0.38x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | SENT/USD | 0.023917 | 69.62 | -0.25% | 0.79x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |
| 7 | XRP/USD | 0.79154 | 58.03 | -0.19% | 0.98x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 8 | SOL/USD | 59.95 | 57.62 | -0.22% | 0.45x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XBT/USD | 47635 | 54.39 | +0.11% | 0.54x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0489573 | 53.62 | -0.10% | 0.31x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | DOT/USD | 0.53 | 40.77 | -0.09% | 1.53x | WEAK 40/100 | HIGH 66/100 | Watch |
| 12 | TRX/USD | 0.268344 | 38.51 | -0.04% | 0.64x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |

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
