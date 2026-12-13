# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T10:11:39.523973+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49096173874
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 900801832ac44aa2a83c946ebfb4c1e27cc5276e (atomic ledger/results publication)
**Ledger generation:** 3994 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ICNT/USD | 0.3096 | 91.038 | 70.160 | +9.32% | +1.18% | 3.68x | 19.4 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | STRONG 96/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | KAS/USD | 0.02465 | 85.808 | 75.037 | +10.64% | -0.85% | 2.62x | 16.2 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ETH/USD | 1481.36 | 78.631 | 66.421 | +1.64% | -0.45% | 2.45x | 0.1 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78382 | 73.012 | 60.470 | +0.85% | -0.49% | 3.70x | 1.0 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 47978.8 | 70.196 | 60.520 | +0.79% | -0.65% | 2.29x | 0.0 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.527 | 68.878 | 67.654 | +2.18% | +0.15% | 1.05x | 5.1 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LTC/USD | 40.67 | 67.289 | 67.123 | +2.08% | +0.12% | 0.95x | 4.9 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.85221 | 63.861 | 63.790 | +3.17% | +0.30% | 0.86x | 6.3 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 9 | VVV/USD | 23.52 | 63.349 | 73.951 | +5.62% | -0.46% | 0.17x | 6.8 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | HYPE/USD | 60.85 | 63.150 | 71.775 | +2.63% | -0.23% | 0.25x | 3.3 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | PIEVERSE/USD | 4.5428 | 62.644 | 67.557 | +6.43% | +0.00% | 0.51x | 20.7 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | WEAK 41/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | UNI/USD | 3.9755 | 62.051 | 72.297 | +4.99% | -0.89% | 0.42x | 5.0 | 2026-12-13T10:11:31.791407+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KAS/USD | 75.037 | 0.02465 | -0.85% | 2.62x |
| 2 | VVV/USD | 73.951 | 23.52 | -0.46% | 0.17x |
| 3 | UNI/USD | 72.297 | 3.9755 | -0.89% | 0.42x |
| 4 | HYPE/USD | 71.775 | 60.85 | -0.23% | 0.25x |
| 5 | ICNT/USD | 70.160 | 0.3096 | +1.18% | 3.68x |
| 6 | NEAR/USD | 67.654 | 2.527 | +0.15% | 1.05x |
| 7 | PIEVERSE/USD | 67.557 | 4.5428 | +0.00% | 0.51x |
| 8 | LTC/USD | 67.123 | 40.67 | +0.12% | 0.95x |
| 9 | ETH/USD | 66.421 | 1481.36 | -0.45% | 2.45x |
| 10 | DGAI/USD | 63.790 | 0.85221 | +0.30% | 0.86x |
| 11 | XBT/USD | 60.520 | 47978.8 | -0.65% | 2.29x |
| 12 | XRP/USD | 60.470 | 0.78382 | -0.49% | 3.70x |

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

- Persisted scans: 3994; predictions: 38156; observations: 2416744.
- Matured sampled outcomes across 1/6/24/48h: 111763; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 931 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49096173874 · **Generation:** 3994 · **Legacy run:** 49096173874
**Main quote time:** 2026-12-13T10:11:39.523973+00:00 · **Legacy report time:** 2026-12-13T10:12:30.243399+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.3096 | 91.04 | +1.18% | 3.68x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | KAS/USD | 0.02465 | 85.81 | -0.85% | 2.62x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 3 | ETH/USD | 1481.36 | 78.63 | -0.45% | 2.45x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.78382 | 73.01 | -0.49% | 3.70x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 47978.8 | 70.20 | -0.65% | 2.29x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.527 | 68.88 | +0.15% | 1.05x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 7 | LTC/USD | 40.67 | 67.29 | +0.12% | 0.95x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | DGAI/USD | 0.85221 | 63.86 | +0.30% | 0.86x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 9 | VVV/USD | 23.52 | 63.35 | -0.46% | 0.17x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 10 | HYPE/USD | 60.85 | 63.15 | -0.23% | 0.25x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | PIEVERSE/USD | 4.5428 | 62.64 | +0.00% | 0.51x | WEAK 41/100 | EXTREME 87/100 | Do nothing |
| 12 | UNI/USD | 3.9755 | 62.05 | -0.89% | 0.42x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.3096 | 84.44 | +1.18% | 3.68x | 6822 | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.5287 | 70.08 | +0.15% | 1.05x | 10263 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ICNT/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
