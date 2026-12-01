# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T19:53:00.728439+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46730710776
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** a050ae885761f476ccdadbb5c9805c68ce63b8bc (atomic ledger/results publication)
**Ledger generation:** 2630 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLFI/USD | 0.01446 | 86.744 | 75.160 | +10.55% | -0.68% | 5.77x | 13.9 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.00296 | 82.829 | 89.482 | +5.60% | -0.20% | 0.44x | 6.8 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.2714 | 77.897 | 83.499 | +4.27% | -0.03% | 0.45x | 2.8 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1086 | 70.030 | 74.997 | +4.62% | -0.28% | 0.64x | 18.5 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | ETH/USD | 1687.6 | 68.698 | 65.120 | +1.45% | -0.02% | 1.37x | 0.1 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 60605.2 | 66.181 | 67.539 | +1.79% | -0.08% | 0.90x | 0.0 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | BILL/USD | 0.004578 | 65.498 | 66.107 | +11.01% | +0.09% | 0.90x | 19.6 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | ZEC/USD | 863.92 | 64.365 | 70.849 | +2.48% | -0.29% | 0.50x | 3.0 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SOL/USD | 73.59 | 61.497 | 64.943 | +1.52% | -0.03% | 0.67x | 1.4 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XRP/USD | 0.95796 | 58.923 | 66.734 | +1.71% | +0.13% | 0.16x | 0.4 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XLM/USD | 0.125914 | 58.072 | 61.036 | +1.45% | -0.03% | 0.72x | 2.8 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | VVV/USD | 25.001 | 56.143 | 66.583 | +2.57% | -0.63% | 0.27x | 8.0 | 2026-12-01T19:52:53.411930+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 89.482 | 0.00296 | -0.20% | 0.44x |
| 2 | NEAR/USD | 83.499 | 3.2714 | -0.03% | 0.45x |
| 3 | WLFI/USD | 75.160 | 0.01446 | -0.68% | 5.77x |
| 4 | ENA/USD | 74.997 | 0.1086 | -0.28% | 0.64x |
| 5 | ZEC/USD | 70.849 | 863.92 | -0.29% | 0.50x |
| 6 | XBT/USD | 67.539 | 60605.2 | -0.08% | 0.90x |
| 7 | XRP/USD | 66.734 | 0.95796 | +0.13% | 0.16x |
| 8 | VVV/USD | 66.583 | 25.001 | -0.63% | 0.27x |
| 9 | BILL/USD | 66.107 | 0.004578 | +0.09% | 0.90x |
| 10 | ETH/USD | 65.120 | 1687.6 | -0.02% | 1.37x |
| 11 | SOL/USD | 64.943 | 73.59 | -0.03% | 0.67x |
| 12 | XLM/USD | 61.036 | 0.125914 | -0.03% | 0.72x |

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

- Persisted scans: 2630; predictions: 23756; observations: 1594266.
- Matured sampled outcomes across 1/6/24/48h: 63547; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 232 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46730710776 · **Generation:** 2630 · **Legacy run:** 46730710776
**Main quote time:** 2026-12-01T19:53:00.728439+00:00 · **Legacy report time:** 2026-12-01T19:54:04.410536+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD | 0.01446 | 86.74 | -0.68% | 5.77x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 2 | PUMP/USD | 0.00296 | 82.83 | -0.20% | 0.44x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 3 | NEAR/USD | 3.2714 | 77.90 | -0.03% | 0.45x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 4 | ENA/USD | 0.1086 | 70.03 | -0.28% | 0.64x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 5 | ETH/USD | 1687.6 | 68.70 | -0.02% | 1.37x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 60605.2 | 66.18 | -0.08% | 0.90x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | BILL/USD | 0.004578 | 65.50 | +0.09% | 0.90x | MODERATE 48/100 | VERY_HIGH 80/100 | Watch |
| 8 | ZEC/USD | 863.92 | 64.36 | -0.29% | 0.50x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | SOL/USD | 73.59 | 61.50 | -0.03% | 0.67x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 10 | XRP/USD | 0.95796 | 58.92 | +0.13% | 0.16x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | XLM/USD | 0.125914 | 58.07 | -0.03% | 0.72x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | VVV/USD | 25.001 | 56.14 | -0.63% | 0.27x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00092881 | 75.70 | +0.59% | 1.19x | 7153 | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
