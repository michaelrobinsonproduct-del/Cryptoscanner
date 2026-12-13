# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T15:31:26.688169+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49127485644
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a2b752578aaabf5a2f69720c5dd7ea7ba162e959 (atomic ledger/results publication)
**Ledger generation:** 4017 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAS/USD | 0.02446 | 88.561 | 74.581 | +9.78% | -0.20% | 5.00x | 16.4 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.38 | 87.941 | 78.861 | +3.52% | -0.62% | 2.22x | 1.6 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETC/USD | 5.045 | 76.995 | 71.699 | +8.49% | +2.03% | 0.52x | 15.9 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5121 | 76.304 | 63.623 | +1.57% | -0.46% | 7.53x | 4.8 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.86091 | 70.956 | 67.311 | +4.22% | +0.71% | 1.01x | 14.1 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ZEC/USD | 727.85 | 70.587 | 67.145 | +1.94% | -0.34% | 1.51x | 2.9 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1481.99 | 62.841 | 66.723 | +1.68% | -0.18% | 0.70x | 0.1 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | UNI/USD | 3.955 | 62.075 | 67.985 | +4.45% | -0.09% | 0.45x | 6.1 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SOL/USD | 57.5 | 58.376 | 59.157 | +0.72% | -0.28% | 1.06x | 1.7 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 47925.8 | 57.994 | 59.741 | +0.68% | -0.21% | 0.93x | 0.0 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | LIGHTER/USD | 2.11 | 56.006 | 70.139 | +5.98% | -1.40% | 0.29x | 9.5 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | WEAK 33/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.78153 | 53.016 | 58.726 | +0.56% | -0.25% | 0.56x | 0.4 | 2026-12-13T15:31:18.339768+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 78.861 | 61.38 | -0.62% | 2.22x |
| 2 | KAS/USD | 74.581 | 0.02446 | -0.20% | 5.00x |
| 3 | ETC/USD | 71.699 | 5.045 | +2.03% | 0.52x |
| 4 | LIGHTER/USD | 70.139 | 2.11 | -1.40% | 0.29x |
| 5 | UNI/USD | 67.985 | 3.955 | -0.09% | 0.45x |
| 6 | DGAI/USD | 67.311 | 0.86091 | +0.71% | 1.01x |
| 7 | ZEC/USD | 67.145 | 727.85 | -0.34% | 1.51x |
| 8 | ETH/USD | 66.723 | 1481.99 | -0.18% | 0.70x |
| 9 | NEAR/USD | 63.623 | 2.5121 | -0.46% | 7.53x |
| 10 | XBT/USD | 59.741 | 47925.8 | -0.21% | 0.93x |
| 11 | SOL/USD | 59.157 | 57.5 | -0.28% | 1.06x |
| 12 | XRP/USD | 58.726 | 0.78153 | -0.25% | 0.56x |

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

- Persisted scans: 4017; predictions: 38432; observations: 2430590.
- Matured sampled outcomes across 1/6/24/48h: 112879; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 956 (sampled only; not a success-rate estimate).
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

**Writer:** 49127485644 · **Generation:** 4017 · **Legacy run:** 49127485644
**Main quote time:** 2026-12-13T15:31:26.688169+00:00 · **Legacy report time:** 2026-12-13T15:32:16.210072+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD | 0.02446 | 88.56 | -0.20% | 5.00x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 2 | HYPE/USD | 61.38 | 87.94 | -0.62% | 2.22x | STRONG 74/100 | HIGH 61/100 | Watch |
| 3 | ETC/USD | 5.045 | 77.00 | +2.03% | 0.52x | MODERATE 63/100 | VERY_HIGH 81/100 | Watch |
| 4 | NEAR/USD | 2.5121 | 76.30 | -0.46% | 7.53x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.86091 | 70.96 | +0.71% | 1.01x | STRONG 75/100 | HIGH 68/100 | Watch |
| 6 | ZEC/USD | 727.85 | 70.59 | -0.34% | 1.51x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1481.99 | 62.84 | -0.18% | 0.70x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | UNI/USD | 3.955 | 62.07 | -0.09% | 0.45x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | SOL/USD | 57.5 | 58.38 | -0.28% | 1.06x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 47925.8 | 57.99 | -0.21% | 0.93x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | LIGHTER/USD | 2.11 | 56.01 | -1.40% | 0.29x | WEAK 33/100 | EXTREME 85/100 | Do nothing |
| 12 | XRP/USD | 0.78153 | 53.02 | -0.25% | 0.56x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.86109 | 81.04 | +0.71% | 1.01x | 36360 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
