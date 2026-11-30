# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T20:00:56.840419+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46501218094
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** f9a4e4bf9489d0ab1a51bf8f278ee4603ab210d3 (atomic ledger/results publication)
**Ledger generation:** 2487 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 764.92 | 81.903 | 65.649 | +1.93% | +0.25% | 4.62x | 5.8 | 2026-11-30T20:00:48.958435+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | 2Z/USD | 0.01672 | 76.778 | 61.778 | +6.63% | +0.00% | 4.92x | 29.9 | 2026-11-30T20:00:48.958435+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | BASED/USD | 0.04246 | 67.500 | 67.653 | +7.79% | -0.38% | 1.17x | 16.5 | 2026-11-30T20:00:48.958435+00:00 | Not calibrated | WEAK 39/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | TRUMP/USD | 0.741 | 56.653 | 64.096 | +4.51% | -0.01% | 0.26x | 6.7 | 2026-11-30T20:00:48.958435+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | AAVE/USD | 92.29 | 51.167 | 37.519 | +0.74% | -0.27% | 9.81x | 7.6 | 2026-11-30T20:00:48.958435+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 6 | DOT/USD | 0.6339 | 40.062 | 35.866 | +0.51% | -0.33% | 1.58x | 1.6 | 2026-11-30T20:00:48.958435+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 7 | SHIB/USD | 3.608e-06 | 32.436 | 33.282 | +0.53% | -0.17% | 1.00x | 5.5 | 2026-11-30T20:00:48.958435+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BASED/USD | 67.653 | 0.04246 | -0.38% | 1.17x |
| 2 | ZEC/USD | 65.649 | 764.92 | +0.25% | 4.62x |
| 3 | TRUMP/USD | 64.096 | 0.741 | -0.01% | 0.26x |
| 4 | 2Z/USD | 61.778 | 0.01672 | +0.00% | 4.92x |
| 5 | AAVE/USD | 37.519 | 92.29 | -0.27% | 9.81x |
| 6 | DOT/USD | 35.866 | 0.6339 | -0.33% | 1.58x |
| 7 | SHIB/USD | 33.282 | 3.608e-06 | -0.17% | 1.00x |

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

- Persisted scans: 2487; predictions: 22173; observations: 1507018.
- Matured sampled outcomes across 1/6/24/48h: 57703; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 17; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46501218094 · **Generation:** 2487 · **Legacy run:** 46501218094
**Main quote time:** 2026-11-30T20:00:56.840419+00:00 · **Legacy report time:** 2026-11-30T20:01:43.479113+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 764.92 | 81.90 | +0.25% | 4.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | 2Z/USD | 0.01672 | 76.78 | +0.00% | 4.92x | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 3 | BASED/USD | 0.04246 | 67.50 | -0.38% | 1.17x | WEAK 39/100 | EXTREME 86/100 | Do nothing |
| 4 | TRUMP/USD | 0.741 | 56.65 | -0.01% | 0.26x | WEAK 33/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | AAVE/USD | 92.29 | 51.17 | -0.27% | 9.81x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 6 | DOT/USD | 0.6339 | 40.06 | -0.33% | 1.58x | WEAK 40/100 | HIGH 66/100 | Watch |
| 7 | SHIB/USD | 3.608e-06 | 32.44 | -0.17% | 1.00x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 766.2 | 74.76 | +0.25% | 4.62x | 24201 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
