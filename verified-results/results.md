# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T11:38:39.347950+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47811459395
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** aa31209a8e08714dee316e8915ac8b221b5a2851 (atomic ledger/results publication)
**Ledger generation:** 3382 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 314.74 | 107.751 | 92.798 | +5.54% | -0.01% | 2.59x | 1.9 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0501622 | 83.489 | 71.449 | +2.38% | -0.23% | 2.32x | 0.4 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.123087 | 81.910 | 71.589 | +2.86% | -0.04% | 2.05x | 5.2 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.80479 | 80.040 | 87.326 | +4.63% | +0.12% | 0.21x | 0.1 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.67e-06 | 79.332 | 84.391 | +4.59% | -0.49% | 0.74x | 5.5 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | LTC/USD | 35.17 | 78.468 | 63.468 | +1.41% | +0.00% | 5.19x | 2.8 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1483.34 | 76.526 | 80.722 | +3.68% | -0.06% | 0.61x | 0.1 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 47728.7 | 72.561 | 74.427 | +2.90% | -0.09% | 0.86x | 1.7 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ADA/USD | 0.132289 | 65.245 | 67.442 | +2.64% | +0.01% | 0.78x | 12.0 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 62.29 | 62.398 | 67.247 | +1.86% | +0.11% | 0.46x | 1.6 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SPACE/USD | 0.005089 | 61.184 | 69.923 | +7.36% | -0.39% | 0.32x | 11.8 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5941 | 56.818 | 62.267 | +1.28% | -0.19% | 0.55x | 3.4 | 2026-12-07T11:38:30.460771+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 92.798 | 314.74 | -0.01% | 2.59x |
| 2 | XRP/USD | 87.326 | 0.80479 | +0.12% | 0.21x |
| 3 | PEPE/USD | 84.391 | 3.67e-06 | -0.49% | 0.74x |
| 4 | ETH/USD | 80.722 | 1483.34 | -0.06% | 0.61x |
| 5 | XBT/USD | 74.427 | 47728.7 | -0.09% | 0.86x |
| 6 | XLM/USD | 71.589 | 0.123087 | -0.04% | 2.05x |
| 7 | XDG/USD | 71.449 | 0.0501622 | -0.23% | 2.32x |
| 8 | SPACE/USD | 69.923 | 0.005089 | -0.39% | 0.32x |
| 9 | ADA/USD | 67.442 | 0.132289 | +0.01% | 0.78x |
| 10 | SOL/USD | 67.247 | 62.29 | +0.11% | 0.46x |
| 11 | LTC/USD | 63.468 | 35.17 | +0.00% | 5.19x |
| 12 | SUI/USD | 62.267 | 0.5941 | -0.19% | 0.55x |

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

- Persisted scans: 3382; predictions: 31508; observations: 2051320.
- Matured sampled outcomes across 1/6/24/48h: 89525; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 613 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47811459395 · **Generation:** 3382 · **Legacy run:** 47811459395
**Main quote time:** 2026-12-07T11:38:39.347950+00:00 · **Legacy report time:** 2026-12-07T11:39:19.272437+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 314.74 | 107.75 | -0.01% | 2.59x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XDG/USD | 0.0501622 | 83.49 | -0.23% | 2.32x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD | 0.123087 | 81.91 | -0.04% | 2.05x | STRONG 71/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.80479 | 80.04 | +0.12% | 0.21x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEPE/USD | 3.67e-06 | 79.33 | -0.49% | 0.74x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 6 | LTC/USD | 35.17 | 78.47 | +0.00% | 5.19x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1483.34 | 76.53 | -0.06% | 0.61x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 47728.7 | 72.56 | -0.09% | 0.86x | WEAK 41/100 | HIGH 68/100 | Watch |
| 9 | ADA/USD | 0.132289 | 65.24 | +0.01% | 0.78x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 62.29 | 62.40 | +0.11% | 0.46x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 11 | SPACE/USD | 0.005089 | 61.18 | -0.39% | 0.32x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 12 | SUI/USD | 0.5941 | 56.82 | -0.19% | 0.55x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.22 | 80.54 | +0.55% | 2.72x | 8709 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | SENT/USD | 0.022174 | 70.68 | +0.97% | 1.22x | 3395 | MODERATE 65/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
