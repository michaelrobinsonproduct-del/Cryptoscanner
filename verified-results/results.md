# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T03:34:19.381533+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48221270816
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0fbf94ec93b08bdc154b62554172b4a439412627 (atomic ledger/results publication)
**Ledger generation:** 3491 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAT/USD | 0.002484 | 77.832 | 74.001 | +10.94% | -0.08% | 1.42x | 4.0 | 2026-12-09T03:34:15.937129+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | APE/USD | 0.04205 | 49.676 | 57.008 | +4.42% | -0.57% | 0.55x | 14.3 | 2026-12-09T03:34:15.937129+00:00 | Not calibrated | WEAK 25/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | XAUT/USD | 3745.5 | 48.737 | 34.418 | +0.39% | -0.14% | 3.77x | 0.3 | 2026-12-09T03:34:15.937129+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 4 | AUD/USD | 0.65916 | 39.553 | 45.508 | +0.27% | -0.03% | 0.42x | 0.6 | 2026-12-09T03:34:15.937129+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | DGAI/USD | 0.74352 | 34.741 | 36.140 | +0.80% | -0.09% | 0.90x | 27.8 | 2026-12-09T03:34:15.937129+00:00 | Not calibrated | WEAK 12/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | W/USD | 0.007092 | 26.134 | 26.451 | +0.68% | -0.24% | 1.09x | 18.3 | 2026-12-09T03:34:15.937129+00:00 | Not calibrated | WEAK 18/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | PONS/USD | 0.1104 | 22.707 | 41.493 | +2.13% | -2.49% | 0.37x | 9.1 | 2026-12-09T03:34:15.937129+00:00 | Not calibrated | WEAK 16/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KAT/USD | 74.001 | 0.002484 | -0.08% | 1.42x |
| 2 | APE/USD | 57.008 | 0.04205 | -0.57% | 0.55x |
| 3 | AUD/USD | 45.508 | 0.65916 | -0.03% | 0.42x |
| 4 | PONS/USD | 41.493 | 0.1104 | -2.49% | 0.37x |
| 5 | DGAI/USD | 36.140 | 0.74352 | -0.09% | 0.90x |
| 6 | XAUT/USD | 34.418 | 3745.5 | -0.14% | 3.77x |
| 7 | W/USD | 26.451 | 0.007092 | -0.24% | 1.09x |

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

- Persisted scans: 3491; predictions: 32723; observations: 2116323.
- Matured sampled outcomes across 1/6/24/48h: 92587; gap abstentions: 35353. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48221270816 · **Generation:** 3491 · **Legacy run:** 48221270816
**Main quote time:** 2026-12-09T03:34:19.381533+00:00 · **Legacy report time:** 2026-12-09T03:34:54.160540+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAT/USD | 0.002484 | 77.83 | -0.08% | 1.42x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 2 | APE/USD | 0.04205 | 49.68 | -0.57% | 0.55x | WEAK 25/100 | EXTREME 87/100 | Do nothing |
| 3 | XAUT/USD | 3745.5 | 48.74 | -0.14% | 3.77x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 4 | AUD/USD | 0.65916 | 39.55 | -0.03% | 0.42x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | DGAI/USD | 0.74352 | 34.74 | -0.09% | 0.90x | WEAK 12/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | W/USD | 0.007092 | 26.13 | -0.24% | 1.09x | WEAK 18/100 | EXTREME 86/100 | Do nothing |
| 7 | PONS/USD | 0.1104 | 22.71 | -2.49% | 0.37x | WEAK 16/100 | EXTREME 92/100 | Do nothing |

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
