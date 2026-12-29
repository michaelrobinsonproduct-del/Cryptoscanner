# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T00:27:31.184366+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52416571103
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d1c8ac095d4715c12a647c4d6e67a4ca62805d8d (atomic ledger/results publication)
**Ledger generation:** 5730 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 36.924 | 64.091 | 53.136 | +0.57% | +0.73% | 1.73x | 11.7 | 2026-12-29T00:27:28.506917+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.05488 | 43.503 | 35.250 | +0.70% | +0.77% | 1.44x | 20.1 | 2026-12-29T00:27:28.506917+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10709 | 36.019 | 41.042 | +0.45% | +0.58% | 0.21x | 6.5 | 2026-12-29T00:27:28.506917+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.72316 | 34.283 | 32.293 | +0.70% | +0.23% | 1.08x | 32.5 | 2026-12-29T00:27:28.506917+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | DRV/USD | 0.32878 | 21.474 | 19.603 | +0.25% | +0.09% | 1.14x | 25.9 | 2026-12-29T00:27:28.506917+00:00 | Not calibrated | WEAK 26/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 53.136 | 36.924 | +0.73% | 1.73x |
| 2 | ALGO/USD | 41.042 | 0.10709 | +0.58% | 0.21x |
| 3 | STRK/USD | 35.250 | 0.05488 | +0.77% | 1.44x |
| 4 | DGAI/USD | 32.293 | 0.72316 | +0.23% | 1.08x |
| 5 | DRV/USD | 19.603 | 0.32878 | +0.09% | 1.14x |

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

- Persisted scans: 5730; predictions: 54904; observations: 3460272.
- Matured sampled outcomes across 1/6/24/48h: 167584; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52416571103 · **Generation:** 5730 · **Legacy run:** 52416571103
**Main quote time:** 2026-12-29T00:27:31.184366+00:00 · **Legacy report time:** 2026-12-29T00:28:03.563986+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 36.924 | 64.09 | +0.73% | 1.73x | STRONG 82/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.05488 | 43.50 | +0.77% | 1.44x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 3 | ALGO/USD | 0.10709 | 36.02 | +0.58% | 0.21x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.72316 | 34.28 | +0.23% | 1.08x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 5 | DRV/USD ⭐ | 0.32878 | 21.47 | +0.09% | 1.14x | WEAK 36/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 36.924 | 48.91 | +0.73% | 1.73x | 13632 | STRONG 74/100 | HIGH 61/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.72329 | 39.85 | +0.23% | 1.08x | 42263 | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 3 | STRK/USD ⭐ | 0.05483 | 39.59 | +0.77% | 1.44x | 7496 | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | DRV/USD ⭐ | 0.32878 | 8.05 | +0.09% | 1.14x | 447 | WEAK 29/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** VVV/USD, STRK/USD, DGAI/USD, DRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
