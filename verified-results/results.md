# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T18:45:30.396893+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46486708656
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** fab39bd4aa3f35d3388cd9ed108d228da78c6c0c (atomic ledger/results publication)
**Ledger generation:** 2480 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.7525 | 96.142 | 78.134 | +6.14% | +0.60% | 3.16x | 1.3 | 2026-11-30T18:45:23.212865+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | SPACE/USD | 0.005692 | 83.734 | 65.263 | +5.17% | +1.66% | 2.02x | 5.3 | 2026-11-30T18:45:23.212865+00:00 | Not calibrated | STRONG 97/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 774.21 | 73.053 | 73.184 | +3.17% | +0.37% | 0.80x | 8.0 | 2026-11-30T18:45:23.212865+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.9628 | 69.228 | 55.541 | +0.29% | -0.26% | 3.25x | 3.0 | 2026-11-30T18:45:23.212865+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | 2Z/USD | 0.01735 | 62.833 | 68.093 | +10.65% | -0.29% | 0.62x | 17.3 | 2026-11-30T18:45:23.212865+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | SKY/USD | 0.04892 | 58.621 | 62.670 | +4.42% | -0.71% | 0.95x | 8.2 | 2026-11-30T18:45:23.212865+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.6386 | 55.301 | 41.003 | +1.25% | -0.14% | 3.48x | 1.6 | 2026-11-30T18:45:23.212865+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0579199 | 55.028 | 58.989 | +0.84% | +0.17% | 0.52x | 1.0 | 2026-11-30T18:45:23.212865+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | BEAM/USD | 0.003301 | 52.131 | 59.630 | +9.16% | -1.11% | 0.80x | 33.4 | 2026-11-30T18:45:23.212865+00:00 | Not calibrated | WEAK 21/100 | EXTREME 96/100 | Do nothing | WATCH |
| 10 | WIF/USD | 0.1373 | 36.468 | 31.369 | +0.59% | -0.07% | 1.55x | 7.3 | 2026-11-30T18:45:23.212865+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | SHIB/USD | 3.627e-06 | 31.792 | 37.140 | +1.06% | +0.00% | 0.47x | 5.5 | 2026-11-30T18:45:23.212865+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 78.134 | 0.7525 | +0.60% | 3.16x |
| 2 | ZEC/USD | 73.184 | 774.21 | +0.37% | 0.80x |
| 3 | 2Z/USD | 68.093 | 0.01735 | -0.29% | 0.62x |
| 4 | SPACE/USD | 65.263 | 0.005692 | +1.66% | 2.02x |
| 5 | SKY/USD | 62.670 | 0.04892 | -0.71% | 0.95x |
| 6 | BEAM/USD | 59.630 | 0.003301 | -1.11% | 0.80x |
| 7 | XDG/USD | 58.989 | 0.0579199 | +0.17% | 0.52x |
| 8 | NEAR/USD | 55.541 | 2.9628 | -0.26% | 3.25x |
| 9 | DOT/USD | 41.003 | 0.6386 | -0.14% | 3.48x |
| 10 | SHIB/USD | 37.140 | 3.627e-06 | +0.00% | 0.47x |
| 11 | WIF/USD | 31.369 | 0.1373 | -0.07% | 1.55x |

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

- Persisted scans: 2480; predictions: 22098; observations: 1502748.
- Matured sampled outcomes across 1/6/24/48h: 57406; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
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

**Writer:** 46486708656 · **Generation:** 2480 · **Legacy run:** 46486708656
**Main quote time:** 2026-11-30T18:45:30.396893+00:00 · **Legacy report time:** 2026-11-30T18:46:24.616267+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7525 | 96.14 | +0.60% | 3.16x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | SPACE/USD ⭐ | 0.005692 | 83.73 | +1.66% | 2.02x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ZEC/USD | 774.21 | 73.05 | +0.37% | 0.80x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD | 2.9628 | 69.23 | -0.26% | 3.25x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | 2Z/USD | 0.01735 | 62.83 | -0.29% | 0.62x | WEAK 31/100 | EXTREME 87/100 | Do nothing |
| 6 | SKY/USD | 0.04892 | 58.62 | -0.71% | 0.95x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | DOT/USD | 0.6386 | 55.30 | -0.14% | 3.48x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 8 | XDG/USD | 0.0579199 | 55.03 | +0.17% | 0.52x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | BEAM/USD | 0.003301 | 52.13 | -1.11% | 0.80x | WEAK 21/100 | EXTREME 96/100 | Do nothing |
| 10 | WIF/USD | 0.1373 | 36.47 | -0.07% | 1.55x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 11 | SHIB/USD | 3.627e-06 | 31.79 | +0.00% | 0.47x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.749 | 83.30 | +0.60% | 3.16x | 4359 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | SPACE/USD ⭐ | 0.005693 | 81.02 | +1.66% | 2.02x | 4292 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | ME/USD | 0.03339 | 70.75 | +0.06% | 2.36x | 2407 | STRONG 70/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** TRUMP/USD, SPACE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
