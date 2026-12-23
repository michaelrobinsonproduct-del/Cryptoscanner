# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T20:13:13.406050+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51426216121
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f62be298b248ee82551ab1c53b62a102d2f894bf (atomic ledger/results publication)
**Ledger generation:** 5190 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.36 | 107.589 | 88.820 | +6.08% | +1.26% | 2.25x | 13.7 | 2026-12-23T20:13:05.264051+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.002813 | 96.893 | 81.537 | +7.08% | +0.07% | 7.42x | 10.7 | 2026-12-23T20:13:05.264051+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1278 | 88.740 | 76.081 | +5.10% | -0.47% | 4.46x | 15.7 | 2026-12-23T20:13:05.264051+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.16232 | 71.714 | 62.079 | +3.51% | +0.40% | 1.76x | 9.2 | 2026-12-23T20:13:05.264051+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | VIRTUAL/USD | 0.3054 | 59.928 | 50.045 | +3.28% | +0.16% | 1.91x | 9.8 | 2026-12-23T20:13:05.264051+00:00 | Not calibrated | MODERATE 65/100 | HIGH 60/100 | Watch | WATCH |
| 6 | XTEN/USD | 0.1699 | 53.974 | 37.202 | +1.74% | +0.35% | 8.96x | 11.8 | 2026-12-23T20:13:05.264051+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | WLD/USD | 0.2538 | 50.074 | 46.223 | +1.89% | +0.00% | 1.39x | 7.9 | 2026-12-23T20:13:05.264051+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 8 | HYPE/USD | 68.67 | 49.982 | 55.063 | +0.32% | +0.03% | 0.48x | 4.4 | 2026-12-23T20:13:05.264051+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | KAS/USD | 0.02289 | 44.319 | 44.336 | +2.69% | +0.13% | 0.93x | 17.5 | 2026-12-23T20:13:05.264051+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | CT/USD | 0.1551 | 34.249 | 40.388 | +3.12% | +0.45% | 0.16x | 25.9 | 2026-12-23T20:13:05.264051+00:00 | Not calibrated | WEAK 37/100 | EXTREME 94/100 | Do nothing | WATCH |
| 11 | PLUME/USD | 0.008 | 28.965 | 35.458 | +2.43% | +0.12% | 0.29x | 25.0 | 2026-12-23T20:13:05.264051+00:00 | Not calibrated | WEAK 24/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 88.820 | 31.36 | +1.26% | 2.25x |
| 2 | PUMP/USD | 81.537 | 0.002813 | +0.07% | 7.42x |
| 3 | ENA/USD | 76.081 | 0.1278 | -0.47% | 4.46x |
| 4 | ONDO/USD | 62.079 | 0.16232 | +0.40% | 1.76x |
| 5 | HYPE/USD | 55.063 | 68.67 | +0.03% | 0.48x |
| 6 | VIRTUAL/USD | 50.045 | 0.3054 | +0.16% | 1.91x |
| 7 | WLD/USD | 46.223 | 0.2538 | +0.00% | 1.39x |
| 8 | KAS/USD | 44.336 | 0.02289 | +0.13% | 0.93x |
| 9 | CT/USD | 40.388 | 0.1551 | +0.45% | 0.16x |
| 10 | XTEN/USD | 37.202 | 0.1699 | +0.35% | 8.96x |
| 11 | PLUME/USD | 35.458 | 0.008 | +0.12% | 0.29x |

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

- Persisted scans: 5190; predictions: 50141; observations: 3134442.
- Matured sampled outcomes across 1/6/24/48h: 147885; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1072 (sampled only; not a success-rate estimate).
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

**Writer:** 51426216121 · **Generation:** 5190 · **Legacy run:** 51426216121
**Main quote time:** 2026-12-23T20:13:13.406050+00:00 · **Legacy report time:** 2026-12-23T20:13:57.407845+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.36 | 107.59 | +1.26% | 2.25x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002813 | 96.89 | +0.07% | 7.42x | STRONG 98/100 | HIGH 61/100 | Watch |
| 3 | ENA/USD | 0.1278 | 88.74 | -0.47% | 4.46x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 4 | ONDO/USD ⭐ | 0.16232 | 71.71 | +0.40% | 1.76x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | VIRTUAL/USD ⭐ | 0.3054 | 59.93 | +0.16% | 1.91x | STRONG 75/100 | HIGH 60/100 | Watch |
| 6 | XTEN/USD | 0.1699 | 53.97 | +0.35% | 8.96x | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 7 | WLD/USD | 0.2538 | 50.07 | +0.00% | 1.39x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD | 68.67 | 49.98 | +0.03% | 0.48x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 9 | KAS/USD | 0.02289 | 44.32 | +0.13% | 0.93x | WEAK 37/100 | VERY_HIGH 73/100 | Watch |
| 10 | CT/USD | 0.1551 | 34.25 | +0.45% | 0.16x | WEAK 37/100 | EXTREME 94/100 | Do nothing |
| 11 | PLUME/USD | 0.008 | 28.96 | +0.12% | 0.29x | WEAK 24/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.36 | 92.62 | +1.26% | 2.25x | 9462 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.002812 | 86.11 | +0.07% | 7.42x | 6073 | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | ONDO/USD ⭐ | 0.16252 | 77.16 | +0.40% | 1.76x | 10835 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 4 | VIRTUAL/USD ⭐ | 0.3054 | 54.44 | +0.16% | 1.91x | 1172 | MODERATE 67/100 | HIGH 66/100 | Watch |

**Same-run overlap:** VVV/USD, PUMP/USD, ONDO/USD, VIRTUAL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
