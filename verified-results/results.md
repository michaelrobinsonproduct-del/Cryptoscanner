# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T09:29:59.586638+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47504097180
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 81771a7033d3cdff484aa17a33b00fdd75dab315 (atomic ledger/results publication)
**Ledger generation:** 3109 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.7418 | 88.750 | 78.306 | +7.63% | -0.91% | 4.95x | 9.4 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TON/USD | 0.725 | 80.570 | 71.684 | +5.53% | -1.22% | 9.64x | 13.8 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | XRP/USD | 0.75121 | 80.401 | 69.319 | +2.16% | -0.78% | 6.41x | 1.6 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | BILL/USD | 0.003489 | 77.246 | 70.517 | +9.72% | +0.20% | 1.57x | 14.3 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | VVV/USD | 22.314 | 74.698 | 73.917 | +3.21% | -1.30% | 1.73x | 7.2 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | MODERATE 57/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | XLM/USD | 0.106436 | 72.459 | 71.157 | +2.60% | -1.09% | 1.68x | 4.0 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | MODERATE 56/100 | HIGH 65/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.85 | 71.620 | 73.486 | +5.79% | -0.49% | 1.06x | 22.9 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | BNB/USD | 440.35 | 69.722 | 70.970 | +2.48% | -1.17% | 1.46x | 2.7 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | MODERATE 55/100 | HIGH 65/100 | Watch | WATCH |
| 9 | ASTER/USD | 0.36266 | 67.284 | 76.797 | +6.52% | -0.58% | 0.34x | 15.2 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | AVAX/USD | 5.447 | 63.864 | 54.049 | +0.26% | -1.04% | 3.24x | 5.5 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | MODERATE 62/100 | HIGH 65/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5622 | 61.729 | 62.558 | +1.33% | -1.25% | 1.54x | 3.6 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | MODERATE 51/100 | HIGH 65/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.0665 | 61.468 | 65.845 | +3.02% | -0.88% | 1.00x | 4.5 | 2026-12-05T09:29:51.885123+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 78.306 | 0.7418 | -0.91% | 4.95x |
| 2 | ASTER/USD | 76.797 | 0.36266 | -0.58% | 0.34x |
| 3 | VVV/USD | 73.917 | 22.314 | -1.30% | 1.73x |
| 4 | DGAI/USD | 73.486 | 0.85 | -0.49% | 1.06x |
| 5 | TON/USD | 71.684 | 0.725 | -1.22% | 9.64x |
| 6 | XLM/USD | 71.157 | 0.106436 | -1.09% | 1.68x |
| 7 | BNB/USD | 70.970 | 440.35 | -1.17% | 1.46x |
| 8 | BILL/USD | 70.517 | 0.003489 | +0.20% | 1.57x |
| 9 | XRP/USD | 69.319 | 0.75121 | -0.78% | 6.41x |
| 10 | CC/USD | 65.845 | 0.0665 | -0.88% | 1.00x |
| 11 | SUI/USD | 62.558 | 0.5622 | -1.25% | 1.54x |
| 12 | AVAX/USD | 54.049 | 5.447 | -1.04% | 3.24x |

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

- Persisted scans: 3109; predictions: 28307; observations: 1885509.
- Matured sampled outcomes across 1/6/24/48h: 78137; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 418 (sampled only; not a success-rate estimate).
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

**Writer:** 47504097180 · **Generation:** 3109 · **Legacy run:** 47504097180
**Main quote time:** 2026-12-05T09:29:59.586638+00:00 · **Legacy report time:** 2026-12-05T09:30:25.316377+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.7418 | 88.75 | -0.91% | 4.95x | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | TON/USD | 0.725 | 80.57 | -1.22% | 9.64x | MODERATE 65/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | XRP/USD | 0.75121 | 80.40 | -0.78% | 6.41x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | BILL/USD | 0.003489 | 77.25 | +0.20% | 1.57x | STRONG 79/100 | HIGH 66/100 | Consider small entry |
| 5 | VVV/USD | 22.314 | 74.70 | -1.30% | 1.73x | MODERATE 57/100 | HIGH 65/100 | Do nothing |
| 6 | XLM/USD | 0.106436 | 72.46 | -1.09% | 1.68x | MODERATE 56/100 | HIGH 65/100 | Watch |
| 7 | DGAI/USD | 0.85 | 71.62 | -0.49% | 1.06x | WEAK 36/100 | VERY_HIGH 80/100 | Watch |
| 8 | BNB/USD | 440.35 | 69.72 | -1.17% | 1.46x | MODERATE 55/100 | HIGH 65/100 | Watch |
| 9 | ASTER/USD | 0.36266 | 67.28 | -0.58% | 0.34x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | AVAX/USD | 5.447 | 63.86 | -1.04% | 3.24x | MODERATE 62/100 | HIGH 65/100 | Watch |
| 11 | SUI/USD | 0.5622 | 61.73 | -1.25% | 1.54x | MODERATE 51/100 | HIGH 65/100 | Do nothing |
| 12 | CC/USD | 0.0665 | 61.47 | -0.88% | 1.00x | WEAK 41/100 | HIGH 68/100 | Watch |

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
