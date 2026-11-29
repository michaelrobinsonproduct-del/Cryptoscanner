# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T02:48:22.065463+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46217194624
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** d9739c6175fda9d8988d9c5efc8ff1ea417f09d0 (atomic ledger/results publication)
**Ledger generation:** 2241 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05518 | 81.269 | 83.061 | +4.79% | +1.21% | 0.22x | 10.9 | 2026-11-29T02:48:16.002173+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ZEC/USD | 726.51 | 74.635 | 60.158 | +1.01% | -0.10% | 7.35x | 3.9 | 2026-11-29T02:48:16.002173+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 9.06721 | 60.292 | 44.059 | +0.30% | +0.25% | 2.67x | 2.6 | 2026-11-29T02:48:16.002173+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | BCH/USD | 212.31 | 55.652 | 39.990 | +0.42% | +0.13% | 5.48x | 3.3 | 2026-11-29T02:48:16.002173+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ONDO/USD | 0.28987 | 34.053 | 38.841 | +1.26% | +0.57% | 0.24x | 11.7 | 2026-11-29T02:48:16.002173+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | SKY/USD | 0.04729 | 24.939 | 33.547 | +0.72% | -0.38% | 0.33x | 10.6 | 2026-11-29T02:48:16.002173+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | SYRUP/USD | 0.0663 | 22.839 | 30.564 | +1.33% | -0.48% | 0.47x | 19.6 | 2026-11-29T02:48:16.002173+00:00 | Not calibrated | WEAK 11/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 83.061 | 0.05518 | +1.21% | 0.22x |
| 2 | ZEC/USD | 60.158 | 726.51 | -0.10% | 7.35x |
| 3 | LINK/USD | 44.059 | 9.06721 | +0.25% | 2.67x |
| 4 | BCH/USD | 39.990 | 212.31 | +0.13% | 5.48x |
| 5 | ONDO/USD | 38.841 | 0.28987 | +0.57% | 0.24x |
| 6 | SKY/USD | 33.547 | 0.04729 | -0.38% | 0.33x |
| 7 | SYRUP/USD | 30.564 | 0.0663 | -0.48% | 0.47x |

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

- Persisted scans: 2241; predictions: 19694; observations: 1357196.
- Matured sampled outcomes across 1/6/24/48h: 48818; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46217194624 · **Generation:** 2241 · **Legacy run:** 46217194624
**Main quote time:** 2026-11-29T02:48:22.065463+00:00 · **Legacy report time:** 2026-11-29T02:49:22.918931+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05518 | 81.27 | +1.21% | 0.22x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 2 | ZEC/USD | 726.51 | 74.64 | -0.10% | 7.35x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD ⭐ | 9.06721 | 60.29 | +0.25% | 2.67x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | BCH/USD ⭐ | 212.31 | 55.65 | +0.13% | 5.48x | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | ONDO/USD | 0.28987 | 34.05 | +0.57% | 0.24x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |
| 6 | SKY/USD | 0.04729 | 24.94 | -0.38% | 0.33x | WEAK 12/100 | EXTREME 87/100 | Do nothing |
| 7 | SYRUP/USD | 0.0663 | 22.84 | -0.48% | 0.47x | WEAK 11/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD ⭐ | 212.31 | 54.68 | +0.13% | 5.48x | 3061 | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 9.06353 | 47.16 | +0.25% | 2.67x | 4334 | STRONG 89/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LINK/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
