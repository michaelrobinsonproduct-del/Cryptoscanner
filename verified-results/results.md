# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T15:23:34.344477+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50831448251
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a9a8a2a3619a3b35829682aaca41aef6f5fd1327 (atomic ledger/results publication)
**Ledger generation:** 4894 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.006026 | 52.412 | 40.121 | +2.12% | -0.54% | 4.03x | 11.6 | 2026-12-21T15:23:31.541783+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | ENSO/USD | 0.3209 | 39.875 | 45.007 | +2.89% | -0.12% | 0.55x | 12.5 | 2026-12-21T15:23:31.541783+00:00 | Not calibrated | WEAK 20/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | FUN/USD | 0.00823 | 38.889 | 36.887 | +2.62% | +1.11% | 0.64x | 24.3 | 2026-12-21T15:23:31.541783+00:00 | Not calibrated | WEAK 39/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | AKE/USD | 0.00040342 | 30.584 | 29.173 | +1.88% | +1.39% | 0.44x | 30.5 | 2026-12-21T15:23:31.541783+00:00 | Not calibrated | WEAK 35/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | AUD/USD | 0.64828 | 30.501 | 39.459 | +0.29% | +0.01% | 0.10x | 1.9 | 2026-12-21T15:23:31.541783+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PROS/USD | 0.6746 | 26.949 | 31.533 | +1.08% | -0.43% | 0.76x | 16.3 | 2026-12-21T15:23:31.541783+00:00 | Not calibrated | WEAK 13/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 45.007 | 0.3209 | -0.12% | 0.55x |
| 2 | DRIFT/USD | 40.121 | 0.006026 | -0.54% | 4.03x |
| 3 | AUD/USD | 39.459 | 0.64828 | +0.01% | 0.10x |
| 4 | FUN/USD | 36.887 | 0.00823 | +1.11% | 0.64x |
| 5 | PROS/USD | 31.533 | 0.6746 | -0.43% | 0.76x |
| 6 | AKE/USD | 29.173 | 0.00040342 | +1.39% | 0.44x |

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

- Persisted scans: 4894; predictions: 47885; observations: 2957096.
- Matured sampled outcomes across 1/6/24/48h: 141103; gap abstentions: 47662. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50831448251 · **Generation:** 4894 · **Legacy run:** 50831448251
**Main quote time:** 2026-12-21T15:23:34.344477+00:00 · **Legacy report time:** 2026-12-21T15:24:03.765227+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD | 0.006026 | 52.41 | -0.54% | 4.03x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 2 | ENSO/USD | 0.3209 | 39.88 | -0.12% | 0.55x | WEAK 20/100 | EXTREME 94/100 | Do nothing |
| 3 | FUN/USD | 0.00823 | 38.89 | +1.11% | 0.64x | WEAK 39/100 | EXTREME 94/100 | Do nothing |
| 4 | AKE/USD | 0.00040342 | 30.58 | +1.39% | 0.44x | WEAK 35/100 | EXTREME 94/100 | Do nothing |
| 5 | AUD/USD | 0.64828 | 30.50 | +0.01% | 0.10x | WEAK 35/100 | VERY_HIGH 70/100 | Watch |
| 6 | PROS/USD | 0.6746 | 26.95 | -0.43% | 0.76x | WEAK 13/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD | 0.04126 | 66.33 | +0.51% | 1.00x | 1940 | MODERATE 63/100 | VERY_HIGH 80/100 | Watch |
| 2 | TRX/USD | 0.280201 | 45.93 | +0.06% | 1.37x | 4813 | MODERATE 58/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
