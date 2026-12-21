# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T07:42:48.785133+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50753098515
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8ac9c189645681054b82b45062c9df3e54dd9a3f (atomic ledger/results publication)
**Ledger generation:** 4859 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.053 | 69.096 | 52.904 | +3.12% | +0.24% | 2.99x | 9.9 | 2026-12-21T07:42:43.806524+00:00 | Not calibrated | STRONG 90/100 | HIGH 60/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.8301 | 51.986 | 38.214 | +1.66% | -0.25% | 5.38x | 13.9 | 2026-12-21T07:42:43.806524+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | TAO/USD | 170.0927 | 45.330 | 52.105 | +0.45% | +0.18% | 0.23x | 5.3 | 2026-12-21T07:42:43.806524+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | UNI/USD | 4.481 | 44.528 | 48.484 | +1.66% | +0.51% | 0.35x | 5.1 | 2026-12-21T07:42:43.806524+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04511 | 37.449 | 37.381 | +1.19% | -0.31% | 1.16x | 4.4 | 2026-12-21T07:42:43.806524+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | DCR/USD | 7.468 | 24.593 | 27.691 | +0.34% | +0.03% | 0.68x | 10.7 | 2026-12-21T07:42:43.806524+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | INJ/USD | 52.904 | 5.053 | +0.24% | 2.99x |
| 2 | TAO/USD | 52.105 | 170.0927 | +0.18% | 0.23x |
| 3 | UNI/USD | 48.484 | 4.481 | +0.51% | 0.35x |
| 4 | PIEVERSE/USD | 38.214 | 3.8301 | -0.25% | 5.38x |
| 5 | SKY/USD | 37.381 | 0.04511 | -0.31% | 1.16x |
| 6 | DCR/USD | 27.691 | 7.468 | +0.03% | 0.68x |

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

- Persisted scans: 4859; predictions: 47658; observations: 2935957.
- Matured sampled outcomes across 1/6/24/48h: 140696; gap abstentions: 46943. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50753098515 · **Generation:** 4859 · **Legacy run:** 50753098515
**Main quote time:** 2026-12-21T07:42:48.785133+00:00 · **Legacy report time:** 2026-12-21T07:43:29.503075+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.053 | 69.10 | +0.24% | 2.99x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | PIEVERSE/USD | 3.8301 | 51.99 | -0.25% | 5.38x | MODERATE 51/100 | VERY_HIGH 72/100 | Watch |
| 3 | TAO/USD | 170.0927 | 45.33 | +0.18% | 0.23x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 4 | UNI/USD | 4.481 | 44.53 | +0.51% | 0.35x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 5 | SKY/USD | 0.04511 | 37.45 | -0.31% | 1.16x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | DCR/USD | 7.468 | 24.59 | +0.03% | 0.68x | WEAK 27/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.046 | 70.03 | +0.24% | 2.99x | 3622 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
