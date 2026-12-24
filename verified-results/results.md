# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T15:40:58.250128+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51615926403
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9e11acf73fba30c125285b082c7a2851f084f67b (atomic ledger/results publication)
**Ledger generation:** 5287 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 767.36 | 104.155 | 93.619 | +7.82% | -0.89% | 3.84x | 12.8 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | XRP/USD | 0.81622 | 101.454 | 90.413 | +5.42% | -0.48% | 2.34x | 5.0 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 49328.5 | 95.909 | 89.598 | +4.94% | -0.40% | 1.83x | 0.0 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1579.71 | 90.846 | 78.648 | +3.62% | -0.56% | 2.52x | 3.4 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ENA/USD | 0.131 | 90.173 | 78.961 | +3.97% | -0.76% | 3.01x | 7.6 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 6 | VVV/USD | 33.545 | 89.848 | 74.967 | +3.53% | -0.02% | 2.66x | 9.5 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | INJ/USD | 5.292 | 83.745 | 73.341 | +5.92% | -0.13% | 2.11x | 7.6 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 8 | SOL/USD | 61.37 | 78.261 | 78.704 | +3.74% | -0.66% | 1.29x | 4.9 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ADA/USD | 0.132466 | 77.214 | 71.106 | +3.95% | -0.29% | 1.76x | 6.7 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.003039 | 73.775 | 87.241 | +8.85% | -1.40% | 0.35x | 9.9 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.120151 | 71.904 | 72.168 | +4.29% | +0.12% | 0.91x | 5.2 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 12 | CC/USD | 0.08289 | 70.482 | 68.719 | +4.92% | -0.16% | 1.25x | 1.2 | 2026-12-24T15:40:50.565212+00:00 | Not calibrated | MODERATE 45/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 93.619 | 767.36 | -0.89% | 3.84x |
| 2 | XRP/USD | 90.413 | 0.81622 | -0.48% | 2.34x |
| 3 | XBT/USD | 89.598 | 49328.5 | -0.40% | 1.83x |
| 4 | PUMP/USD | 87.241 | 0.003039 | -1.40% | 0.35x |
| 5 | ENA/USD | 78.961 | 0.131 | -0.76% | 3.01x |
| 6 | SOL/USD | 78.704 | 61.37 | -0.66% | 1.29x |
| 7 | ETH/USD | 78.648 | 1579.71 | -0.56% | 2.52x |
| 8 | VVV/USD | 74.967 | 33.545 | -0.02% | 2.66x |
| 9 | INJ/USD | 73.341 | 5.292 | -0.13% | 2.11x |
| 10 | XLM/USD | 72.168 | 0.120151 | +0.12% | 0.91x |
| 11 | ADA/USD | 71.106 | 0.132466 | -0.29% | 1.76x |
| 12 | CC/USD | 68.719 | 0.08289 | -0.16% | 1.25x |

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

- Persisted scans: 5287; predictions: 51186; observations: 3192874.
- Matured sampled outcomes across 1/6/24/48h: 151448; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1117 (sampled only; not a success-rate estimate).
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

**Writer:** 51615926403 · **Generation:** 5287 · **Legacy run:** 51615926403
**Main quote time:** 2026-12-24T15:40:58.250128+00:00 · **Legacy report time:** 2026-12-24T15:41:20.691937+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 767.36 | 104.16 | -0.89% | 3.84x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | XRP/USD | 0.81622 | 101.45 | -0.48% | 2.34x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 49328.5 | 95.91 | -0.40% | 1.83x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1579.71 | 90.85 | -0.56% | 2.52x | STRONG 75/100 | HIGH 61/100 | Watch |
| 5 | ENA/USD | 0.131 | 90.17 | -0.76% | 3.01x | STRONG 75/100 | HIGH 61/100 | Watch |
| 6 | VVV/USD | 33.545 | 89.85 | -0.02% | 2.66x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | INJ/USD | 5.292 | 83.75 | -0.13% | 2.11x | STRONG 72/100 | HIGH 66/100 | Watch |
| 8 | SOL/USD | 61.37 | 78.26 | -0.66% | 1.29x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 9 | ADA/USD | 0.132466 | 77.21 | -0.29% | 1.76x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 10 | PUMP/USD | 0.003039 | 73.77 | -1.40% | 0.35x | WEAK 42/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | XLM/USD | 0.120151 | 71.90 | +0.12% | 0.91x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 12 | CC/USD | 0.08289 | 70.48 | -0.16% | 1.25x | MODERATE 45/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
