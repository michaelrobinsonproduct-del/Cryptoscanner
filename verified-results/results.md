# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T00:55:10.100923+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47457149894
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e2efd1e4335f164bea091db05102693c9c4ef7a8 (atomic ledger/results publication)
**Ledger generation:** 3062 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 604; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03402 | 89.862 | 91.223 | +6.01% | -0.56% | 1.14x | 11.8 | 2026-12-05T00:55:07.663399+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | BIGTIME/USD | 0.004775 | 80.556 | 76.136 | +7.76% | -1.38% | 2.13x | 2.1 | 2026-12-05T00:55:07.663399+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 3 | PAXG/USD | 3760.15 | 48.226 | 56.611 | +0.29% | -0.04% | 0.18x | 0.8 | 2026-12-05T00:55:07.663399+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | SKY/USD | 0.04145 | 47.040 | 50.857 | +3.62% | +0.27% | 0.49x | 16.9 | 2026-12-05T00:55:07.663399+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | ZRO/USD | 0.714 | 29.020 | 41.430 | +1.71% | -1.52% | 0.52x | 28.0 | 2026-12-05T00:55:07.663399+00:00 | Not calibrated | WEAK 10/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | BILL/USD | 0.003196 | 18.267 | 25.308 | +0.50% | -0.22% | 0.41x | 21.9 | 2026-12-05T00:55:07.663399+00:00 | Not calibrated | WEAK 4/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 91.223 | 0.03402 | -0.56% | 1.14x |
| 2 | BIGTIME/USD | 76.136 | 0.004775 | -1.38% | 2.13x |
| 3 | PAXG/USD | 56.611 | 3760.15 | -0.04% | 0.18x |
| 4 | SKY/USD | 50.857 | 0.04145 | +0.27% | 0.49x |
| 5 | ZRO/USD | 41.430 | 0.714 | -1.52% | 0.52x |
| 6 | BILL/USD | 25.308 | 0.003196 | -0.22% | 0.41x |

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

- Persisted scans: 3062; predictions: 27788; observations: 1857049.
- Matured sampled outcomes across 1/6/24/48h: 76938; gap abstentions: 30696. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 47457149894 · **Generation:** 3062 · **Legacy run:** 47457149894
**Main quote time:** 2026-12-05T00:55:10.100923+00:00 · **Legacy report time:** 2026-12-05T00:55:40.822359+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03402 | 89.86 | -0.56% | 1.14x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 2 | BIGTIME/USD | 0.004775 | 80.56 | -1.38% | 2.13x | STRONG 70/100 | VERY_HIGH 70/100 | Do nothing |
| 3 | PAXG/USD | 3760.15 | 48.23 | -0.04% | 0.18x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | SKY/USD | 0.04145 | 47.04 | +0.27% | 0.49x | MODERATE 49/100 | VERY_HIGH 81/100 | Watch |
| 5 | ZRO/USD | 0.714 | 29.02 | -1.52% | 0.52x | WEAK 10/100 | EXTREME 92/100 | Do nothing |
| 6 | BILL/USD | 0.003196 | 18.27 | -0.22% | 0.41x | WEAK 4/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VELO/USD | 0.00194 | 72.66 | +1.15% | 1.91x | 2400 | MODERATE 66/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
