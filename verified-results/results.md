# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T07:35:30.879582+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48947198353
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9a00ee8483a63db26d366ec1bb4b17f927930b70 (atomic ledger/results publication)
**Ledger generation:** 3878 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 742.51 | 75.172 | 78.284 | +3.57% | -0.63% | 1.00x | 3.4 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PONS/USD | 0.1292 | 71.031 | 68.644 | +8.12% | -0.69% | 1.59x | 15.5 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | HYPE/USD | 60.21 | 70.050 | 58.022 | +0.67% | -0.59% | 12.76x | 3.3 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.25421 | 69.392 | 56.693 | +0.36% | -0.30% | 2.42x | 1.4 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 57.91 | 68.664 | 61.712 | +1.08% | -0.29% | 1.84x | 1.7 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 47537.7 | 67.773 | 64.013 | +1.29% | -0.29% | 1.52x | 0.0 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1461.02 | 62.699 | 60.870 | +0.84% | -0.21% | 1.29x | 0.1 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77956 | 62.669 | 59.882 | +0.71% | -0.22% | 1.39x | 0.1 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0476576 | 53.423 | 52.853 | +0.80% | -0.38% | 1.25x | 0.6 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XLM/USD | 0.12409 | 52.111 | 53.949 | +0.58% | -0.44% | 1.03x | 0.9 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 11 | TAO/USD | 147.1839 | 50.834 | 50.182 | +0.32% | -0.49% | 1.31x | 5.3 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.849 | 48.657 | 60.079 | +2.98% | -0.46% | 0.09x | 1.7 | 2026-12-12T07:35:23.110814+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 78.284 | 742.51 | -0.63% | 1.00x |
| 2 | PONS/USD | 68.644 | 0.1292 | -0.69% | 1.59x |
| 3 | XBT/USD | 64.013 | 47537.7 | -0.29% | 1.52x |
| 4 | SOL/USD | 61.712 | 57.91 | -0.29% | 1.84x |
| 5 | ETH/USD | 60.870 | 1461.02 | -0.21% | 1.29x |
| 6 | AVAX/USD | 60.079 | 5.849 | -0.46% | 0.09x |
| 7 | XRP/USD | 59.882 | 0.77956 | -0.22% | 1.39x |
| 8 | HYPE/USD | 58.022 | 60.21 | -0.59% | 12.76x |
| 9 | LINK/USD | 56.693 | 7.25421 | -0.30% | 2.42x |
| 10 | XLM/USD | 53.949 | 0.12409 | -0.44% | 1.03x |
| 11 | XDG/USD | 52.853 | 0.0476576 | -0.38% | 1.25x |
| 12 | TAO/USD | 50.182 | 147.1839 | -0.49% | 1.31x |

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

- Persisted scans: 3878; predictions: 36773; observations: 2346963.
- Matured sampled outcomes across 1/6/24/48h: 106285; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 791 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48947198353 · **Generation:** 3878 · **Legacy run:** 48947198353
**Main quote time:** 2026-12-12T07:35:30.879582+00:00 · **Legacy report time:** 2026-12-12T07:36:13.269327+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 742.51 | 75.17 | -0.63% | 1.00x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 2 | PONS/USD | 0.1292 | 71.03 | -0.69% | 1.59x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 3 | HYPE/USD | 60.21 | 70.05 | -0.59% | 12.76x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 7.25421 | 69.39 | -0.30% | 2.42x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 57.91 | 68.66 | -0.29% | 1.84x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 47537.7 | 67.77 | -0.29% | 1.52x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1461.02 | 62.70 | -0.21% | 1.29x | WEAK 41/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.77956 | 62.67 | -0.22% | 1.39x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 9 | XDG/USD | 0.0476576 | 53.42 | -0.38% | 1.25x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | XLM/USD | 0.12409 | 52.11 | -0.44% | 1.03x | WEAK 36/100 | HIGH 68/100 | Watch |
| 11 | TAO/USD | 147.1839 | 50.83 | -0.49% | 1.31x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 12 | AVAX/USD | 5.849 | 48.66 | -0.46% | 0.09x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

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
