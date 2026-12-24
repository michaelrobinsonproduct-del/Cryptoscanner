# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T03:20:21.288662+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51498588300
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 16200600eeba89426798d66073c507ee9417b587 (atomic ledger/results publication)
**Ledger generation:** 5228 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 170.7758 | 76.313 | 58.651 | +1.19% | +0.53% | 7.63x | 9.4 | 2026-12-24T03:20:16.277219+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZIG/USD | 0.026 | 61.160 | 36.651 | +2.16% | +2.56% | 2.17x | 19.5 | 2026-12-24T03:20:16.277219+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ETH/USD | 1529.45 | 55.185 | 57.217 | +0.32% | -0.11% | 0.85x | 0.1 | 2026-12-24T03:20:16.277219+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | XTEN/USD | 0.1727 | 52.906 | 47.022 | +2.74% | +1.11% | 1.03x | 5.8 | 2026-12-24T03:20:16.277219+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | CC/USD | 0.07994 | 50.312 | 43.285 | +1.19% | +0.01% | 1.70x | 1.3 | 2026-12-24T03:20:16.277219+00:00 | Not calibrated | MODERATE 60/100 | HIGH 60/100 | Watch | WATCH |
| 6 | VVV/USD | 32.665 | 44.535 | 49.806 | +0.82% | +0.21% | 0.37x | 6.4 | 2026-12-24T03:20:16.277219+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ONDO/USD | 0.16405 | 42.627 | 44.892 | +1.52% | +0.61% | 0.47x | 8.5 | 2026-12-24T03:20:16.277219+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | UNI/USD | 4.3907 | 29.617 | 37.691 | +0.75% | +0.17% | 0.11x | 5.9 | 2026-12-24T03:20:16.277219+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | USELESS/USD | 0.11711 | 24.983 | 29.560 | +0.88% | -0.06% | 0.57x | 24.0 | 2026-12-24T03:20:16.277219+00:00 | Not calibrated | WEAK 7/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | KAS/USD | 0.02289 | 19.781 | 28.127 | +0.39% | +0.17% | 0.08x | 13.1 | 2026-12-24T03:20:16.277219+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 58.651 | 170.7758 | +0.53% | 7.63x |
| 2 | ETH/USD | 57.217 | 1529.45 | -0.11% | 0.85x |
| 3 | VVV/USD | 49.806 | 32.665 | +0.21% | 0.37x |
| 4 | XTEN/USD | 47.022 | 0.1727 | +1.11% | 1.03x |
| 5 | ONDO/USD | 44.892 | 0.16405 | +0.61% | 0.47x |
| 6 | CC/USD | 43.285 | 0.07994 | +0.01% | 1.70x |
| 7 | UNI/USD | 37.691 | 4.3907 | +0.17% | 0.11x |
| 8 | ZIG/USD | 36.651 | 0.026 | +2.56% | 2.17x |
| 9 | USELESS/USD | 29.560 | 0.11711 | -0.06% | 0.57x |
| 10 | KAS/USD | 28.127 | 0.02289 | +0.17% | 0.08x |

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

- Persisted scans: 5228; predictions: 50488; observations: 3157302.
- Matured sampled outcomes across 1/6/24/48h: 149042; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1077 (sampled only; not a success-rate estimate).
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

**Writer:** 51498588300 · **Generation:** 5228 · **Legacy run:** 51498588300
**Main quote time:** 2026-12-24T03:20:21.288662+00:00 · **Legacy report time:** 2026-12-24T03:21:19.815140+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 170.7758 | 76.31 | +0.53% | 7.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZIG/USD ⭐ | 0.026 | 61.16 | +2.56% | 2.17x | STRONG 91/100 | VERY_HIGH 73/100 | Watch |
| 3 | ETH/USD | 1529.45 | 55.19 | -0.11% | 0.85x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | XTEN/USD ⭐ | 0.1727 | 52.91 | +1.11% | 1.03x | STRONG 71/100 | VERY_HIGH 74/100 | Watch |
| 5 | CC/USD | 0.07994 | 50.31 | +0.01% | 1.70x | MODERATE 60/100 | HIGH 60/100 | Watch |
| 6 | VVV/USD | 32.665 | 44.53 | +0.21% | 0.37x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 7 | ONDO/USD | 0.16405 | 42.63 | +0.61% | 0.47x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 8 | UNI/USD | 4.3907 | 29.62 | +0.17% | 0.11x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 9 | USELESS/USD | 0.11711 | 24.98 | -0.06% | 0.57x | WEAK 7/100 | EXTREME 93/100 | Do nothing |
| 10 | KAS/USD | 0.02289 | 19.78 | +0.17% | 0.08x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD | 0.4191 | 74.53 | +0.34% | 2.65x | 2112 | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 170.7514 | 60.71 | +0.53% | 7.63x | 9637 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | ZIG/USD ⭐ | 0.026 | 55.04 | +2.56% | 2.17x | 1917 | STRONG 88/100 | VERY_HIGH 73/100 | Watch |
| 4 | XDG/USD | 0.0498151 | 54.43 | +0.09% | 1.38x | 9715 | MODERATE 62/100 | HIGH 55/100 | Watch |
| 5 | XTEN/USD ⭐ | 0.173 | 46.69 | +1.11% | 1.03x | 519 | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** TAO/USD, ZIG/USD, XTEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
