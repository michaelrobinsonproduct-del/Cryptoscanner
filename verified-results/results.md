# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T17:40:38.191551+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47388469227
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 08d06a2c2f219abbea368a490f3ca10d9990fcc0 (atomic ledger/results publication)
**Ledger generation:** 3026 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 600; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02584 | 71.139 | 79.029 | +7.67% | -0.27% | 0.35x | 15.5 | 2026-12-04T17:40:35.295359+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09567 | 53.565 | 62.436 | +1.81% | -0.29% | 0.26x | 10.5 | 2026-12-04T17:40:35.295359+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | PAXG/USD | 3735.62 | 53.439 | 52.517 | +0.73% | -0.32% | 1.25x | 1.8 | 2026-12-04T17:40:35.295359+00:00 | Not calibrated | WEAK 37/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 2.7964 | 53.390 | 62.818 | +9.06% | -0.68% | 0.39x | 30.8 | 2026-12-04T17:40:35.295359+00:00 | Not calibrated | WEAK 22/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | ARB/USD | 0.1209 | 48.671 | 42.341 | +0.75% | -0.66% | 1.96x | 8.3 | 2026-12-04T17:40:35.295359+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XAUT/USD | 3738.6 | 47.259 | 50.076 | +0.85% | -0.30% | 0.87x | 0.3 | 2026-12-04T17:40:35.295359+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | MEGA/USD | 0.03747 | 31.666 | 36.603 | +1.74% | -0.48% | 0.75x | 13.3 | 2026-12-04T17:40:35.295359+00:00 | Not calibrated | WEAK 16/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | STABLE/USD | 0.02211 | 30.578 | 35.826 | +2.12% | -0.54% | 0.75x | 22.7 | 2026-12-04T17:40:35.295359+00:00 | Not calibrated | WEAK 10/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 79.029 | 0.02584 | -0.27% | 0.35x |
| 2 | PIEVERSE/USD | 62.818 | 2.7964 | -0.68% | 0.39x |
| 3 | ALGO/USD | 62.436 | 0.09567 | -0.29% | 0.26x |
| 4 | PAXG/USD | 52.517 | 3735.62 | -0.32% | 1.25x |
| 5 | XAUT/USD | 50.076 | 3738.6 | -0.30% | 0.87x |
| 6 | ARB/USD | 42.341 | 0.1209 | -0.66% | 1.96x |
| 7 | MEGA/USD | 36.603 | 0.03747 | -0.48% | 0.75x |
| 8 | STABLE/USD | 35.826 | 0.02211 | -0.54% | 0.75x |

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

- Persisted scans: 3026; predictions: 27547; observations: 1835357.
- Matured sampled outcomes across 1/6/24/48h: 75908; gap abstentions: 30246. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47388469227 · **Generation:** 3026 · **Legacy run:** 47388469227
**Main quote time:** 2026-12-04T17:40:38.191551+00:00 · **Legacy report time:** 2026-12-04T17:41:04.137870+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02584 | 71.14 | -0.27% | 0.35x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 2 | ALGO/USD | 0.09567 | 53.56 | -0.29% | 0.26x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | PAXG/USD | 3735.62 | 53.44 | -0.32% | 1.25x | WEAK 37/100 | HIGH 61/100 | Watch |
| 4 | PIEVERSE/USD | 2.7964 | 53.39 | -0.68% | 0.39x | WEAK 22/100 | EXTREME 93/100 | Do nothing |
| 5 | ARB/USD | 0.1209 | 48.67 | -0.66% | 1.96x | WEAK 44/100 | HIGH 61/100 | Watch |
| 6 | XAUT/USD | 3738.6 | 47.26 | -0.30% | 0.87x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 7 | MEGA/USD | 0.03747 | 31.67 | -0.48% | 0.75x | WEAK 16/100 | EXTREME 94/100 | Do nothing |
| 8 | STABLE/USD | 0.02211 | 30.58 | -0.54% | 0.75x | WEAK 10/100 | EXTREME 93/100 | Do nothing |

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
