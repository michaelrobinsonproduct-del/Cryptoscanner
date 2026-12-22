# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T08:17:21.640545+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51008345783
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9f262c1f1ec4ef65d0a331434fa29332b73f7c08 (atomic ledger/results publication)
**Ledger generation:** 4992 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15529 | 84.915 | 83.019 | +5.15% | +0.41% | 0.98x | 16.1 | 2026-12-22T08:17:16.562231+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 2 | CC/USD | 0.08332 | 56.070 | 57.381 | +3.81% | +0.88% | 0.43x | 12.0 | 2026-12-22T08:17:16.562231+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | DCR/USD | 7.425 | 49.859 | 39.178 | +1.71% | +0.13% | 2.00x | 8.1 | 2026-12-22T08:17:16.562231+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.72895 | 48.757 | 50.941 | +3.47% | -0.08% | 0.82x | 33.9 | 2026-12-22T08:17:16.562231+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | FET/USD | 0.081 | 38.576 | 40.792 | +2.53% | -0.37% | 0.96x | 24.8 | 2026-12-22T08:17:16.562231+00:00 | Not calibrated | WEAK 14/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.4406 | 32.838 | 37.091 | +1.51% | -0.48% | 0.82x | 18.1 | 2026-12-22T08:17:16.562231+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | PROS/USD | 0.6689 | 12.723 | 22.507 | +0.45% | -1.07% | 0.56x | 23.9 | 2026-12-22T08:17:16.562231+00:00 | Not calibrated | WEAK 1/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 83.019 | 0.15529 | +0.41% | 0.98x |
| 2 | CC/USD | 57.381 | 0.08332 | +0.88% | 0.43x |
| 3 | DGAI/USD | 50.941 | 0.72895 | -0.08% | 0.82x |
| 4 | FET/USD | 40.792 | 0.081 | -0.37% | 0.96x |
| 5 | DCR/USD | 39.178 | 7.425 | +0.13% | 2.00x |
| 6 | PEARL/USD | 37.091 | 1.4406 | -0.48% | 0.82x |
| 7 | PROS/USD | 22.507 | 0.6689 | -1.07% | 0.56x |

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

- Persisted scans: 4992; predictions: 48572; observations: 3016281.
- Matured sampled outcomes across 1/6/24/48h: 142367; gap abstentions: 48706. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 997 (sampled only; not a success-rate estimate).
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

**Writer:** 51008345783 · **Generation:** 4992 · **Legacy run:** 51008345783
**Main quote time:** 2026-12-22T08:17:21.640545+00:00 · **Legacy report time:** 2026-12-22T08:17:57.823914+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15529 | 84.92 | +0.41% | 0.98x | MODERATE 67/100 | HIGH 68/100 | Watch |
| 2 | CC/USD | 0.08332 | 56.07 | +0.88% | 0.43x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 3 | DCR/USD ⭐ | 7.425 | 49.86 | +0.13% | 2.00x | STRONG 80/100 | HIGH 67/100 | Watch |
| 4 | DGAI/USD | 0.72895 | 48.76 | -0.08% | 0.82x | WEAK 19/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | FET/USD | 0.081 | 38.58 | -0.37% | 0.96x | WEAK 14/100 | EXTREME 85/100 | Do nothing |
| 6 | PEARL/USD | 1.4406 | 32.84 | -0.48% | 0.82x | WEAK 16/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | PROS/USD | 0.6689 | 12.72 | -1.07% | 0.56x | WEAK 1/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DCR/USD ⭐ | 7.425 | 47.69 | +0.13% | 2.00x | 3261 | STRONG 74/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
