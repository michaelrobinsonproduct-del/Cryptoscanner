# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T14:59:33.406438+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47358948376
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6dd95d34249e0cca732069b08699ec5af88d29be (atomic ledger/results publication)
**Ledger generation:** 3012 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 596; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10188 | 94.203 | 93.617 | +8.42% | -0.28% | 1.20x | 12.8 | 2026-12-04T14:59:27.404676+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | XDC/USD | 0.02632 | 76.394 | 81.412 | +9.67% | -0.30% | 0.65x | 11.4 | 2026-12-04T14:59:27.404676+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | S/USD | 0.0279 | 56.263 | 36.377 | +2.09% | +0.98% | 2.56x | 17.9 | 2026-12-04T14:59:27.404676+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | STRK/USD | 0.0347 | 54.664 | 55.522 | +1.52% | -1.49% | 1.66x | 20.3 | 2026-12-04T14:59:27.404676+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | STABLE/USD | 0.02401 | 43.262 | 62.900 | +10.90% | -3.20% | 0.64x | 29.2 | 2026-12-04T14:59:27.404676+00:00 | Not calibrated | WEAK 17/100 | EXTREME 97/100 | Do nothing | WATCH |
| 6 | DCR/USD | 9.828 | 27.670 | 32.619 | +0.27% | -0.13% | 0.57x | 1.0 | 2026-12-04T14:59:27.404676+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.617 | 0.10188 | -0.28% | 1.20x |
| 2 | XDC/USD | 81.412 | 0.02632 | -0.30% | 0.65x |
| 3 | STABLE/USD | 62.900 | 0.02401 | -3.20% | 0.64x |
| 4 | STRK/USD | 55.522 | 0.0347 | -1.49% | 1.66x |
| 5 | S/USD | 36.377 | 0.0279 | +0.98% | 2.56x |
| 6 | DCR/USD | 32.619 | 9.828 | -0.13% | 0.57x |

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

- Persisted scans: 3012; predictions: 27442; observations: 1826975.
- Matured sampled outcomes across 1/6/24/48h: 75489; gap abstentions: 30054. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47358948376 · **Generation:** 3012 · **Legacy run:** 47358948376
**Main quote time:** 2026-12-04T14:59:33.406438+00:00 · **Legacy report time:** 2026-12-04T14:59:59.809806+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10188 | 94.20 | -0.28% | 1.20x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 2 | XDC/USD | 0.02632 | 76.39 | -0.30% | 0.65x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 3 | S/USD | 0.0279 | 56.26 | +0.98% | 2.56x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 4 | STRK/USD | 0.0347 | 54.66 | -1.49% | 1.66x | WEAK 37/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | STABLE/USD | 0.02401 | 43.26 | -3.20% | 0.64x | WEAK 17/100 | EXTREME 97/100 | Do nothing |
| 6 | DCR/USD | 9.828 | 27.67 | -0.13% | 0.57x | WEAK 19/100 | EXTREME 88/100 | Do nothing |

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
