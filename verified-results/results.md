# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T15:37:10.571321+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50644044188
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0314b2d117fdfdd88791f7b497b303e015c59f3d (atomic ledger/results publication)
**Ledger generation:** 4794 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.923 | 106.871 | 95.451 | +11.72% | -0.72% | 3.28x | 9.1 | 2026-12-20T15:37:04.870477+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10842 | 70.284 | 66.754 | +3.77% | +0.55% | 1.08x | 7.4 | 2026-12-20T15:37:04.870477+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 3.9058 | 69.975 | 71.479 | +8.63% | +1.02% | 0.34x | 15.4 | 2026-12-20T15:37:04.870477+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04021 | 58.112 | 61.597 | +3.08% | -0.54% | 0.92x | 2.5 | 2026-12-20T15:37:04.870477+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | PONS/USD | 0.1607 | 52.561 | 57.316 | +4.49% | -1.10% | 1.08x | 12.4 | 2026-12-20T15:37:04.870477+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 6 | RIVER/USD | 1.2467 | 48.655 | 52.192 | +4.10% | +0.18% | 0.55x | 18.5 | 2026-12-20T15:37:04.870477+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4945 | 39.221 | 43.484 | +2.19% | +0.22% | 0.46x | 16.1 | 2026-12-20T15:37:04.870477+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | BCH/USD | 184.16 | 30.009 | 33.224 | +0.25% | -0.16% | 0.76x | 3.8 | 2026-12-20T15:37:04.870477+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.451 | 31.923 | -0.72% | 3.28x |
| 2 | PIEVERSE/USD | 71.479 | 3.9058 | +1.02% | 0.34x |
| 3 | ALGO/USD | 66.754 | 0.10842 | +0.55% | 1.08x |
| 4 | NIGHT/USD | 61.597 | 0.04021 | -0.54% | 0.92x |
| 5 | PONS/USD | 57.316 | 0.1607 | -1.10% | 1.08x |
| 6 | RIVER/USD | 52.192 | 1.2467 | +0.18% | 0.55x |
| 7 | PEARL/USD | 43.484 | 1.4945 | +0.22% | 0.46x |
| 8 | BCH/USD | 33.224 | 184.16 | -0.16% | 0.76x |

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

- Persisted scans: 4794; predictions: 47154; observations: 2896728.
- Matured sampled outcomes across 1/6/24/48h: 139261; gap abstentions: 45822. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50644044188 · **Generation:** 4794 · **Legacy run:** 50644044188
**Main quote time:** 2026-12-20T15:37:10.571321+00:00 · **Legacy report time:** 2026-12-20T15:37:45.637238+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.923 | 106.87 | -0.72% | 3.28x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10842 | 70.28 | +0.55% | 1.08x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | PIEVERSE/USD | 3.9058 | 69.98 | +1.02% | 0.34x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 4 | NIGHT/USD | 0.04021 | 58.11 | -0.54% | 0.92x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 5 | PONS/USD | 0.1607 | 52.56 | -1.10% | 1.08x | WEAK 31/100 | VERY_HIGH 83/100 | Do nothing |
| 6 | RIVER/USD | 1.2467 | 48.65 | +0.18% | 0.55x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |
| 7 | PEARL/USD | 1.4945 | 39.22 | +0.22% | 0.46x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 8 | BCH/USD | 184.16 | 30.01 | -0.16% | 0.76x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.05042 | 79.98 | +0.60% | 1.21x | 5737 | STRONG 70/100 | HIGH 68/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10849 | 78.45 | +0.55% | 1.08x | 7600 | STRONG 84/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
