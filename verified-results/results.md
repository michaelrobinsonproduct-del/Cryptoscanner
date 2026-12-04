# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T14:30:10.018516+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47353616421
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2f733219b75c60dbd985c2b286b84d4c9e34eee5 (atomic ledger/results publication)
**Ledger generation:** 3009 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 596; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02639 | 89.442 | 81.512 | +9.96% | +0.00% | 1.79x | 11.4 | 2026-12-04T14:30:04.258147+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10182 | 89.272 | 94.587 | +8.35% | +0.02% | 0.46x | 10.8 | 2026-12-04T14:30:04.258147+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | STRK/USD | 0.0355 | 70.054 | 70.750 | +3.86% | -0.08% | 0.97x | 22.6 | 2026-12-04T14:30:04.258147+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | PIEVERSE/USD | 2.7081 | 58.451 | 57.047 | +5.62% | +1.66% | 0.31x | 31.2 | 2026-12-04T14:30:04.258147+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | ASTER/USD | 0.4053 | 53.691 | 32.395 | +0.86% | +1.26% | 2.74x | 23.3 | 2026-12-04T14:30:04.258147+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 6 | FLR/USD | 0.00444 | 47.938 | 32.599 | +0.34% | +0.07% | 3.22x | 6.8 | 2026-12-04T14:30:04.258147+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 7 | S/USD | 0.02832 | 43.895 | 47.240 | +3.62% | -0.11% | 0.72x | 17.7 | 2026-12-04T14:30:04.258147+00:00 | Not calibrated | WEAK 22/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | DCR/USD | 9.851 | 38.328 | 34.297 | +0.50% | +0.00% | 1.40x | 1.0 | 2026-12-04T14:30:04.258147+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 9 | FET/USD | 0.1183 | 20.499 | 25.065 | +0.42% | -0.17% | 0.63x | 25.4 | 2026-12-04T14:30:04.258147+00:00 | Not calibrated | WEAK 5/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.587 | 0.10182 | +0.02% | 0.46x |
| 2 | XDC/USD | 81.512 | 0.02639 | +0.00% | 1.79x |
| 3 | STRK/USD | 70.750 | 0.0355 | -0.08% | 0.97x |
| 4 | PIEVERSE/USD | 57.047 | 2.7081 | +1.66% | 0.31x |
| 5 | S/USD | 47.240 | 0.02832 | -0.11% | 0.72x |
| 6 | DCR/USD | 34.297 | 9.851 | +0.00% | 1.40x |
| 7 | FLR/USD | 32.599 | 0.00444 | +0.07% | 3.22x |
| 8 | ASTER/USD | 32.395 | 0.4053 | +1.26% | 2.74x |
| 9 | FET/USD | 25.065 | 0.1183 | -0.17% | 0.63x |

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

- Persisted scans: 3009; predictions: 27426; observations: 1825187.
- Matured sampled outcomes across 1/6/24/48h: 75420; gap abstentions: 30018. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47353616421 · **Generation:** 3009 · **Legacy run:** 47353616421
**Main quote time:** 2026-12-04T14:30:10.018516+00:00 · **Legacy report time:** 2026-12-04T14:30:44.060951+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02639 | 89.44 | +0.00% | 1.79x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.10182 | 89.27 | +0.02% | 0.46x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 3 | STRK/USD | 0.0355 | 70.05 | -0.08% | 0.97x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | PIEVERSE/USD | 2.7081 | 58.45 | +1.66% | 0.31x | MODERATE 49/100 | EXTREME 87/100 | Do nothing |
| 5 | ASTER/USD | 0.4053 | 53.69 | +1.26% | 2.74x | STRONG 72/100 | HIGH 67/100 | Watch |
| 6 | FLR/USD | 0.00444 | 47.94 | +0.07% | 3.22x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 7 | S/USD | 0.02832 | 43.90 | -0.11% | 0.72x | WEAK 22/100 | EXTREME 94/100 | Do nothing |
| 8 | DCR/USD | 9.851 | 38.33 | +0.00% | 1.40x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 9 | FET/USD | 0.1183 | 20.50 | -0.17% | 0.63x | WEAK 5/100 | EXTREME 93/100 | Do nothing |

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
