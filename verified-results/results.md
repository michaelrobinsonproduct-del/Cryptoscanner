# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T03:25:41.425352+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52214725195
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9a23fe512ce3c61d8bb73c08929f8850958c97bb (atomic ledger/results publication)
**Ledger generation:** 5632 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 32.369 | 51.637 | 43.390 | +0.57% | +0.16% | 1.74x | 8.6 | 2026-12-28T03:25:37.540882+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ICNT/USD | 0.2339 | 41.862 | 34.825 | +3.50% | +1.92% | 0.74x | 42.8 | 2026-12-28T03:25:37.540882+00:00 | Not calibrated | WEAK 36/100 | EXTREME 97/100 | Do nothing | WATCH |
| 3 | DGAI/USD | 0.71488 | 32.271 | 32.108 | +0.28% | -0.00% | 1.02x | 25.8 | 2026-12-28T03:25:37.540882+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | RIVER/USD | 1.3379 | 26.085 | 30.983 | +0.52% | -0.35% | 0.69x | 10.5 | 2026-12-28T03:25:37.540882+00:00 | Not calibrated | WEAK 13/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 43.390 | 32.369 | +0.16% | 1.74x |
| 2 | ICNT/USD | 34.825 | 0.2339 | +1.92% | 0.74x |
| 3 | DGAI/USD | 32.108 | 0.71488 | -0.00% | 1.02x |
| 4 | RIVER/USD | 30.983 | 1.3379 | -0.35% | 0.69x |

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

- Persisted scans: 5632; predictions: 54315; observations: 3401023.
- Matured sampled outcomes across 1/6/24/48h: 165214; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52214725195 · **Generation:** 5632 · **Legacy run:** 52214725195
**Main quote time:** 2026-12-28T03:25:41.425352+00:00 · **Legacy report time:** 2026-12-28T03:26:06.893934+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 32.369 | 51.64 | +0.16% | 1.74x | STRONG 71/100 | HIGH 55/100 | Watch |
| 2 | ICNT/USD | 0.2339 | 41.86 | +1.92% | 0.74x | WEAK 36/100 | EXTREME 97/100 | Do nothing |
| 3 | DGAI/USD | 0.71488 | 32.27 | -0.00% | 1.02x | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | RIVER/USD | 1.3379 | 26.09 | -0.35% | 0.69x | WEAK 13/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03924 | 44.38 | +0.13% | 1.31x | 28774 | MODERATE 57/100 | HIGH 55/100 | Watch |
| 2 | VVV/USD ⭐ | 32.369 | 40.50 | +0.16% | 1.74x | 5746 | MODERATE 65/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
