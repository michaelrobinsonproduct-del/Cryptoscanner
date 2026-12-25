# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T01:26:11.774871+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51700731946
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1224e32a0a3f13d99a7f5350097ce62752ddfb22 (atomic ledger/results publication)
**Ledger generation:** 5330 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1314 | 70.550 | 54.403 | +0.46% | +0.23% | 2.73x | 7.6 | 2026-12-25T01:26:04.027251+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03661 | 68.627 | 52.671 | +0.83% | +0.19% | 3.41x | 2.7 | 2026-12-25T01:26:04.027251+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XBT/USD | 49389 | 66.255 | 57.922 | +0.42% | -0.16% | 1.91x | 0.0 | 2026-12-25T01:26:04.027251+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 61.38 | 58.517 | 56.359 | +0.31% | -0.20% | 1.31x | 1.6 | 2026-12-25T01:26:04.027251+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ANTS/USD | 0.5167 | 55.768 | 58.408 | +4.03% | +0.29% | 0.59x | 5.8 | 2026-12-25T01:26:04.027251+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | UNI/USD | 4.4734 | 47.194 | 39.642 | +0.54% | -0.35% | 1.93x | 6.5 | 2026-12-25T01:26:04.027251+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 7 | QNT/USD | 119.58 | 36.493 | 41.482 | +0.36% | -0.40% | 0.70x | 9.2 | 2026-12-25T01:26:04.027251+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | DGAI/USD | 0.66449 | 28.879 | 31.271 | +0.95% | -0.27% | 0.90x | 35.0 | 2026-12-25T01:26:04.027251+00:00 | Not calibrated | WEAK 9/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ANTS/USD | 58.408 | 0.5167 | +0.29% | 0.59x |
| 2 | XBT/USD | 57.922 | 49389 | -0.16% | 1.91x |
| 3 | SOL/USD | 56.359 | 61.38 | -0.20% | 1.31x |
| 4 | ENA/USD | 54.403 | 0.1314 | +0.23% | 2.73x |
| 5 | NIGHT/USD | 52.671 | 0.03661 | +0.19% | 3.41x |
| 6 | QNT/USD | 41.482 | 119.58 | -0.40% | 0.70x |
| 7 | UNI/USD | 39.642 | 4.4734 | -0.35% | 1.93x |
| 8 | DGAI/USD | 31.271 | 0.66449 | -0.27% | 0.90x |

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

- Persisted scans: 5330; predictions: 51670; observations: 3218800.
- Matured sampled outcomes across 1/6/24/48h: 153585; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51700731946 · **Generation:** 5330 · **Legacy run:** 51700731946
**Main quote time:** 2026-12-25T01:26:11.774871+00:00 · **Legacy report time:** 2026-12-25T01:26:41.970638+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1314 | 70.55 | +0.23% | 2.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03661 | 68.63 | +0.19% | 3.41x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD | 49389 | 66.25 | -0.16% | 1.91x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 61.38 | 58.52 | -0.20% | 1.31x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 5 | ANTS/USD | 0.5167 | 55.77 | +0.29% | 0.59x | MODERATE 58/100 | VERY_HIGH 75/100 | Watch |
| 6 | UNI/USD | 4.4734 | 47.19 | -0.35% | 1.93x | WEAK 44/100 | HIGH 61/100 | Watch |
| 7 | QNT/USD | 119.58 | 36.49 | -0.40% | 0.70x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | DGAI/USD | 0.66449 | 28.88 | -0.27% | 0.90x | WEAK 9/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03667 | 57.53 | +0.19% | 3.41x | 18852 | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1314 | 50.11 | +0.23% | 2.73x | 7065 | STRONG 85/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ENA/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
