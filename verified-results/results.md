# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T08:40:11.665239+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46382877209
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** ed8b2295960618d23bc43d08fc4cd6b474ec76ce (atomic ledger/results publication)
**Ledger generation:** 2421 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.07737 | 87.122 | 71.281 | +7.07% | +0.17% | 3.17x | 16.8 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | STRONG 84/100 | HIGH 66/100 | Watch | WATCH |
| 2 | HYPE/USD | 66.38 | 74.484 | 59.560 | +0.76% | -0.02% | 2.53x | 1.5 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.9863 | 63.684 | 60.452 | +1.09% | +0.74% | 0.95x | 4.4 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 4 | DOT/USD | 0.64 | 59.011 | 42.129 | +1.47% | +0.38% | 3.39x | 1.6 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 5 | AAVE/USD | 92.36 | 54.597 | 39.706 | +0.82% | -0.02% | 2.63x | 5.4 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.94056 | 54.023 | 56.885 | +0.30% | +0.04% | 0.69x | 0.4 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0577514 | 53.300 | 56.011 | +0.55% | +0.26% | 0.60x | 0.1 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.519e-06 | 47.605 | 51.610 | +1.38% | +0.37% | 0.41x | 2.8 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | AERO/USD | 0.386 | 35.676 | 39.623 | +1.69% | +0.34% | 0.44x | 7.8 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 3.9382 | 25.531 | 41.739 | +3.11% | -3.48% | 1.12x | 33.6 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | WEAK 13/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 11 | WLD/USD | 0.2424 | 25.473 | 31.894 | +0.46% | +0.29% | 0.21x | 8.3 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | SPACE/USD | 0.005469 | 22.454 | 36.331 | +1.05% | -1.64% | 0.43x | 5.5 | 2026-11-30T08:40:03.903663+00:00 | Not calibrated | WEAK 16/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 71.281 | 0.07737 | +0.17% | 3.17x |
| 2 | NEAR/USD | 60.452 | 2.9863 | +0.74% | 0.95x |
| 3 | HYPE/USD | 59.560 | 66.38 | -0.02% | 2.53x |
| 4 | XRP/USD | 56.885 | 0.94056 | +0.04% | 0.69x |
| 5 | XDG/USD | 56.011 | 0.0577514 | +0.26% | 0.60x |
| 6 | PEPE/USD | 51.610 | 3.519e-06 | +0.37% | 0.41x |
| 7 | DOT/USD | 42.129 | 0.64 | +0.38% | 3.39x |
| 8 | PIEVERSE/USD | 41.739 | 3.9382 | -3.48% | 1.12x |
| 9 | AAVE/USD | 39.706 | 92.36 | -0.02% | 2.63x |
| 10 | AERO/USD | 39.623 | 0.386 | +0.34% | 0.44x |
| 11 | SPACE/USD | 36.331 | 0.005469 | -1.64% | 0.43x |
| 12 | WLD/USD | 31.894 | 0.2424 | +0.29% | 0.21x |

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

- Persisted scans: 2421; predictions: 21399; observations: 1466801.
- Matured sampled outcomes across 1/6/24/48h: 55202; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 185 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46382877209 · **Generation:** 2421 · **Legacy run:** 46382877209
**Main quote time:** 2026-11-30T08:40:11.665239+00:00 · **Legacy report time:** 2026-11-30T08:41:16.467300+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.07737 | 87.12 | +0.17% | 3.17x | STRONG 94/100 | HIGH 66/100 | Watch |
| 2 | HYPE/USD | 66.38 | 74.48 | -0.02% | 2.53x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 2.9863 | 63.68 | +0.74% | 0.95x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 4 | DOT/USD ⭐ | 0.64 | 59.01 | +0.38% | 3.39x | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 5 | AAVE/USD | 92.36 | 54.60 | -0.02% | 2.63x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.94056 | 54.02 | +0.04% | 0.69x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDG/USD | 0.0577514 | 53.30 | +0.26% | 0.60x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | PEPE/USD | 3.519e-06 | 47.61 | +0.37% | 0.41x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 9 | AERO/USD | 0.386 | 35.68 | +0.34% | 0.44x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 10 | PIEVERSE/USD | 3.9382 | 25.53 | -3.48% | 1.12x | WEAK 13/100 | VERY_HIGH 84/100 | Do nothing |
| 11 | WLD/USD | 0.2424 | 25.47 | +0.29% | 0.21x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |
| 12 | SPACE/USD | 0.005469 | 22.45 | -1.64% | 0.43x | WEAK 16/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.07737 | 77.73 | +0.17% | 3.17x | 2210 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 2 | DOT/USD ⭐ | 0.6399 | 58.94 | +0.38% | 3.39x | 8075 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 3 | ZEC/USD | 751.19 | 57.14 | +0.06% | 5.00x | 24884 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** USELESS/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
