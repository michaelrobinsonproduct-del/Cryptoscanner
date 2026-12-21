# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T21:57:48.757578+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50908288713
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 74165cc18ac215bbf6622f11ff3121e27ad76974 (atomic ledger/results publication)
**Ledger generation:** 4930 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00862 | 76.921 | 70.143 | +7.48% | +0.23% | 1.56x | 11.6 | 2026-12-21T21:57:45.037604+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | DRIFT/USD | 0.006021 | 51.413 | 37.903 | +2.03% | -0.30% | 5.21x | 15.0 | 2026-12-21T21:57:45.037604+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | AUD/USD | 0.64894 | 45.731 | 43.680 | +0.40% | +0.01% | 1.20x | 0.9 | 2026-12-21T21:57:45.037604+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 3.8563 | 39.206 | 43.410 | +2.35% | -0.41% | 0.78x | 12.7 | 2026-12-21T21:57:45.037604+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.0777 | 37.038 | 44.806 | +2.09% | +0.05% | 0.20x | 6.4 | 2026-12-21T21:57:45.037604+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | CAP/USD | 0.093089 | 25.046 | 28.723 | +1.47% | -0.00% | 0.63x | 25.0 | 2026-12-21T21:57:45.037604+00:00 | Not calibrated | WEAK 8/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.143 | 0.00862 | +0.23% | 1.56x |
| 2 | CC/USD | 44.806 | 0.0777 | +0.05% | 0.20x |
| 3 | AUD/USD | 43.680 | 0.64894 | +0.01% | 1.20x |
| 4 | PIEVERSE/USD | 43.410 | 3.8563 | -0.41% | 0.78x |
| 5 | DRIFT/USD | 37.903 | 0.006021 | -0.30% | 5.21x |
| 6 | CAP/USD | 28.723 | 0.093089 | -0.00% | 0.63x |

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

- Persisted scans: 4930; predictions: 48084; observations: 2978837.
- Matured sampled outcomes across 1/6/24/48h: 141505; gap abstentions: 48287. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50908288713 · **Generation:** 4930 · **Legacy run:** 50908288713
**Main quote time:** 2026-12-21T21:57:48.757578+00:00 · **Legacy report time:** 2026-12-21T21:58:30.221491+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00862 | 76.92 | +0.23% | 1.56x | STRONG 88/100 | VERY_HIGH 73/100 | Watch |
| 2 | DRIFT/USD | 0.006021 | 51.41 | -0.30% | 5.21x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 3 | AUD/USD | 0.64894 | 45.73 | +0.01% | 1.20x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 4 | PIEVERSE/USD | 3.8563 | 39.21 | -0.41% | 0.78x | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing |
| 5 | CC/USD | 0.0777 | 37.04 | +0.05% | 0.20x | WEAK 39/100 | VERY_HIGH 75/100 | Watch |
| 6 | CAP/USD | 0.093089 | 25.05 | -0.00% | 0.63x | WEAK 8/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00861 | 73.51 | +0.23% | 1.56x | 3322 | STRONG 82/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
