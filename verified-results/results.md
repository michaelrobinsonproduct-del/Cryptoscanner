# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T10:56:08.584660+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52097329147
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 898b9ad540e20b01f3c99fab86bd2a6ee5d9ff51 (atomic ledger/results publication)
**Ledger generation:** 5565 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1591.68 | 75.509 | 60.983 | +0.86% | -0.09% | 2.84x | 0.1 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 60.3 | 71.236 | 58.610 | +0.63% | -0.10% | 2.31x | 1.7 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 49742.5 | 61.643 | 61.300 | +0.90% | -0.02% | 1.05x | 0.0 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 4 | STRK/USD | 0.0635 | 52.318 | 62.011 | +4.08% | -0.30% | 0.18x | 9.5 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | TRX/USD | 0.287156 | 51.216 | 36.093 | +0.51% | +0.02% | 4.32x | 1.3 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 6 | LTC/USD | 42.5 | 50.660 | 48.321 | +0.76% | +0.07% | 1.20x | 2.4 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03913 | 46.603 | 52.537 | +2.06% | +0.18% | 0.32x | 2.6 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.10859 | 46.438 | 53.180 | +2.29% | +0.34% | 0.15x | 6.5 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | UNI/USD | 4.6425 | 45.104 | 53.370 | +2.17% | +0.09% | 0.13x | 5.8 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XLM/USD | 0.115981 | 44.395 | 43.184 | +0.42% | -0.05% | 1.15x | 0.7 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.86872 | 40.455 | 40.362 | +0.67% | -0.04% | 1.03x | 1.9 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5749 | 38.980 | 46.237 | +0.82% | -0.07% | 0.31x | 3.5 | 2026-12-27T10:56:01.247712+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 62.011 | 0.0635 | -0.30% | 0.18x |
| 2 | XBT/USD | 61.300 | 49742.5 | -0.02% | 1.05x |
| 3 | ETH/USD | 60.983 | 1591.68 | -0.09% | 2.84x |
| 4 | SOL/USD | 58.610 | 60.3 | -0.10% | 2.31x |
| 5 | UNI/USD | 53.370 | 4.6425 | +0.09% | 0.13x |
| 6 | ALGO/USD | 53.180 | 0.10859 | +0.34% | 0.15x |
| 7 | NIGHT/USD | 52.537 | 0.03913 | +0.18% | 0.32x |
| 8 | LTC/USD | 48.321 | 42.5 | +0.07% | 1.20x |
| 9 | SUI/USD | 46.237 | 0.5749 | -0.07% | 0.31x |
| 10 | XLM/USD | 43.184 | 0.115981 | -0.05% | 1.15x |
| 11 | LINK/USD | 40.362 | 7.86872 | -0.04% | 1.03x |
| 12 | TRX/USD | 36.093 | 0.287156 | +0.02% | 4.32x |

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

- Persisted scans: 5565; predictions: 53656; observations: 3360555.
- Matured sampled outcomes across 1/6/24/48h: 162612; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52097329147 · **Generation:** 5565 · **Legacy run:** 52097329147
**Main quote time:** 2026-12-27T10:56:08.584660+00:00 · **Legacy report time:** 2026-12-27T10:56:34.597373+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1591.68 | 75.51 | -0.09% | 2.84x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 60.3 | 71.24 | -0.10% | 2.31x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 49742.5 | 61.64 | -0.02% | 1.05x | WEAK 41/100 | HIGH 68/100 | Watch |
| 4 | STRK/USD | 0.0635 | 52.32 | -0.30% | 0.18x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | TRX/USD | 0.287156 | 51.22 | +0.02% | 4.32x | STRONG 71/100 | HIGH 60/100 | Watch |
| 6 | LTC/USD ⭐ | 42.5 | 50.66 | +0.07% | 1.20x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 7 | NIGHT/USD | 0.03913 | 46.60 | +0.18% | 0.32x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 8 | ALGO/USD | 0.10859 | 46.44 | +0.34% | 0.15x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | UNI/USD | 4.6425 | 45.10 | +0.09% | 0.13x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 10 | XLM/USD | 0.115981 | 44.39 | -0.05% | 1.15x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 11 | LINK/USD | 7.86872 | 40.45 | -0.04% | 1.03x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | SUI/USD | 0.5749 | 38.98 | -0.07% | 0.31x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.49 | 45.92 | +0.07% | 1.20x | 8920 | MODERATE 58/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
