# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T20:15:09.774364+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47415698921
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d2c97e6dc8585cd1f64ba1ea279e1f5d0c4d386a (atomic ledger/results publication)
**Ledger generation:** 3039 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02575 | 79.547 | 80.374 | +7.29% | +0.19% | 0.82x | 11.7 | 2026-12-04T20:15:05.897279+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PAXG/USD | 3756.42 | 76.003 | 60.939 | +1.29% | +0.01% | 4.04x | 0.2 | 2026-12-04T20:15:05.897279+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XAUT/USD | 3759.5 | 52.428 | 54.468 | +1.41% | -0.03% | 0.81x | 0.3 | 2026-12-04T20:15:05.897279+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | XPL/USD | 0.04598 | 48.840 | 31.546 | +0.59% | +0.46% | 5.20x | 10.9 | 2026-12-04T20:15:05.897279+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 5 | ARB/USD | 0.1211 | 41.226 | 44.229 | +0.92% | -0.49% | 0.95x | 8.2 | 2026-12-04T20:15:05.897279+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | VVV/USD | 22.982 | 40.768 | 53.127 | +1.39% | -1.67% | 0.60x | 18.7 | 2026-12-04T20:15:05.897279+00:00 | Not calibrated | WEAK 20/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | WIF/USD | 0.1359 | 22.552 | 29.300 | +0.67% | +0.00% | 0.33x | 14.7 | 2026-12-04T20:15:05.897279+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 80.374 | 0.02575 | +0.19% | 0.82x |
| 2 | PAXG/USD | 60.939 | 3756.42 | +0.01% | 4.04x |
| 3 | XAUT/USD | 54.468 | 3759.5 | -0.03% | 0.81x |
| 4 | VVV/USD | 53.127 | 22.982 | -1.67% | 0.60x |
| 5 | ARB/USD | 44.229 | 0.1211 | -0.49% | 0.95x |
| 6 | XPL/USD | 31.546 | 0.04598 | +0.46% | 5.20x |
| 7 | WIF/USD | 29.300 | 0.1359 | +0.00% | 0.33x |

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

- Persisted scans: 3039; predictions: 27652; observations: 1843169.
- Matured sampled outcomes across 1/6/24/48h: 76303; gap abstentions: 30426. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47415698921 · **Generation:** 3039 · **Legacy run:** 47415698921
**Main quote time:** 2026-12-04T20:15:09.774364+00:00 · **Legacy report time:** 2026-12-04T20:15:41.732462+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02575 | 79.55 | +0.19% | 0.82x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 2 | PAXG/USD | 3756.42 | 76.00 | +0.01% | 4.04x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | XAUT/USD | 3759.5 | 52.43 | -0.03% | 0.81x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 4 | XPL/USD ⭐ | 0.04598 | 48.84 | +0.46% | 5.20x | STRONG 84/100 | HIGH 66/100 | Consider small entry |
| 5 | ARB/USD | 0.1211 | 41.23 | -0.49% | 0.95x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 6 | VVV/USD | 22.982 | 40.77 | -1.67% | 0.60x | WEAK 20/100 | EXTREME 86/100 | Do nothing |
| 7 | WIF/USD | 0.1359 | 22.55 | +0.00% | 0.33x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.04598 | 40.18 | +0.46% | 5.20x | 5360 | STRONG 85/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
