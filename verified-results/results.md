# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T14:38:05.843278+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48567404735
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 22d7ca5b8b6389bc40eb2dd2241c2aefa200f740 (atomic ledger/results publication)
**Ledger generation:** 3688 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BLESS/USD | 0.017595 | 93.716 | 79.025 | +7.10% | +3.70% | 0.62x | 16.5 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | STRONG 72/100 | EXTREME 86/100 | Do nothing | WATCH |
| 2 | VVV/USD | 26.147 | 87.917 | 87.373 | +5.20% | +0.40% | 0.86x | 8.0 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 3 | CAP/USD | 0.103983 | 85.457 | 77.419 | +11.65% | +2.13% | 0.74x | 26.8 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | APE/USD | 0.05298 | 83.739 | 65.284 | +8.92% | +1.95% | 1.87x | 22.7 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | FET/USD | 0.0926 | 79.806 | 78.251 | +6.56% | +1.31% | 0.50x | 21.6 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | AAVE/USD | 94.61 | 72.793 | 62.980 | +2.10% | +0.63% | 1.67x | 5.3 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SUSHI/USD | 0.1316 | 51.312 | 54.159 | +4.78% | -0.15% | 0.79x | 22.8 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | WEAK 21/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | MORPHO/USD | 1.31282 | 47.617 | 45.343 | +2.35% | +0.47% | 0.99x | 6.2 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 9 | GRASS/USD | 0.2897 | 42.882 | 42.264 | +2.30% | +1.51% | 0.31x | 13.9 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | FIGHT/USD | 0.03019 | 41.688 | 58.331 | +9.07% | -2.14% | 0.40x | 42.9 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | WEAK 11/100 | EXTREME 100/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4507 | 41.230 | 28.767 | +0.84% | -0.51% | 7.56x | 19.4 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5411 | 40.095 | 47.593 | +0.48% | -0.02% | 0.26x | 1.9 | 2026-12-10T14:37:57.650688+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 87.373 | 26.147 | +0.40% | 0.86x |
| 2 | BLESS/USD | 79.025 | 0.017595 | +3.70% | 0.62x |
| 3 | FET/USD | 78.251 | 0.0926 | +1.31% | 0.50x |
| 4 | CAP/USD | 77.419 | 0.103983 | +2.13% | 0.74x |
| 5 | APE/USD | 65.284 | 0.05298 | +1.95% | 1.87x |
| 6 | AAVE/USD | 62.980 | 94.61 | +0.63% | 1.67x |
| 7 | FIGHT/USD | 58.331 | 0.03019 | -2.14% | 0.40x |
| 8 | SUSHI/USD | 54.159 | 0.1316 | -0.15% | 0.79x |
| 9 | DOT/USD | 47.593 | 0.5411 | -0.02% | 0.26x |
| 10 | MORPHO/USD | 45.343 | 1.31282 | +0.47% | 0.99x |
| 11 | GRASS/USD | 42.264 | 0.2897 | +1.51% | 0.31x |
| 12 | PEARL/USD | 28.767 | 1.4507 | -0.51% | 7.56x |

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

- Persisted scans: 3688; predictions: 34642; observations: 2233650.
- Matured sampled outcomes across 1/6/24/48h: 97708; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48567404735 · **Generation:** 3688 · **Legacy run:** 48567404735
**Main quote time:** 2026-12-10T14:38:05.843278+00:00 · **Legacy report time:** 2026-12-10T14:38:42.472876+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BLESS/USD | 0.017595 | 93.72 | +3.70% | 0.62x | STRONG 72/100 | EXTREME 86/100 | Do nothing |
| 2 | VVV/USD | 26.147 | 87.92 | +0.40% | 0.86x | STRONG 74/100 | HIGH 62/100 | Watch |
| 3 | CAP/USD | 0.103983 | 85.46 | +2.13% | 0.74x | MODERATE 63/100 | VERY_HIGH 82/100 | Watch |
| 4 | APE/USD ⭐ | 0.05298 | 83.74 | +1.95% | 1.87x | STRONG 87/100 | VERY_HIGH 79/100 | Watch |
| 5 | FET/USD | 0.0926 | 79.81 | +1.31% | 0.50x | MODERATE 60/100 | VERY_HIGH 82/100 | Watch |
| 6 | AAVE/USD ⭐ | 94.61 | 72.79 | +0.63% | 1.67x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | SUSHI/USD | 0.1316 | 51.31 | -0.15% | 0.79x | WEAK 21/100 | EXTREME 85/100 | Do nothing |
| 8 | MORPHO/USD | 1.31282 | 47.62 | +0.47% | 0.99x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 9 | GRASS/USD | 0.2897 | 42.88 | +1.51% | 0.31x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 10 | FIGHT/USD | 0.03019 | 41.69 | -2.14% | 0.40x | WEAK 11/100 | EXTREME 100/100 | Do nothing |
| 11 | PEARL/USD | 1.4507 | 41.23 | -0.51% | 7.56x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 12 | DOT/USD | 0.5411 | 40.09 | -0.02% | 0.26x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05259 | 80.32 | +1.95% | 1.87x | 5514 | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 2 | AAVE/USD ⭐ | 94.61 | 68.78 | +0.63% | 1.67x | 7217 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** APE/USD, AAVE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
