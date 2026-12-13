# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T09:01:14.129174+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49089640357
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1c01335aa328772220d23437c2278e33221ca868 (atomic ledger/results publication)
**Ledger generation:** 3989 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.05 | 89.289 | 74.780 | +2.97% | -0.10% | 3.83x | 1.6 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 727.62 | 82.765 | 66.165 | +1.91% | +0.32% | 2.57x | 4.4 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.78781 | 78.008 | 64.067 | +1.37% | -0.21% | 4.56x | 1.0 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 23.657 | 77.403 | 77.142 | +6.24% | +0.16% | 0.95x | 8.9 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XBT/USD | 48215.9 | 67.785 | 64.007 | +1.29% | -0.41% | 1.58x | 0.0 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | KAS/USD | 0.02463 | 67.524 | 70.886 | +10.55% | +0.90% | 0.21x | 24.4 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.5141 | 64.719 | 64.189 | +1.65% | +0.09% | 1.01x | 4.8 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | UNI/USD | 3.9822 | 63.709 | 72.659 | +5.17% | -0.21% | 0.21x | 6.8 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ETH/USD | 1483.61 | 61.906 | 67.501 | +1.79% | -0.19% | 0.53x | 0.1 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XLM/USD | 0.127064 | 61.231 | 64.936 | +3.38% | -0.33% | 0.79x | 0.7 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SOL/USD | 57.82 | 61.123 | 63.086 | +1.28% | -0.16% | 0.88x | 1.7 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ICNT/USD | 0.3092 | 60.775 | 65.162 | +9.18% | +0.06% | 0.53x | 29.2 | 2026-12-13T09:01:06.539308+00:00 | Not calibrated | WEAK 40/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 77.142 | 23.657 | +0.16% | 0.95x |
| 2 | HYPE/USD | 74.780 | 61.05 | -0.10% | 3.83x |
| 3 | UNI/USD | 72.659 | 3.9822 | -0.21% | 0.21x |
| 4 | KAS/USD | 70.886 | 0.02463 | +0.90% | 0.21x |
| 5 | ETH/USD | 67.501 | 1483.61 | -0.19% | 0.53x |
| 6 | ZEC/USD | 66.165 | 727.62 | +0.32% | 2.57x |
| 7 | ICNT/USD | 65.162 | 0.3092 | +0.06% | 0.53x |
| 8 | XLM/USD | 64.936 | 0.127064 | -0.33% | 0.79x |
| 9 | NEAR/USD | 64.189 | 2.5141 | +0.09% | 1.01x |
| 10 | XRP/USD | 64.067 | 0.78781 | -0.21% | 4.56x |
| 11 | XBT/USD | 64.007 | 48215.9 | -0.41% | 1.58x |
| 12 | SOL/USD | 63.086 | 57.82 | -0.16% | 0.88x |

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

- Persisted scans: 3989; predictions: 38096; observations: 2413734.
- Matured sampled outcomes across 1/6/24/48h: 111523; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 924 (sampled only; not a success-rate estimate).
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

**Writer:** 49089640357 · **Generation:** 3989 · **Legacy run:** 49089640357
**Main quote time:** 2026-12-13T09:01:14.129174+00:00 · **Legacy report time:** 2026-12-13T09:02:02.936024+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 61.05 | 89.29 | -0.10% | 3.83x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 727.62 | 82.76 | +0.32% | 2.57x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD | 0.78781 | 78.01 | -0.21% | 4.56x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 23.657 | 77.40 | +0.16% | 0.95x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD | 48215.9 | 67.78 | -0.41% | 1.58x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | KAS/USD | 0.02463 | 67.52 | +0.90% | 0.21x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 7 | NEAR/USD | 2.5141 | 64.72 | +0.09% | 1.01x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 8 | UNI/USD | 3.9822 | 63.71 | -0.21% | 0.21x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | ETH/USD | 1483.61 | 61.91 | -0.19% | 0.53x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 10 | XLM/USD | 0.127064 | 61.23 | -0.33% | 0.79x | WEAK 36/100 | HIGH 68/100 | Watch |
| 11 | SOL/USD | 57.82 | 61.12 | -0.16% | 0.88x | WEAK 36/100 | HIGH 68/100 | Watch |
| 12 | ICNT/USD | 0.3092 | 60.78 | +0.06% | 0.53x | WEAK 40/100 | EXTREME 87/100 | Do nothing |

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
