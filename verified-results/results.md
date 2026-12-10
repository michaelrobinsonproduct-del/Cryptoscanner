# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T17:09:52.644964+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48600647443
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f6bd5c1de7d6c0b5e6d5686380b32531ab29384e (atomic ledger/results publication)
**Ledger generation:** 3699 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 588; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.100801 | 84.509 | 88.090 | +8.23% | +0.41% | 0.44x | 4.1 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09537 | 71.053 | 56.053 | +1.38% | +0.00% | 14.21x | 3.1 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.2925 | 70.544 | 44.989 | +3.28% | +3.12% | 2.00x | 24.0 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | VVV/USD | 25.054 | 53.441 | 56.035 | +0.80% | -0.57% | 1.02x | 4.8 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 5 | MORPHO/USD | 1.29701 | 50.448 | 35.456 | +1.12% | -0.00% | 6.65x | 8.0 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | TRUST/USD | 0.07803 | 49.639 | 40.081 | +1.47% | +0.77% | 1.57x | 12.8 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 7 | AZTEC/USD | 0.008997 | 45.977 | 44.806 | +3.13% | +1.49% | 0.37x | 15.6 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.4621 | 40.758 | 43.444 | +1.63% | +0.54% | 0.46x | 1.4 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | FET/USD | 0.0887 | 39.929 | 46.349 | +2.07% | -0.56% | 0.64x | 22.6 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | WEAK 15/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | XDC/USD | 0.02422 | 37.968 | 33.219 | +1.21% | +0.08% | 1.43x | 16.5 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | MODERATE 49/100 | HIGH 66/100 | Watch | WATCH |
| 11 | JTO/USD | 0.16503 | 36.682 | 54.288 | +7.44% | -2.25% | 0.36x | 43.1 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | WEAK 8/100 | EXTREME 100/100 | Do nothing | WATCH |
| 12 | STRK/USD | 0.04345 | 33.623 | 43.000 | +0.86% | -1.04% | 0.58x | 11.5 | 2026-12-10T17:09:44.955130+00:00 | Not calibrated | WEAK 17/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 88.090 | 0.100801 | +0.41% | 0.44x |
| 2 | ALGO/USD | 56.053 | 0.09537 | +0.00% | 14.21x |
| 3 | VVV/USD | 56.035 | 25.054 | -0.57% | 1.02x |
| 4 | JTO/USD | 54.288 | 0.16503 | -2.25% | 0.36x |
| 5 | FET/USD | 46.349 | 0.0887 | -0.56% | 0.64x |
| 6 | GRASS/USD | 44.989 | 0.2925 | +3.12% | 2.00x |
| 7 | AZTEC/USD | 44.806 | 0.008997 | +1.49% | 0.37x |
| 8 | PEARL/USD | 43.444 | 1.4621 | +0.54% | 0.46x |
| 9 | STRK/USD | 43.000 | 0.04345 | -1.04% | 0.58x |
| 10 | TRUST/USD | 40.081 | 0.07803 | +0.77% | 1.57x |
| 11 | MORPHO/USD | 35.456 | 1.29701 | -0.00% | 6.65x |
| 12 | XDC/USD | 33.219 | 0.02422 | +0.08% | 1.43x |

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

- Persisted scans: 3699; predictions: 34773; observations: 2240102.
- Matured sampled outcomes across 1/6/24/48h: 98111; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48600647443 · **Generation:** 3699 · **Legacy run:** 48600647443
**Main quote time:** 2026-12-10T17:09:52.644964+00:00 · **Legacy report time:** 2026-12-10T17:10:38.639758+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD | 0.100801 | 84.51 | +0.41% | 0.44x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09537 | 71.05 | +0.00% | 14.21x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | GRASS/USD ⭐ | 0.2925 | 70.54 | +3.12% | 2.00x | STRONG 80/100 | VERY_HIGH 82/100 | Watch |
| 4 | VVV/USD | 25.054 | 53.44 | -0.57% | 1.02x | WEAK 37/100 | HIGH 68/100 | Watch |
| 5 | MORPHO/USD | 1.29701 | 50.45 | -0.00% | 6.65x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 6 | TRUST/USD | 0.07803 | 49.64 | +0.77% | 1.57x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 7 | AZTEC/USD | 0.008997 | 45.98 | +1.49% | 0.37x | MODERATE 48/100 | EXTREME 88/100 | Do nothing |
| 8 | PEARL/USD | 1.4621 | 40.76 | +0.54% | 0.46x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 9 | FET/USD | 0.0887 | 39.93 | -0.56% | 0.64x | WEAK 15/100 | EXTREME 88/100 | Do nothing |
| 10 | XDC/USD | 0.02422 | 37.97 | +0.08% | 1.43x | MODERATE 49/100 | HIGH 66/100 | Watch |
| 11 | JTO/USD | 0.16503 | 36.68 | -2.25% | 0.36x | WEAK 8/100 | EXTREME 100/100 | Do nothing |
| 12 | STRK/USD | 0.04345 | 33.62 | -1.04% | 0.58x | WEAK 17/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.2925 | 64.96 | +0.86% | 2.86x | 1576 | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09495 | 54.01 | +0.68% | 12.23x | 8803 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, GRASS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
