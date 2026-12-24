# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T12:46:14.574230+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51586858663
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a6be4e76d6c027e8d06205ee8c0314b1bd85b2db (atomic ledger/results publication)
**Ledger generation:** 5273 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003006 | 92.174 | 84.174 | +7.66% | +0.37% | 1.62x | 10.0 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 48394.7 | 91.771 | 75.691 | +2.96% | +0.22% | 3.60x | 0.0 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1563.81 | 88.129 | 72.451 | +2.58% | +0.14% | 2.89x | 1.2 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 33.82 | 82.287 | 80.642 | +4.38% | -1.80% | 2.06x | 10.1 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | ZEC/USD | 748.69 | 81.580 | 88.946 | +5.19% | -0.39% | 0.46x | 4.8 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1328 | 72.319 | 84.073 | +5.40% | -0.75% | 0.20x | 7.5 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | STRK/USD | 0.06006 | 71.519 | 78.137 | +9.12% | -0.45% | 0.56x | 13.3 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.482 | 69.388 | 74.067 | +7.59% | -0.67% | 0.87x | 12.1 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | INJ/USD | 5.287 | 67.918 | 72.940 | +5.82% | -0.02% | 0.51x | 5.7 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | SOL/USD | 60.45 | 62.349 | 69.436 | +2.18% | -0.03% | 0.31x | 1.7 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.78691 | 62.302 | 65.983 | +1.63% | +0.03% | 0.62x | 0.9 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.050108 | 60.129 | 59.398 | +0.74% | +0.14% | 1.01x | 1.6 | 2026-12-24T12:46:05.901924+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 88.946 | 748.69 | -0.39% | 0.46x |
| 2 | PUMP/USD | 84.174 | 0.003006 | +0.37% | 1.62x |
| 3 | ENA/USD | 84.073 | 0.1328 | -0.75% | 0.20x |
| 4 | VVV/USD | 80.642 | 33.82 | -1.80% | 2.06x |
| 5 | STRK/USD | 78.137 | 0.06006 | -0.45% | 0.56x |
| 6 | XBT/USD | 75.691 | 48394.7 | +0.22% | 3.60x |
| 7 | LIGHTER/USD | 74.067 | 2.482 | -0.67% | 0.87x |
| 8 | INJ/USD | 72.940 | 5.287 | -0.02% | 0.51x |
| 9 | ETH/USD | 72.451 | 1563.81 | +0.14% | 2.89x |
| 10 | SOL/USD | 69.436 | 60.45 | -0.03% | 0.31x |
| 11 | XRP/USD | 65.983 | 0.78691 | +0.03% | 0.62x |
| 12 | XDG/USD | 59.398 | 0.050108 | +0.14% | 1.01x |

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

- Persisted scans: 5273; predictions: 51018; observations: 3184432.
- Matured sampled outcomes across 1/6/24/48h: 150829; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1108 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51586858663 · **Generation:** 5273 · **Legacy run:** 51586858663
**Main quote time:** 2026-12-24T12:46:14.574230+00:00 · **Legacy report time:** 2026-12-24T12:47:13.285183+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003006 | 92.17 | +0.37% | 1.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 48394.7 | 91.77 | +0.22% | 3.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1563.81 | 88.13 | +0.14% | 2.89x | STRONG 99/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 33.82 | 82.29 | -1.80% | 2.06x | MODERATE 66/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | ZEC/USD | 748.69 | 81.58 | -0.39% | 0.46x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 6 | ENA/USD | 0.1328 | 72.32 | -0.75% | 0.20x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 7 | STRK/USD | 0.06006 | 71.52 | -0.45% | 0.56x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 8 | LIGHTER/USD | 2.482 | 69.39 | -0.67% | 0.87x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 9 | INJ/USD | 5.287 | 67.92 | -0.02% | 0.51x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 10 | SOL/USD | 60.45 | 62.35 | -0.03% | 0.31x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.78691 | 62.30 | +0.03% | 0.62x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.050108 | 60.13 | +0.14% | 1.01x | MODERATE 55/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48420 | 96.74 | +0.22% | 3.60x | 140544 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1564.66 | 91.40 | +0.14% | 2.89x | 46087 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.003006 | 82.06 | +0.37% | 1.62x | 6793 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | WLD/USD | 0.2681 | 76.14 | +0.45% | 1.54x | 5928 | STRONG 78/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** PUMP/USD, XBT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
