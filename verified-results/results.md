# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T23:40:36.451217+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49932882419
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4ead5882c9455860f2cd898e2d7bafca1bdcb7ae (atomic ledger/results publication)
**Ledger generation:** 4434 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 648.71 | 102.990 | 87.503 | +5.14% | +0.10% | 3.38x | 6.9 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | FARTCOIN/USD | 0.0622 | 96.441 | 81.602 | +6.95% | -0.03% | 18.27x | 4.8 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.624e-06 | 91.458 | 75.905 | +4.83% | +0.11% | 7.54x | 5.5 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 24.585 | 89.766 | 90.451 | +6.81% | -0.02% | 0.94x | 5.3 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002391 | 78.490 | 61.601 | +3.91% | +0.38% | 5.96x | 4.2 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | STRONG 94/100 | HIGH 60/100 | Consider small entry | WATCH |
| 6 | TAO/USD | 150.0585 | 77.575 | 80.171 | +3.91% | -0.19% | 0.84x | 4.4 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.18 | 73.215 | 67.186 | +1.85% | +0.57% | 1.32x | 1.6 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1013 | 69.485 | 70.814 | +5.08% | +0.00% | 0.87x | 19.8 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 4.7169 | 63.663 | 72.942 | +7.27% | -0.54% | 0.34x | 9.6 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.653 | 62.467 | 59.184 | +2.97% | -0.19% | 1.43x | 3.5 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.297 | 61.130 | 70.309 | +6.74% | -0.04% | 0.10x | 17.4 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | INJ/USD | 4.722 | 56.877 | 39.963 | +0.98% | +0.38% | 6.68x | 4.2 | 2026-12-16T23:40:27.635820+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 90.451 | 24.585 | -0.02% | 0.94x |
| 2 | ZEC/USD | 87.503 | 648.71 | +0.10% | 3.38x |
| 3 | FARTCOIN/USD | 81.602 | 0.0622 | -0.03% | 18.27x |
| 4 | TAO/USD | 80.171 | 150.0585 | -0.19% | 0.84x |
| 5 | PEPE/USD | 75.905 | 3.624e-06 | +0.11% | 7.54x |
| 6 | PIEVERSE/USD | 72.942 | 4.7169 | -0.54% | 0.34x |
| 7 | ENA/USD | 70.814 | 0.1013 | +0.00% | 0.87x |
| 8 | LIGHTER/USD | 70.309 | 2.297 | -0.04% | 0.10x |
| 9 | HYPE/USD | 67.186 | 63.18 | +0.57% | 1.32x |
| 10 | PUMP/USD | 61.601 | 0.002391 | +0.38% | 5.96x |
| 11 | AVAX/USD | 59.184 | 5.653 | -0.19% | 1.43x |
| 12 | INJ/USD | 39.963 | 4.722 | +0.38% | 6.68x |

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

- Persisted scans: 4434; predictions: 43089; observations: 2680487.
- Matured sampled outcomes across 1/6/24/48h: 126902; gap abstentions: 40455. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49932882419 · **Generation:** 4434 · **Legacy run:** 49932882419
**Main quote time:** 2026-12-16T23:40:36.451217+00:00 · **Legacy report time:** 2026-12-16T23:41:08.733655+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 648.71 | 102.99 | +0.10% | 3.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | FARTCOIN/USD | 0.0622 | 96.44 | -0.03% | 18.27x | STRONG 78/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.624e-06 | 91.46 | +0.11% | 7.54x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 24.585 | 89.77 | -0.02% | 0.94x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 5 | PUMP/USD ⭐ | 0.002391 | 78.49 | +0.38% | 5.96x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 6 | TAO/USD | 150.0585 | 77.58 | -0.19% | 0.84x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | HYPE/USD ⭐ | 63.18 | 73.22 | +0.57% | 1.32x | STRONG 92/100 | HIGH 55/100 | Watch |
| 8 | ENA/USD | 0.1013 | 69.49 | +0.00% | 0.87x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 9 | PIEVERSE/USD | 4.7169 | 63.66 | -0.54% | 0.34x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 10 | AVAX/USD | 5.653 | 62.47 | -0.19% | 1.43x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 11 | LIGHTER/USD | 2.297 | 61.13 | -0.04% | 0.10x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 12 | INJ/USD | 4.722 | 56.88 | +0.38% | 6.68x | STRONG 83/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 648.72 | 96.57 | +0.10% | 3.38x | 26230 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.627e-06 | 91.21 | +0.11% | 7.54x | 4745 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.002391 | 88.50 | +0.38% | 5.96x | 2956 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 63.19 | 71.09 | +0.57% | 1.32x | 14715 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, PEPE/USD, PUMP/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
