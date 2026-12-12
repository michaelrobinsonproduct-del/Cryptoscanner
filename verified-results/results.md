# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T15:55:58.970039+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48993751650
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1fe1b31e381c24263c6a4c6f9314c4a8933ca718 (atomic ledger/results publication)
**Ledger generation:** 3915 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.4 | 68.714 | 65.860 | +1.91% | +0.41% | 1.08x | 5.1 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 735.79 | 67.588 | 72.181 | +2.63% | +0.30% | 0.39x | 2.4 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XBT/USD | 48097.6 | 67.554 | 72.364 | +2.48% | -0.04% | 0.54x | 0.0 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.83499 | 67.070 | 71.844 | +8.72% | -0.91% | 0.98x | 35.6 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.03981 | 66.174 | 44.556 | +0.28% | +1.32% | 3.42x | 2.5 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XLM/USD | 0.12383 | 64.506 | 47.478 | +0.37% | +0.41% | 3.02x | 2.7 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ENA/USD | 0.0992 | 62.989 | 60.174 | +3.01% | -0.30% | 1.43x | 10.1 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 8 | FLR/USD | 0.004253 | 62.027 | 66.187 | +5.98% | +0.17% | 0.50x | 14.1 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | SOL/USD | 58.07 | 60.713 | 63.669 | +1.36% | +0.26% | 0.57x | 1.7 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.78697 | 60.601 | 66.266 | +1.66% | +0.29% | 0.29x | 0.8 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ETH/USD | 1472.59 | 58.829 | 66.460 | +1.64% | +0.04% | 0.21x | 0.1 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5877 | 54.697 | 56.726 | +1.82% | +0.34% | 0.63x | 1.7 | 2026-12-12T15:55:52.572428+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 72.364 | 48097.6 | -0.04% | 0.54x |
| 2 | ZEC/USD | 72.181 | 735.79 | +0.30% | 0.39x |
| 3 | DGAI/USD | 71.844 | 0.83499 | -0.91% | 0.98x |
| 4 | ETH/USD | 66.460 | 1472.59 | +0.04% | 0.21x |
| 5 | XRP/USD | 66.266 | 0.78697 | +0.29% | 0.29x |
| 6 | FLR/USD | 66.187 | 0.004253 | +0.17% | 0.50x |
| 7 | LTC/USD | 65.860 | 39.4 | +0.41% | 1.08x |
| 8 | SOL/USD | 63.669 | 58.07 | +0.26% | 0.57x |
| 9 | ENA/USD | 60.174 | 0.0992 | -0.30% | 1.43x |
| 10 | SUI/USD | 56.726 | 0.5877 | +0.34% | 0.63x |
| 11 | XLM/USD | 47.478 | 0.12383 | +0.41% | 3.02x |
| 12 | NIGHT/USD | 44.556 | 0.03981 | +1.32% | 3.42x |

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

- Persisted scans: 3915; predictions: 37217; observations: 2369200.
- Matured sampled outcomes across 1/6/24/48h: 107982; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 839 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48993751650 · **Generation:** 3915 · **Legacy run:** 48993751650
**Main quote time:** 2026-12-12T15:55:58.970039+00:00 · **Legacy report time:** 2026-12-12T15:56:50.330526+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.4 | 68.71 | +0.41% | 1.08x | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 735.79 | 67.59 | +0.30% | 0.39x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 3 | XBT/USD | 48097.6 | 67.55 | -0.04% | 0.54x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 4 | DGAI/USD | 0.83499 | 67.07 | -0.91% | 0.98x | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | NIGHT/USD | 0.03981 | 66.17 | +1.32% | 3.42x | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD | 0.12383 | 64.51 | +0.41% | 3.02x | STRONG 87/100 | HIGH 55/100 | Watch |
| 7 | ENA/USD | 0.0992 | 62.99 | -0.30% | 1.43x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 8 | FLR/USD | 0.004253 | 62.03 | +0.17% | 0.50x | MODERATE 46/100 | EXTREME 88/100 | Do nothing |
| 9 | SOL/USD | 58.07 | 60.71 | +0.26% | 0.57x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.78697 | 60.60 | +0.29% | 0.29x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 11 | ETH/USD | 1472.59 | 58.83 | +0.04% | 0.21x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5877 | 54.70 | +0.34% | 0.63x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.36 | 65.11 | +0.41% | 1.08x | 21277 | STRONG 78/100 | HIGH 62/100 | Watch |
| 2 | XDG/USD | 0.0479513 | 59.58 | +0.27% | 1.48x | 3582 | STRONG 75/100 | HIGH 60/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
