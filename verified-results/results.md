# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T09:36:29.067138+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52939902932
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2e06671b10080ab66ea609ad1bbff653dbebe238 (atomic ledger/results publication)
**Ledger generation:** 6038 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1045.82 | 107.186 | 97.179 | +7.44% | +0.65% | 1.68x | 5.6 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.10294 | 91.524 | 90.978 | +5.76% | -0.24% | 1.18x | 8.7 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 3 | HYPE/USD | 69.51 | 88.926 | 89.614 | +5.05% | +0.06% | 0.90x | 1.4 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 4 | STRK/USD | 0.07831 | 80.631 | 95.419 | +6.41% | -1.61% | 0.33x | 9.0 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | NEAR/USD | 2.6267 | 78.926 | 74.596 | +3.04% | -0.23% | 1.55x | 3.4 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 6 | LTC/USD | 41.34 | 78.554 | 74.359 | +2.94% | -0.48% | 1.66x | 2.4 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DASH/USD | 35.883 | 76.413 | 81.062 | +4.88% | +0.74% | 0.17x | 13.7 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SUI/USD | 0.56 | 71.359 | 59.905 | +0.83% | -0.71% | 6.44x | 1.8 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 50790.1 | 69.982 | 66.799 | +1.69% | -0.02% | 1.33x | 0.0 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ETH/USD | 1631.05 | 68.894 | 70.988 | +2.29% | -0.00% | 0.79x | 0.1 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0478831 | 61.785 | 65.715 | +1.81% | -0.25% | 0.73x | 1.3 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04347 | 51.386 | 55.802 | +1.09% | -0.18% | 0.65x | 2.3 | 2026-12-31T09:36:21.507172+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.179 | 1045.82 | +0.65% | 1.68x |
| 2 | STRK/USD | 95.419 | 0.07831 | -1.61% | 0.33x |
| 3 | CC/USD | 90.978 | 0.10294 | -0.24% | 1.18x |
| 4 | HYPE/USD | 89.614 | 69.51 | +0.06% | 0.90x |
| 5 | DASH/USD | 81.062 | 35.883 | +0.74% | 0.17x |
| 6 | NEAR/USD | 74.596 | 2.6267 | -0.23% | 1.55x |
| 7 | LTC/USD | 74.359 | 41.34 | -0.48% | 1.66x |
| 8 | ETH/USD | 70.988 | 1631.05 | -0.00% | 0.79x |
| 9 | XBT/USD | 66.799 | 50790.1 | -0.02% | 1.33x |
| 10 | XDG/USD | 65.715 | 0.0478831 | -0.25% | 0.73x |
| 11 | SUI/USD | 59.905 | 0.56 | -0.71% | 6.44x |
| 12 | NIGHT/USD | 55.802 | 0.04347 | -0.18% | 0.65x |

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

- Persisted scans: 6038; predictions: 58476; observations: 3646532.
- Matured sampled outcomes across 1/6/24/48h: 179596; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1235 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52939902932 · **Generation:** 6038 · **Legacy run:** 52939902932
**Main quote time:** 2026-12-31T09:36:29.067138+00:00 · **Legacy report time:** 2026-12-31T09:37:19.033638+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1045.82 | 107.19 | +0.65% | 1.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.10294 | 91.52 | -0.24% | 1.18x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 3 | HYPE/USD | 69.51 | 88.93 | +0.06% | 0.90x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD | 0.07831 | 80.63 | -1.61% | 0.33x | MODERATE 45/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | NEAR/USD | 2.6267 | 78.93 | -0.23% | 1.55x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 6 | LTC/USD | 41.34 | 78.55 | -0.48% | 1.66x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | DASH/USD | 35.883 | 76.41 | +0.74% | 0.17x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 8 | SUI/USD | 0.56 | 71.36 | -0.71% | 6.44x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 50790.1 | 69.98 | -0.02% | 1.33x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 10 | ETH/USD | 1631.05 | 68.89 | -0.00% | 0.79x | WEAK 39/100 | HIGH 68/100 | Watch |
| 11 | XDG/USD | 0.0478831 | 61.78 | -0.25% | 0.73x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | NIGHT/USD | 0.04347 | 51.39 | -0.18% | 0.65x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1049.73 | 94.54 | +0.65% | 1.68x | 48585 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
