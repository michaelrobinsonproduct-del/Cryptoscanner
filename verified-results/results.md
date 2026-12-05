# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T02:41:51.659051+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47468352947
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 77ef971213434b3f4aad77b3fd0ee78ccbcc19e2 (atomic ledger/results publication)
**Ledger generation:** 3072 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 7.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.0346 | 98.408 | 88.419 | +7.82% | -1.00% | 3.87x | 23.2 | 2026-12-05T02:41:49.335525+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | UAI/USD | 0.0257 | 61.393 | 54.256 | +7.17% | -1.57% | 17.89x | 43.0 | 2026-12-05T02:41:49.335525+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 99/100 | Do nothing | WATCH |
| 3 | VELO/USD | 0.001955 | 43.202 | 60.395 | +4.55% | -2.45% | 0.50x | 5.1 | 2026-12-05T02:41:49.335525+00:00 | Not calibrated | WEAK 27/100 | EXTREME 92/100 | Do nothing | WATCH |
| 4 | CT/USD | 0.1246 | 26.140 | 22.103 | +0.40% | -2.19% | 2.60x | 24.2 | 2026-12-05T02:41:49.335525+00:00 | Not calibrated | WEAK 33/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.04013 | 19.648 | 27.701 | +0.33% | -1.18% | 0.79x | 17.5 | 2026-12-05T02:41:49.335525+00:00 | Not calibrated | WEAK 10/100 | VERY_HIGH 83/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 88.419 | 0.0346 | -1.00% | 3.87x |
| 2 | VELO/USD | 60.395 | 0.001955 | -2.45% | 0.50x |
| 3 | UAI/USD | 54.256 | 0.0257 | -1.57% | 17.89x |
| 4 | SKY/USD | 27.701 | 0.04013 | -1.18% | 0.79x |
| 5 | CT/USD | 22.103 | 0.1246 | -2.19% | 2.60x |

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

- Persisted scans: 3072; predictions: 27872; observations: 1863096.
- Matured sampled outcomes across 1/6/24/48h: 77181; gap abstentions: 30809. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47468352947 · **Generation:** 3072 · **Legacy run:** 47468352947
**Main quote time:** 2026-12-05T02:41:51.659051+00:00 · **Legacy report time:** 2026-12-05T02:42:20.199066+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.0346 | 98.41 | -1.00% | 3.87x | MODERATE 69/100 | VERY_HIGH 77/100 | Watch |
| 2 | UAI/USD | 0.0257 | 61.39 | -1.57% | 17.89x | MODERATE 46/100 | EXTREME 99/100 | Do nothing |
| 3 | VELO/USD | 0.001955 | 43.20 | -2.45% | 0.50x | WEAK 27/100 | EXTREME 92/100 | Do nothing |
| 4 | CT/USD | 0.1246 | 26.14 | -2.19% | 2.60x | WEAK 33/100 | EXTREME 89/100 | Do nothing |
| 5 | SKY/USD | 0.04013 | 19.65 | -1.18% | 0.79x | WEAK 10/100 | VERY_HIGH 83/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
