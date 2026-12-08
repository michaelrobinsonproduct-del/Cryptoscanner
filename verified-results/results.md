# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T23:44:57.418009+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48188873586
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 14f0eec31ea2bc7932aa1fe6042ad9577404f997 (atomic ledger/results publication)
**Ledger generation:** 3469 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 348.26 | 109.686 | 96.409 | +10.26% | -0.34% | 2.67x | 7.2 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.05 | 87.977 | 81.668 | +3.93% | +0.23% | 1.51x | 1.7 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 776.34 | 85.504 | 86.132 | +4.96% | +0.85% | 0.51x | 7.2 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79334 | 73.185 | 60.314 | +0.83% | -0.01% | 2.29x | 1.0 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0488215 | 72.963 | 57.902 | +0.58% | +0.01% | 4.95x | 1.9 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 47521.8 | 72.928 | 56.788 | +0.26% | +0.23% | 8.42x | 0.0 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | PEPE/USD | 3.714e-06 | 67.906 | 67.262 | +3.45% | -0.11% | 1.12x | 5.4 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | SOL/USD | 60.13 | 62.777 | 65.536 | +1.74% | +0.27% | 0.59x | 3.3 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5935 | 54.677 | 53.322 | +0.82% | +0.29% | 0.99x | 1.7 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.707 | 52.838 | 55.585 | +2.51% | +0.12% | 0.66x | 1.8 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | POL/USD | 0.06094 | 48.858 | 32.375 | +0.63% | +0.30% | 2.97x | 8.2 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.9533 | 48.471 | 60.129 | +0.88% | -0.53% | 0.10x | 2.0 | 2026-12-08T23:44:51.226820+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.409 | 348.26 | -0.34% | 2.67x |
| 2 | ZEC/USD | 86.132 | 776.34 | +0.85% | 0.51x |
| 3 | HYPE/USD | 81.668 | 60.05 | +0.23% | 1.51x |
| 4 | PEPE/USD | 67.262 | 3.714e-06 | -0.11% | 1.12x |
| 5 | SOL/USD | 65.536 | 60.13 | +0.27% | 0.59x |
| 6 | XRP/USD | 60.314 | 0.79334 | -0.01% | 2.29x |
| 7 | NEAR/USD | 60.129 | 2.9533 | -0.53% | 0.10x |
| 8 | XDG/USD | 57.902 | 0.0488215 | +0.01% | 4.95x |
| 9 | XBT/USD | 56.788 | 47521.8 | +0.23% | 8.42x |
| 10 | AVAX/USD | 55.585 | 5.707 | +0.12% | 0.66x |
| 11 | SUI/USD | 53.322 | 0.5935 | +0.29% | 0.99x |
| 12 | POL/USD | 32.375 | 0.06094 | +0.30% | 2.97x |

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

- Persisted scans: 3469; predictions: 32543; observations: 2103254.
- Matured sampled outcomes across 1/6/24/48h: 92090; gap abstentions: 35106. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48188873586 · **Generation:** 3469 · **Legacy run:** 48188873586
**Main quote time:** 2026-12-08T23:44:57.418009+00:00 · **Legacy report time:** 2026-12-08T23:45:33.849907+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 348.26 | 109.69 | -0.34% | 2.67x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 60.05 | 87.98 | +0.23% | 1.51x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 776.34 | 85.50 | +0.85% | 0.51x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | XRP/USD | 0.79334 | 73.19 | -0.01% | 2.29x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0488215 | 72.96 | +0.01% | 4.95x | STRONG 81/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 47521.8 | 72.93 | +0.23% | 8.42x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | PEPE/USD | 3.714e-06 | 67.91 | -0.11% | 1.12x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | SOL/USD | 60.13 | 62.78 | +0.27% | 0.59x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.5935 | 54.68 | +0.29% | 0.99x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 10 | AVAX/USD ⭐ | 5.707 | 52.84 | +0.12% | 0.66x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | POL/USD | 0.06094 | 48.86 | +0.30% | 2.97x | STRONG 79/100 | HIGH 60/100 | Watch |
| 12 | NEAR/USD | 2.9533 | 48.47 | -0.53% | 0.10x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 347.52 | 93.26 | +0.16% | 2.65x | 11974 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | AVAX/USD ⭐ | 5.707 | 66.46 | +0.28% | 1.03x | 3203 | STRONG 78/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
