# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T14:09:22.298893+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48319482792
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2f8aae79e5feba62ea636a142b4046c34fcd598f (atomic ledger/results publication)
**Ledger generation:** 3552 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.78 | 91.528 | 98.430 | +7.52% | -0.08% | 0.35x | 3.1 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | XBT/USD | 49688.9 | 86.372 | 90.440 | +5.06% | -0.01% | 0.60x | 0.0 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0494361 | 82.436 | 67.825 | +1.88% | -0.08% | 3.71x | 0.2 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SOL/USD | 62.08 | 81.507 | 82.345 | +4.02% | -0.10% | 0.96x | 1.6 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.80763 | 80.005 | 71.602 | +2.42% | -0.13% | 1.91x | 0.7 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LINK/USD | 7.46815 | 77.534 | 71.939 | +2.78% | +0.09% | 1.51x | 5.1 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1477.55 | 77.179 | 79.063 | +3.44% | +0.17% | 0.73x | 0.1 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.07553 | 73.832 | 73.550 | +7.36% | +0.99% | 0.53x | 35.9 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | LTC/USD | 35.78 | 72.241 | 69.033 | +2.40% | +0.00% | 1.32x | 5.6 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XMR/USD | 355.7 | 70.354 | 70.394 | +2.56% | +0.36% | 0.82x | 4.2 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ANTS/USD | 0.3219 | 69.385 | 75.378 | +6.80% | +0.19% | 0.31x | 9.3 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | ZEC/USD | 788.1 | 65.392 | 68.861 | +2.39% | +0.01% | 0.65x | 5.7 | 2026-12-09T14:09:16.252746+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 98.430 | 63.78 | -0.08% | 0.35x |
| 2 | XBT/USD | 90.440 | 49688.9 | -0.01% | 0.60x |
| 3 | SOL/USD | 82.345 | 62.08 | -0.10% | 0.96x |
| 4 | ETH/USD | 79.063 | 1477.55 | +0.17% | 0.73x |
| 5 | ANTS/USD | 75.378 | 0.3219 | +0.19% | 0.31x |
| 6 | TRUST/USD | 73.550 | 0.07553 | +0.99% | 0.53x |
| 7 | LINK/USD | 71.939 | 7.46815 | +0.09% | 1.51x |
| 8 | XRP/USD | 71.602 | 0.80763 | -0.13% | 1.91x |
| 9 | XMR/USD | 70.394 | 355.7 | +0.36% | 0.82x |
| 10 | LTC/USD | 69.033 | 35.78 | +0.00% | 1.32x |
| 11 | ZEC/USD | 68.861 | 788.1 | +0.01% | 0.65x |
| 12 | XDG/USD | 67.825 | 0.0494361 | -0.08% | 3.71x |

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

- Persisted scans: 3552; predictions: 33352; observations: 2152681.
- Matured sampled outcomes across 1/6/24/48h: 93727; gap abstentions: 36121. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48319482792 · **Generation:** 3552 · **Legacy run:** 48319482792
**Main quote time:** 2026-12-09T14:09:22.298893+00:00 · **Legacy report time:** 2026-12-09T14:09:48.444307+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.78 | 91.53 | -0.08% | 0.35x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | XBT/USD | 49688.9 | 86.37 | -0.01% | 0.60x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 3 | XDG/USD | 0.0494361 | 82.44 | -0.08% | 3.71x | STRONG 71/100 | HIGH 61/100 | Watch |
| 4 | SOL/USD | 62.08 | 81.51 | -0.10% | 0.96x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD | 0.80763 | 80.01 | -0.13% | 1.91x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | LINK/USD ⭐ | 7.46815 | 77.53 | +0.09% | 1.51x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1477.55 | 77.18 | +0.17% | 0.73x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRUST/USD | 0.07553 | 73.83 | +0.99% | 0.53x | MODERATE 52/100 | VERY_HIGH 82/100 | Watch |
| 9 | LTC/USD | 35.78 | 72.24 | +0.00% | 1.32x | STRONG 71/100 | HIGH 55/100 | Watch |
| 10 | XMR/USD | 355.7 | 70.35 | +0.36% | 0.82x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 11 | ANTS/USD | 0.3219 | 69.39 | +0.19% | 0.31x | MODERATE 55/100 | VERY_HIGH 75/100 | Watch |
| 12 | ZEC/USD | 788.1 | 65.39 | +0.01% | 0.65x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.46815 | 77.08 | +0.09% | 1.51x | 7017 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
