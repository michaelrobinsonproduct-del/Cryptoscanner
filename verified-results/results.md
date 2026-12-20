# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T19:07:15.072693+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50666548573
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7a9fcfa89c06896f0285a776491d4bb662e1b826 (atomic ledger/results publication)
**Ledger generation:** 4809 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.346 | 93.279 | 95.368 | +9.70% | +0.30% | 0.64x | 9.3 | 2026-12-20T19:07:09.066873+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11459 | 75.663 | 88.039 | +9.68% | -1.53% | 0.53x | 6.1 | 2026-12-20T19:07:09.066873+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | NIGHT/USD | 0.04095 | 73.024 | 76.192 | +4.97% | -0.70% | 1.03x | 2.4 | 2026-12-20T19:07:09.066873+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PROS/USD | 0.659 | 72.916 | 74.496 | +9.76% | -0.17% | 0.93x | 6.1 | 2026-12-20T19:07:09.066873+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | LTC/USD | 44.17 | 60.715 | 59.459 | +0.80% | +0.11% | 1.07x | 2.3 | 2026-12-20T19:07:09.066873+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.92 | 59.304 | 70.703 | +9.03% | -1.39% | 0.55x | 16.3 | 2026-12-20T19:07:09.066873+00:00 | Not calibrated | WEAK 30/100 | EXTREME 91/100 | Do nothing | WATCH |
| 7 | HYPE/USD | 66.7 | 55.458 | 56.461 | +0.32% | +0.09% | 0.85x | 1.5 | 2026-12-20T19:07:09.066873+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XMR/USD | 382.72 | 54.604 | 55.849 | +0.63% | +0.28% | 0.74x | 7.1 | 2026-12-20T19:07:09.066873+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.5158 | 50.222 | 49.239 | +3.64% | +0.36% | 0.92x | 21.8 | 2026-12-20T19:07:09.066873+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | LINK/USD | 7.94358 | 47.361 | 50.632 | +0.53% | +0.15% | 0.60x | 2.1 | 2026-12-20T19:07:09.066873+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1567 | 36.957 | 38.960 | +1.89% | +0.90% | 0.35x | 12.7 | 2026-12-20T19:07:09.066873+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.368 | 31.346 | +0.30% | 0.64x |
| 2 | ALGO/USD | 88.039 | 0.11459 | -1.53% | 0.53x |
| 3 | NIGHT/USD | 76.192 | 0.04095 | -0.70% | 1.03x |
| 4 | PROS/USD | 74.496 | 0.659 | -0.17% | 0.93x |
| 5 | PIEVERSE/USD | 70.703 | 3.92 | -1.39% | 0.55x |
| 6 | LTC/USD | 59.459 | 44.17 | +0.11% | 1.07x |
| 7 | HYPE/USD | 56.461 | 66.7 | +0.09% | 0.85x |
| 8 | XMR/USD | 55.849 | 382.72 | +0.28% | 0.74x |
| 9 | LINK/USD | 50.632 | 7.94358 | +0.15% | 0.60x |
| 10 | PEARL/USD | 49.239 | 1.5158 | +0.36% | 0.92x |
| 11 | PONS/USD | 38.960 | 0.1567 | +0.90% | 0.35x |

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

- Persisted scans: 4809; predictions: 47302; observations: 2905773.
- Matured sampled outcomes across 1/6/24/48h: 139721; gap abstentions: 45978. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50666548573 · **Generation:** 4809 · **Legacy run:** 50666548573
**Main quote time:** 2026-12-20T19:07:15.072693+00:00 · **Legacy report time:** 2026-12-20T19:07:45.942311+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.346 | 93.28 | +0.30% | 0.64x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.11459 | 75.66 | -1.53% | 0.53x | WEAK 43/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | NIGHT/USD | 0.04095 | 73.02 | -0.70% | 1.03x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 4 | PROS/USD | 0.659 | 72.92 | -0.17% | 0.93x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 5 | LTC/USD ⭐ | 44.17 | 60.71 | +0.11% | 1.07x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 6 | PIEVERSE/USD | 3.92 | 59.30 | -1.39% | 0.55x | WEAK 30/100 | EXTREME 91/100 | Do nothing |
| 7 | HYPE/USD | 66.7 | 55.46 | +0.09% | 0.85x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 8 | XMR/USD | 382.72 | 54.60 | +0.28% | 0.74x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEARL/USD | 1.5158 | 50.22 | +0.36% | 0.92x | MODERATE 45/100 | VERY_HIGH 79/100 | Watch |
| 10 | LINK/USD | 7.94358 | 47.36 | +0.15% | 0.60x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 11 | PONS/USD | 0.1567 | 36.96 | +0.90% | 0.35x | WEAK 43/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 44.18 | 57.95 | +0.11% | 1.07x | 12124 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 2 | SOL/USD | 60.41 | 53.85 | +0.27% | 2.17x | 27346 | STRONG 82/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
