# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T01:58:44.542160+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47015402551
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 0b65354e73b7cb708ab55cb9fdacbd6e486bd944 (atomic ledger/results publication)
**Ledger generation:** 2803 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.93255 | 74.633 | 59.440 | +0.67% | +0.04% | 9.19x | 0.5 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SUI/USD | 0.6652 | 71.465 | 56.089 | +1.06% | +0.08% | 2.97x | 1.5 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XLM/USD | 0.1212 | 69.283 | 57.015 | +0.29% | -0.07% | 2.26x | 0.1 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 71.27 | 67.565 | 62.145 | +1.12% | +0.13% | 1.48x | 1.4 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XMR/USD | 391 | 65.264 | 58.318 | +0.62% | +0.44% | 1.47x | 2.0 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1665.45 | 60.712 | 63.513 | +1.22% | +0.15% | 0.64x | 0.1 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 59464.3 | 59.862 | 62.107 | +1.02% | +0.19% | 0.68x | 0.0 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 8.91309 | 56.710 | 47.515 | +0.78% | +0.01% | 1.91x | 2.2 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.5059 | 53.953 | 51.757 | +2.90% | +0.67% | 0.88x | 4.0 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 10 | ZEC/USD | 778.74 | 53.093 | 60.376 | +1.14% | +0.14% | 0.20x | 5.3 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XAUT/USD | 3653 | 51.717 | 35.327 | +0.58% | +0.28% | 2.78x | 1.4 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 12 | NEAR/USD | 3.1535 | 50.002 | 56.564 | +0.38% | -0.04% | 0.36x | 2.2 | 2026-12-03T01:58:36.898493+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 63.513 | 1665.45 | +0.15% | 0.64x |
| 2 | SOL/USD | 62.145 | 71.27 | +0.13% | 1.48x |
| 3 | XBT/USD | 62.107 | 59464.3 | +0.19% | 0.68x |
| 4 | ZEC/USD | 60.376 | 778.74 | +0.14% | 0.20x |
| 5 | XRP/USD | 59.440 | 0.93255 | +0.04% | 9.19x |
| 6 | XMR/USD | 58.318 | 391 | +0.44% | 1.47x |
| 7 | XLM/USD | 57.015 | 0.1212 | -0.07% | 2.26x |
| 8 | NEAR/USD | 56.564 | 3.1535 | -0.04% | 0.36x |
| 9 | SUI/USD | 56.089 | 0.6652 | +0.08% | 2.97x |
| 10 | PEARL/USD | 51.757 | 1.5059 | +0.67% | 0.88x |
| 11 | LINK/USD | 47.515 | 8.91309 | +0.01% | 1.91x |
| 12 | XAUT/USD | 35.327 | 3653 | +0.28% | 2.78x |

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

- Persisted scans: 2803; predictions: 25677; observations: 1699919.
- Matured sampled outcomes across 1/6/24/48h: 71401; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 362 (sampled only; not a success-rate estimate).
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

**Writer:** 47015402551 · **Generation:** 2803 · **Legacy run:** 47015402551
**Main quote time:** 2026-12-03T01:58:44.542160+00:00 · **Legacy report time:** 2026-12-03T01:59:42.988631+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.93255 | 74.63 | +0.04% | 9.19x | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.6652 | 71.47 | +0.08% | 2.97x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | XLM/USD | 0.1212 | 69.28 | -0.07% | 2.26x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD ⭐ | 71.27 | 67.56 | +0.13% | 1.48x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | XMR/USD ⭐ | 391 | 65.26 | +0.44% | 1.47x | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1665.45 | 60.71 | +0.15% | 0.64x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD | 59464.3 | 59.86 | +0.19% | 0.68x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 8.91309 | 56.71 | +0.01% | 1.91x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 9 | PEARL/USD | 1.5059 | 53.95 | +0.67% | 0.88x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 10 | ZEC/USD | 778.74 | 53.09 | +0.14% | 0.20x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | XAUT/USD | 3653 | 51.72 | +0.28% | 2.78x | STRONG 81/100 | HIGH 60/100 | Watch |
| 12 | NEAR/USD | 3.1535 | 50.00 | -0.04% | 0.36x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD | 0.1387 | 66.53 | +1.38% | 29.29x | 1950 | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 2 | SOL/USD ⭐ | 71.24 | 64.43 | +0.13% | 1.48x | 33293 | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.665 | 63.15 | +0.08% | 2.97x | 4357 | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 391 | 62.15 | +0.44% | 1.47x | 12184 | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD | 4.8281 | 58.26 | +0.27% | 1.84x | 4310 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, SOL/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
