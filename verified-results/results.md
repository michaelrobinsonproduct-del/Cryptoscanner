# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T05:55:31.575002+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47485780077
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3e74edb1c68e59beacb2c109630eb380af520dcc (atomic ledger/results publication)
**Ledger generation:** 3090 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 22.295 | 82.631 | 73.748 | +3.13% | -0.45% | 2.11x | 6.3 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.7327 | 67.344 | 70.310 | +6.31% | -1.00% | 1.20x | 27.3 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | AUD/USD | 0.65786 | 66.629 | 52.206 | +0.25% | -0.12% | 3.02x | 9.1 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 34.17 | 66.457 | 63.100 | +1.58% | -0.87% | 1.77x | 5.9 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5587 | 66.114 | 59.026 | +0.70% | -1.52% | 2.47x | 1.8 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | MODERATE 63/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | BNB/USD | 435.34 | 61.097 | 62.678 | +1.31% | -1.34% | 1.51x | 3.0 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | MODERATE 51/100 | HIGH 65/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.06736 | 60.714 | 67.728 | +4.35% | -0.53% | 0.56x | 8.9 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XLM/USD | 0.105531 | 58.042 | 65.365 | +1.72% | -0.70% | 0.62x | 3.4 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.089212 | 57.966 | 54.560 | +3.31% | +0.03% | 1.33x | 1.3 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | MODERATE 64/100 | HIGH 60/100 | Watch | WATCH |
| 10 | MON/USD | 0.00799 | 57.115 | 64.270 | +4.44% | -0.74% | 0.66x | 12.5 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.0875 | 55.583 | 69.867 | +2.94% | -1.24% | 0.19x | 11.4 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | WEAK 28/100 | EXTREME 86/100 | Do nothing | WATCH |
| 12 | UNI/USD | 3.7609 | 52.122 | 59.618 | +1.13% | -0.99% | 0.74x | 6.7 | 2026-12-05T05:55:24.992788+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 73.748 | 22.295 | -0.45% | 2.11x |
| 2 | TRUMP/USD | 70.310 | 0.7327 | -1.00% | 1.20x |
| 3 | ENA/USD | 69.867 | 0.0875 | -1.24% | 0.19x |
| 4 | CC/USD | 67.728 | 0.06736 | -0.53% | 0.56x |
| 5 | XLM/USD | 65.365 | 0.105531 | -0.70% | 0.62x |
| 6 | MON/USD | 64.270 | 0.00799 | -0.74% | 0.66x |
| 7 | LTC/USD | 63.100 | 34.17 | -0.87% | 1.77x |
| 8 | BNB/USD | 62.678 | 435.34 | -1.34% | 1.51x |
| 9 | UNI/USD | 59.618 | 3.7609 | -0.99% | 0.74x |
| 10 | SUI/USD | 59.026 | 0.5587 | -1.52% | 2.47x |
| 11 | CAP/USD | 54.560 | 0.089212 | +0.03% | 1.33x |
| 12 | AUD/USD | 52.206 | 0.65786 | -0.12% | 3.02x |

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

- Persisted scans: 3090; predictions: 28079; observations: 1873986.
- Matured sampled outcomes across 1/6/24/48h: 77581; gap abstentions: 31036. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47485780077 · **Generation:** 3090 · **Legacy run:** 47485780077
**Main quote time:** 2026-12-05T05:55:31.575002+00:00 · **Legacy report time:** 2026-12-05T05:56:04.402153+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 22.295 | 82.63 | -0.45% | 2.11x | STRONG 71/100 | HIGH 61/100 | Watch |
| 2 | TRUMP/USD | 0.7327 | 67.34 | -1.00% | 1.20x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | AUD/USD | 0.65786 | 66.63 | -0.12% | 3.02x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD | 34.17 | 66.46 | -0.87% | 1.77x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5587 | 66.11 | -1.52% | 2.47x | MODERATE 63/100 | HIGH 65/100 | Do nothing |
| 6 | BNB/USD | 435.34 | 61.10 | -1.34% | 1.51x | MODERATE 51/100 | HIGH 65/100 | Do nothing |
| 7 | CC/USD | 0.06736 | 60.71 | -0.53% | 0.56x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | XLM/USD | 0.105531 | 58.04 | -0.70% | 0.62x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | CAP/USD | 0.089212 | 57.97 | +0.03% | 1.33x | MODERATE 64/100 | HIGH 60/100 | Watch |
| 10 | MON/USD | 0.00799 | 57.11 | -0.74% | 0.66x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | ENA/USD | 0.0875 | 55.58 | -1.24% | 0.19x | WEAK 28/100 | EXTREME 86/100 | Do nothing |
| 12 | UNI/USD | 3.7609 | 52.12 | -0.99% | 0.74x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BAT/USD | 0.0611 | 75.87 | +0.41% | 1.79x | 3892 | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
