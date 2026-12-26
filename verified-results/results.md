# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T18:12:01.548848+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51986976091
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 744149499410caacf4be14261cfc1f8c117610ec (atomic ledger/results publication)
**Ledger generation:** 5497 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.108018 | 75.229 | 59.311 | +3.09% | +0.18% | 6.18x | 0.1 | 2026-12-26T18:11:56.449931+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TAO/USD | 178.1332 | 73.372 | 69.984 | +2.54% | +0.02% | 1.33x | 5.5 | 2026-12-26T18:11:56.449931+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 3 | FUN/USD | 0.00902 | 69.085 | 59.743 | +4.88% | +0.11% | 1.88x | 11.1 | 2026-12-26T18:11:56.449931+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | HYPE/USD | 70.16 | 54.560 | 55.776 | +0.31% | +0.50% | 0.63x | 2.9 | 2026-12-26T18:11:56.449931+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CC/USD | 0.08958 | 33.029 | 41.308 | +0.98% | -0.38% | 0.36x | 5.6 | 2026-12-26T18:11:56.449931+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 69.984 | 178.1332 | +0.02% | 1.33x |
| 2 | FUN/USD | 59.743 | 0.00902 | +0.11% | 1.88x |
| 3 | CAP/USD | 59.311 | 0.108018 | +0.18% | 6.18x |
| 4 | HYPE/USD | 55.776 | 70.16 | +0.50% | 0.63x |
| 5 | CC/USD | 41.308 | 0.08958 | -0.38% | 0.36x |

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

- Persisted scans: 5497; predictions: 53198; observations: 3319499.
- Matured sampled outcomes across 1/6/24/48h: 160493; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51986976091 · **Generation:** 5497 · **Legacy run:** 51986976091
**Main quote time:** 2026-12-26T18:12:01.548848+00:00 · **Legacy report time:** 2026-12-26T18:12:34.361952+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.108018 | 75.23 | +0.18% | 6.18x | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD | 178.1332 | 73.37 | +0.02% | 1.33x | STRONG 72/100 | HIGH 55/100 | Watch |
| 3 | FUN/USD ⭐ | 0.00902 | 69.09 | +0.11% | 1.88x | STRONG 75/100 | VERY_HIGH 73/100 | Watch |
| 4 | HYPE/USD | 70.16 | 54.56 | +0.50% | 0.63x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 5 | CC/USD | 0.08958 | 33.03 | -0.38% | 0.36x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.108128 | 87.06 | +0.18% | 6.18x | 6058 | STRONG 99/100 | HIGH 55/100 | Watch |
| 2 | FUN/USD ⭐ | 0.00902 | 70.56 | +0.11% | 1.88x | 2166 | STRONG 70/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** CAP/USD, FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
