# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T21:08:51.358245+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46310065174
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 821a678966622543e998f036aa02f016d4b6087c (atomic ledger/results publication)
**Ledger generation:** 2353 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.1182 | 88.611 | 71.911 | +11.09% | +0.34% | 4.66x | 8.5 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | STRONG 99/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | TRUST/USD | 0.0509 | 83.102 | 68.004 | +8.74% | +0.02% | 3.96x | 15.7 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | STRONG 82/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ZRO/USD | 1.133 | 81.094 | 72.662 | +6.89% | -1.31% | 2.54x | 17.7 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.05509 | 76.093 | 83.672 | +4.61% | -0.24% | 0.36x | 7.3 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SOL/USD | 71.48 | 75.128 | 64.232 | +1.42% | -0.82% | 4.55x | 1.4 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 59934.5 | 74.135 | 62.205 | +1.03% | -0.61% | 3.13x | 0.0 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 64.92 | 73.024 | 78.013 | +3.51% | -0.77% | 0.88x | 3.1 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0574484 | 71.091 | 60.432 | +1.31% | -0.87% | 8.17x | 0.5 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1653.52 | 69.591 | 58.142 | +0.45% | -0.71% | 10.00x | 0.1 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | BCH/USD | 215.14 | 65.777 | 51.732 | +1.75% | -0.19% | 5.31x | 4.2 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LINK/USD | 9.17616 | 64.538 | 53.768 | +1.51% | -0.85% | 14.99x | 2.0 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ZEC/USD | 739.91 | 63.316 | 73.102 | +2.88% | -1.30% | 0.67x | 4.1 | 2026-11-29T21:08:42.525679+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 83.672 | 0.05509 | -0.24% | 0.36x |
| 2 | HYPE/USD | 78.013 | 64.92 | -0.77% | 0.88x |
| 3 | ZEC/USD | 73.102 | 739.91 | -1.30% | 0.67x |
| 4 | ZRO/USD | 72.662 | 1.133 | -1.31% | 2.54x |
| 5 | PONS/USD | 71.911 | 0.1182 | +0.34% | 4.66x |
| 6 | TRUST/USD | 68.004 | 0.0509 | +0.02% | 3.96x |
| 7 | SOL/USD | 64.232 | 71.48 | -0.82% | 4.55x |
| 8 | XBT/USD | 62.205 | 59934.5 | -0.61% | 3.13x |
| 9 | XDG/USD | 60.432 | 0.0574484 | -0.87% | 8.17x |
| 10 | ETH/USD | 58.142 | 1653.52 | -0.71% | 10.00x |
| 11 | LINK/USD | 53.768 | 9.17616 | -0.85% | 14.99x |
| 12 | BCH/USD | 51.732 | 215.14 | -0.19% | 5.31x |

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

- Persisted scans: 2353; predictions: 20649; observations: 1425391.
- Matured sampled outcomes across 1/6/24/48h: 52500; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 170 (sampled only; not a success-rate estimate).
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

**Writer:** 46310065174 · **Generation:** 2353 · **Legacy run:** 46310065174
**Main quote time:** 2026-11-29T21:08:51.358245+00:00 · **Legacy report time:** 2026-11-29T21:09:32.835728+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1182 | 88.61 | +0.34% | 4.66x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | TRUST/USD | 0.0509 | 83.10 | +0.02% | 3.96x | STRONG 82/100 | VERY_HIGH 73/100 | Watch |
| 3 | ZRO/USD | 1.133 | 81.09 | -1.31% | 2.54x | MODERATE 66/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | NIGHT/USD | 0.05509 | 76.09 | -0.24% | 0.36x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 5 | SOL/USD | 71.48 | 75.13 | -0.82% | 4.55x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 59934.5 | 74.14 | -0.61% | 3.13x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD | 64.92 | 73.02 | -0.77% | 0.88x | WEAK 42/100 | HIGH 68/100 | Watch |
| 8 | XDG/USD | 0.0574484 | 71.09 | -0.87% | 8.17x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1653.52 | 69.59 | -0.71% | 10.00x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | BCH/USD | 215.14 | 65.78 | -0.19% | 5.31x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 11 | LINK/USD | 9.17616 | 64.54 | -0.85% | 14.99x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 12 | ZEC/USD | 739.91 | 63.32 | -1.30% | 0.67x | WEAK 37/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1183 | 79.71 | +0.34% | 4.66x | 2718 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
