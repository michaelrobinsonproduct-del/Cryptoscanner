# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T10:17:22.406403+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46624585976
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 1e7db66a97f5eefa11a2128b32eb8c1eda758767 (atomic ledger/results publication)
**Ledger generation:** 2573 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.905 | 92.899 | 96.046 | +6.28% | +0.21% | 0.58x | 5.8 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.3009 | 90.476 | 89.790 | +5.21% | +0.40% | 0.87x | 3.3 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SKY/USD | 0.05359 | 89.464 | 77.206 | +7.55% | +2.04% | 1.20x | 9.3 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XTEN/USD | 0.1456 | 85.163 | 82.770 | +9.56% | -2.52% | 3.21x | 34.5 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | PUMP/USD | 0.00294 | 80.167 | 86.027 | +4.89% | +0.10% | 0.36x | 3.4 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1707.26 | 76.281 | 73.394 | +2.63% | +0.23% | 1.17x | 0.1 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1078 | 72.523 | 68.738 | +3.85% | +0.19% | 1.29x | 9.3 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XBT/USD | 61034.8 | 70.554 | 72.590 | +2.51% | +0.15% | 0.72x | 0.0 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | HYPE/USD | 69.75 | 67.255 | 72.615 | +2.62% | +0.39% | 0.27x | 1.4 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.1516 | 65.350 | 71.696 | +3.01% | +0.22% | 0.26x | 4.5 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.95829 | 65.073 | 67.136 | +1.74% | +0.10% | 0.74x | 0.1 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | QNT/USD | 145.93 | 63.839 | 70.226 | +4.27% | -0.21% | 0.46x | 2.1 | 2026-12-01T10:17:16.066213+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.046 | 25.905 | +0.21% | 0.58x |
| 2 | NEAR/USD | 89.790 | 3.3009 | +0.40% | 0.87x |
| 3 | PUMP/USD | 86.027 | 0.00294 | +0.10% | 0.36x |
| 4 | XTEN/USD | 82.770 | 0.1456 | -2.52% | 3.21x |
| 5 | SKY/USD | 77.206 | 0.05359 | +2.04% | 1.20x |
| 6 | ETH/USD | 73.394 | 1707.26 | +0.23% | 1.17x |
| 7 | HYPE/USD | 72.615 | 69.75 | +0.39% | 0.27x |
| 8 | XBT/USD | 72.590 | 61034.8 | +0.15% | 0.72x |
| 9 | ADA/USD | 71.696 | 0.1516 | +0.22% | 0.26x |
| 10 | QNT/USD | 70.226 | 145.93 | -0.21% | 0.46x |
| 11 | ENA/USD | 68.738 | 0.1078 | +0.19% | 1.29x |
| 12 | XRP/USD | 67.136 | 0.95829 | +0.10% | 0.74x |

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

- Persisted scans: 2573; predictions: 23072; observations: 1559474.
- Matured sampled outcomes across 1/6/24/48h: 60986; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 200 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46624585976 · **Generation:** 2573 · **Legacy run:** 46624585976
**Main quote time:** 2026-12-01T10:17:22.406403+00:00 · **Legacy report time:** 2026-12-01T10:18:30.014316+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.905 | 92.90 | +0.21% | 0.58x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 2 | NEAR/USD | 3.3009 | 90.48 | +0.40% | 0.87x | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | SKY/USD ⭐ | 0.05359 | 89.46 | +2.04% | 1.20x | STRONG 90/100 | HIGH 62/100 | Watch |
| 4 | XTEN/USD | 0.1456 | 85.16 | -2.52% | 3.21x | MODERATE 63/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | PUMP/USD | 0.00294 | 80.17 | +0.10% | 0.36x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD ⭐ | 1707.26 | 76.28 | +0.23% | 1.17x | STRONG 83/100 | HIGH 62/100 | Watch |
| 7 | ENA/USD ⭐ | 0.1078 | 72.52 | +0.19% | 1.29x | STRONG 71/100 | HIGH 55/100 | Watch |
| 8 | XBT/USD | 61034.8 | 70.55 | +0.15% | 0.72x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 9 | HYPE/USD | 69.75 | 67.25 | +0.39% | 0.27x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.1516 | 65.35 | +0.22% | 0.26x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.95829 | 65.07 | +0.10% | 0.74x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 12 | QNT/USD | 145.93 | 63.84 | -0.21% | 0.46x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1706.84 | 84.55 | +0.23% | 1.17x | 49498 | STRONG 87/100 | HIGH 62/100 | Watch |
| 2 | SKY/USD ⭐ | 0.05362 | 81.14 | +2.04% | 1.20x | 6453 | STRONG 86/100 | HIGH 62/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1078 | 79.79 | +0.19% | 1.29x | 4099 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SKY/USD, ETH/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
