# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T05:26:43.910642+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52230645528
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 736c79f654d8032fd2c4f51a0428c21d56408afb (atomic ledger/results publication)
**Ledger generation:** 5640 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 33.042 | 61.876 | 63.122 | +2.66% | +0.57% | 0.59x | 3.0 | 2026-12-28T05:26:40.438647+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10404 | 50.411 | 58.199 | +1.79% | -0.11% | 0.27x | 8.6 | 2026-12-28T05:26:40.438647+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | NIGHT/USD | 0.03942 | 49.203 | 47.901 | +0.61% | +0.13% | 1.07x | 2.5 | 2026-12-28T05:26:40.438647+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.71708 | 37.792 | 36.903 | +0.58% | +0.12% | 1.03x | 20.8 | 2026-12-28T05:26:40.438647+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | RIVER/USD | 1.3352 | 18.301 | 29.114 | +0.32% | -0.40% | 0.12x | 11.2 | 2026-12-28T05:26:40.438647+00:00 | Not calibrated | WEAK 9/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 63.122 | 33.042 | +0.57% | 0.59x |
| 2 | ALGO/USD | 58.199 | 0.10404 | -0.11% | 0.27x |
| 3 | NIGHT/USD | 47.901 | 0.03942 | +0.13% | 1.07x |
| 4 | DGAI/USD | 36.903 | 0.71708 | +0.12% | 1.03x |
| 5 | RIVER/USD | 29.114 | 1.3352 | -0.40% | 0.12x |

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

- Persisted scans: 5640; predictions: 54346; observations: 3405855.
- Matured sampled outcomes across 1/6/24/48h: 165412; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52230645528 · **Generation:** 5640 · **Legacy run:** 52230645528
**Main quote time:** 2026-12-28T05:26:43.910642+00:00 · **Legacy report time:** 2026-12-28T05:27:17.583980+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 33.042 | 61.88 | +0.57% | 0.59x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.10404 | 50.41 | -0.11% | 0.27x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | NIGHT/USD ⭐ | 0.03942 | 49.20 | +0.13% | 1.07x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.71708 | 37.79 | +0.12% | 1.03x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 5 | RIVER/USD | 1.3352 | 18.30 | -0.40% | 0.12x | WEAK 9/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03939 | 47.92 | +0.13% | 1.07x | 28725 | MODERATE 59/100 | HIGH 62/100 | Watch |
| 2 | ADA/USD | 0.123864 | 40.12 | +0.25% | 1.05x | 6985 | MODERATE 55/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.7171 | 37.45 | +0.12% | 1.03x | 41578 | MODERATE 49/100 | HIGH 68/100 | Watch |

**Same-run overlap:** NIGHT/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
