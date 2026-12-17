# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T01:21:07.240479+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49948814720
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b0f6bec2ebd91154b2e869fac415d6b07529f402 (atomic ledger/results publication)
**Ledger generation:** 4443 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.91 | 72.142 | 69.323 | +2.16% | -0.12% | 1.34x | 1.5 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03331 | 71.529 | 61.078 | +2.46% | -0.03% | 2.06x | 3.0 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | GEN/USD | 0.02996 | 62.071 | 82.772 | +7.58% | -2.83% | 0.34x | 10.0 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | WEAK 31/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | XBT/USD | 44488 | 61.813 | 63.060 | +1.15% | -0.28% | 1.02x | 0.0 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 5 | VVV/USD | 25.062 | 60.932 | 55.882 | +1.37% | -0.60% | 1.80x | 8.8 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1376.14 | 60.415 | 63.891 | +1.28% | -0.03% | 0.67x | 0.1 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XMR/USD | 347.36 | 58.544 | 58.647 | +1.10% | +0.17% | 0.90x | 8.1 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 54.45 | 51.502 | 57.960 | +0.55% | -0.33% | 0.52x | 1.8 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TAO/USD | 151.7463 | 51.436 | 55.250 | +0.35% | -0.10% | 0.67x | 4.4 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5298 | 49.296 | 49.504 | +0.55% | +0.13% | 0.91x | 3.8 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XRP/USD | 0.73474 | 48.847 | 56.716 | +0.27% | -0.30% | 0.36x | 0.4 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.702e-06 | 48.793 | 58.901 | +1.90% | -0.38% | 0.18x | 5.4 | 2026-12-17T01:21:01.162339+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GEN/USD | 82.772 | 0.02996 | -2.83% | 0.34x |
| 2 | HYPE/USD | 69.323 | 64.91 | -0.12% | 1.34x |
| 3 | ETH/USD | 63.891 | 1376.14 | -0.03% | 0.67x |
| 4 | XBT/USD | 63.060 | 44488 | -0.28% | 1.02x |
| 5 | NIGHT/USD | 61.078 | 0.03331 | -0.03% | 2.06x |
| 6 | PEPE/USD | 58.901 | 3.702e-06 | -0.38% | 0.18x |
| 7 | XMR/USD | 58.647 | 347.36 | +0.17% | 0.90x |
| 8 | SOL/USD | 57.960 | 54.45 | -0.33% | 0.52x |
| 9 | XRP/USD | 56.716 | 0.73474 | -0.30% | 0.36x |
| 10 | VVV/USD | 55.882 | 25.062 | -0.60% | 1.80x |
| 11 | TAO/USD | 55.250 | 151.7463 | -0.10% | 0.67x |
| 12 | SUI/USD | 49.504 | 0.5298 | +0.13% | 0.91x |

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

- Persisted scans: 4443; predictions: 43188; observations: 2685896.
- Matured sampled outcomes across 1/6/24/48h: 127165; gap abstentions: 40517. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49948814720 · **Generation:** 4443 · **Legacy run:** 49948814720
**Main quote time:** 2026-12-17T01:21:07.240479+00:00 · **Legacy report time:** 2026-12-17T01:21:43.902874+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 64.91 | 72.14 | -0.12% | 1.34x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.03331 | 71.53 | -0.03% | 2.06x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | GEN/USD | 0.02996 | 62.07 | -2.83% | 0.34x | WEAK 31/100 | EXTREME 86/100 | Do nothing |
| 4 | XBT/USD | 44488 | 61.81 | -0.28% | 1.02x | WEAK 41/100 | HIGH 68/100 | Watch |
| 5 | VVV/USD | 25.062 | 60.93 | -0.60% | 1.80x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1376.14 | 60.42 | -0.03% | 0.67x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 7 | XMR/USD | 347.36 | 58.54 | +0.17% | 0.90x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 54.45 | 51.50 | -0.33% | 0.52x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TAO/USD | 151.7463 | 51.44 | -0.10% | 0.67x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SUI/USD | 0.5298 | 49.30 | +0.13% | 0.91x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 11 | XRP/USD | 0.73474 | 48.85 | -0.30% | 0.36x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PEPE/USD | 3.702e-06 | 48.79 | -0.38% | 0.18x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZBCN/USD | 0.001419 | 53.25 | +1.28% | 1.46x | 8569 | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
