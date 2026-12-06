# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T04:30:46.216132+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47608064012
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** dc5dd8c61a422d1af944ec7a5e374bf89453bea5 (atomic ledger/results publication)
**Ledger generation:** 3199 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1398.08 | 90.375 | 90.785 | +5.29% | +0.63% | 0.64x | 2.4 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.47 | 86.512 | 86.031 | +4.67% | +0.94% | 0.58x | 3.3 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XMR/USD | 258.15 | 81.510 | 80.963 | +4.29% | +0.35% | 0.88x | 8.1 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 58.96 | 80.287 | 83.984 | +4.26% | +0.24% | 0.51x | 1.7 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | BNB/USD | 440.84 | 78.902 | 77.062 | +3.79% | +0.50% | 0.93x | 2.3 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 44335.4 | 74.295 | 76.261 | +3.04% | +0.60% | 0.50x | 0.0 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DRV/USD | 0.34844 | 68.483 | 74.958 | +5.72% | +0.23% | 0.24x | 6.0 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEAQ/USD | 0.02036 | 67.440 | 68.503 | +7.90% | +1.30% | 0.25x | 14.7 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | MODERATE 59/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | KAS/USD | 0.02295 | 65.444 | 55.452 | +2.23% | +0.22% | 1.89x | 4.4 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0453807 | 64.205 | 67.094 | +2.00% | +0.09% | 0.66x | 3.8 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 147.6995 | 63.763 | 70.184 | +2.48% | +0.29% | 0.21x | 4.3 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LTC/USD | 32.94 | 62.290 | 68.679 | +2.17% | +0.00% | 0.36x | 3.0 | 2026-12-06T04:30:37.852244+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 90.785 | 1398.08 | +0.63% | 0.64x |
| 2 | HYPE/USD | 86.031 | 61.47 | +0.94% | 0.58x |
| 3 | SOL/USD | 83.984 | 58.96 | +0.24% | 0.51x |
| 4 | XMR/USD | 80.963 | 258.15 | +0.35% | 0.88x |
| 5 | BNB/USD | 77.062 | 440.84 | +0.50% | 0.93x |
| 6 | XBT/USD | 76.261 | 44335.4 | +0.60% | 0.50x |
| 7 | DRV/USD | 74.958 | 0.34844 | +0.23% | 0.24x |
| 8 | TAO/USD | 70.184 | 147.6995 | +0.29% | 0.21x |
| 9 | LTC/USD | 68.679 | 32.94 | +0.00% | 0.36x |
| 10 | PEAQ/USD | 68.503 | 0.02036 | +1.30% | 0.25x |
| 11 | XDG/USD | 67.094 | 0.0453807 | +0.09% | 0.66x |
| 12 | KAS/USD | 55.452 | 0.02295 | +0.22% | 1.89x |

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

- Persisted scans: 3199; predictions: 29349; observations: 1940139.
- Matured sampled outcomes across 1/6/24/48h: 82080; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 480 (sampled only; not a success-rate estimate).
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

**Writer:** 47608064012 · **Generation:** 3199 · **Legacy run:** 47608064012
**Main quote time:** 2026-12-06T04:30:46.216132+00:00 · **Legacy report time:** 2026-12-06T04:31:15.298649+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1398.08 | 90.38 | +0.63% | 0.64x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | HYPE/USD | 61.47 | 86.51 | +0.94% | 0.58x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 3 | XMR/USD | 258.15 | 81.51 | +0.35% | 0.88x | STRONG 71/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 58.96 | 80.29 | +0.24% | 0.51x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 5 | BNB/USD | 440.84 | 78.90 | +0.50% | 0.93x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 44335.4 | 74.30 | +0.60% | 0.50x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 7 | DRV/USD | 0.34844 | 68.48 | +0.23% | 0.24x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEAQ/USD | 0.02036 | 67.44 | +1.30% | 0.25x | MODERATE 59/100 | EXTREME 88/100 | Do nothing |
| 9 | KAS/USD | 0.02295 | 65.44 | +0.22% | 1.89x | STRONG 78/100 | HIGH 55/100 | Watch |
| 10 | XDG/USD | 0.0453807 | 64.21 | +0.09% | 0.66x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 147.6995 | 63.76 | +0.29% | 0.21x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | LTC/USD | 32.94 | 62.29 | +0.00% | 0.36x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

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
