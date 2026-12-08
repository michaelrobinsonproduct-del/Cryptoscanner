# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T18:08:25.848424+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48125846730
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e0a42d2d2bc1b3730d29e48c178c1ac25109b2e5 (atomic ledger/results publication)
**Ledger generation:** 3436 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 589; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 341.6 | 117.026 | 96.342 | +8.16% | +1.81% | 2.16x | 7.3 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | AAVE/USD | 90.95 | 101.609 | 82.059 | +7.15% | +0.91% | 2.95x | 4.4 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 60.6 | 93.562 | 71.941 | +2.54% | +1.32% | 4.69x | 1.7 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XRP/USD | 0.80126 | 86.547 | 67.615 | +1.84% | +0.79% | 2.91x | 0.5 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PEPE/USD | 3.739e-06 | 79.510 | 74.714 | +4.15% | +0.59% | 1.18x | 2.7 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HYPE/USD | 59.4 | 78.272 | 71.257 | +2.80% | +1.09% | 1.15x | 6.7 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 7 | NEAR/USD | 3 | 74.358 | 68.647 | +2.47% | +1.80% | 0.67x | 7.3 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XDC/USD | 0.02576 | 71.163 | 66.250 | +4.80% | +0.35% | 1.32x | 7.8 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 9 | BILL/USD | 0.004184 | 70.605 | 65.972 | +10.89% | +1.36% | 0.78x | 21.5 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | APE/USD | 0.04128 | 70.347 | 64.828 | +6.12% | +0.86% | 1.12x | 21.8 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 11 | ANTS/USD | 0.2923 | 68.499 | 70.249 | +6.10% | -0.27% | 0.96x | 10.3 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 12 | XBT/USD | 47554 | 66.493 | 57.264 | +0.32% | +0.85% | 1.50x | 0.0 | 2026-12-08T18:08:17.858609+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.342 | 341.6 | +1.81% | 2.16x |
| 2 | AAVE/USD | 82.059 | 90.95 | +0.91% | 2.95x |
| 3 | PEPE/USD | 74.714 | 3.739e-06 | +0.59% | 1.18x |
| 4 | SOL/USD | 71.941 | 60.6 | +1.32% | 4.69x |
| 5 | HYPE/USD | 71.257 | 59.4 | +1.09% | 1.15x |
| 6 | ANTS/USD | 70.249 | 0.2923 | -0.27% | 0.96x |
| 7 | NEAR/USD | 68.647 | 3 | +1.80% | 0.67x |
| 8 | XRP/USD | 67.615 | 0.80126 | +0.79% | 2.91x |
| 9 | XDC/USD | 66.250 | 0.02576 | +0.35% | 1.32x |
| 10 | BILL/USD | 65.972 | 0.004184 | +1.36% | 0.78x |
| 11 | APE/USD | 64.828 | 0.04128 | +0.86% | 1.12x |
| 12 | XBT/USD | 57.264 | 47554 | +0.85% | 1.50x |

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

- Persisted scans: 3436; predictions: 32152; observations: 2083738.
- Matured sampled outcomes across 1/6/24/48h: 91759; gap abstentions: 34542. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48125846730 · **Generation:** 3436 · **Legacy run:** 48125846730
**Main quote time:** 2026-12-08T18:08:25.848424+00:00 · **Legacy report time:** 2026-12-08T18:08:52.136217+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 341.6 | 117.03 | +1.81% | 2.16x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AAVE/USD ⭐ | 90.95 | 101.61 | +0.91% | 2.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 60.6 | 93.56 | +1.32% | 4.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.80126 | 86.55 | +0.79% | 2.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PEPE/USD ⭐ | 3.739e-06 | 79.51 | +0.59% | 1.18x | STRONG 85/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD ⭐ | 59.4 | 78.27 | +1.09% | 1.15x | STRONG 84/100 | HIGH 62/100 | Watch |
| 7 | NEAR/USD | 3 | 74.36 | +1.80% | 0.67x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 8 | XDC/USD ⭐ | 0.02576 | 71.16 | +0.35% | 1.32x | STRONG 91/100 | HIGH 60/100 | Watch |
| 9 | BILL/USD | 0.004184 | 70.61 | +1.36% | 0.78x | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |
| 10 | APE/USD ⭐ | 0.04128 | 70.35 | +0.86% | 1.12x | STRONG 70/100 | VERY_HIGH 79/100 | Watch |
| 11 | ANTS/USD | 0.2923 | 68.50 | -0.27% | 0.96x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 12 | XBT/USD | 47554 | 66.49 | +0.85% | 1.50x | STRONG 78/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 342.52 | 95.08 | +1.81% | 2.16x | 11389 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ENA/USD | 0.1007 | 94.67 | +3.95% | 4.36x | 4058 | STRONG 97/100 | VERY_HIGH 71/100 | Watch |
| 3 | SOL/USD ⭐ | 60.88 | 93.54 | +1.32% | 4.69x | 40602 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XRP/USD ⭐ | 0.80405 | 88.08 | +0.79% | 2.91x | 30568 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | AAVE/USD ⭐ | 91.53 | 86.12 | +0.91% | 2.95x | 4718 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | PEPE/USD ⭐ | 3.748e-06 | 82.73 | +0.59% | 1.18x | 5783 | STRONG 86/100 | HIGH 62/100 | Watch |
| 7 | HYPE/USD ⭐ | 59.43 | 80.07 | +1.09% | 1.15x | 14246 | STRONG 85/100 | HIGH 62/100 | Watch |
| 8 | XDC/USD ⭐ | 0.02576 | 76.23 | +0.35% | 1.32x | 4383 | STRONG 88/100 | HIGH 66/100 | Watch |
| 9 | APE/USD ⭐ | 0.04128 | 74.80 | +0.86% | 1.12x | 8014 | STRONG 72/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** XMR/USD, AAVE/USD, SOL/USD, XRP/USD, PEPE/USD, HYPE/USD, XDC/USD, APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
