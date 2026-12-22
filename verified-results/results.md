# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T17:53:41.974254+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51127842871
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0cddf6d2be9991b0035b11cf476e3f3cd80a2142 (atomic ledger/results publication)
**Ledger generation:** 5049 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 593; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10456 | 101.950 | 94.731 | +8.48% | +0.64% | 1.40x | 10.5 | 2026-12-22T17:53:35.111210+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.08518 | 74.728 | 82.523 | +6.13% | +0.01% | 0.21x | 5.9 | 2026-12-22T17:53:35.111210+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | DCR/USD | 7.435 | 56.839 | 42.577 | +1.85% | -0.15% | 3.79x | 2.7 | 2026-12-22T17:53:35.111210+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.72594 | 52.988 | 52.229 | +3.05% | -0.05% | 1.10x | 24.8 | 2026-12-22T17:53:35.111210+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.096929 | 52.211 | 40.760 | +1.49% | -0.33% | 2.31x | 6.1 | 2026-12-22T17:53:35.111210+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.14871 | 48.274 | 52.151 | +0.70% | +0.47% | 0.38x | 15.5 | 2026-12-22T17:53:35.111210+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | TRX/USD | 0.278222 | 41.621 | 49.149 | +0.28% | +0.02% | 0.24x | 1.3 | 2026-12-22T17:53:35.111210+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | W/USD | 0.006215 | 27.157 | 31.195 | +1.52% | +0.27% | 0.46x | 21.0 | 2026-12-22T17:53:35.111210+00:00 | Not calibrated | WEAK 34/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.731 | 0.10456 | +0.64% | 1.40x |
| 2 | CC/USD | 82.523 | 0.08518 | +0.01% | 0.21x |
| 3 | DGAI/USD | 52.229 | 0.72594 | -0.05% | 1.10x |
| 4 | ONDO/USD | 52.151 | 0.14871 | +0.47% | 0.38x |
| 5 | TRX/USD | 49.149 | 0.278222 | +0.02% | 0.24x |
| 6 | DCR/USD | 42.577 | 7.435 | -0.15% | 3.79x |
| 7 | CAP/USD | 40.760 | 0.096929 | -0.33% | 2.31x |
| 8 | W/USD | 31.195 | 0.006215 | +0.27% | 0.46x |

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

- Persisted scans: 5049; predictions: 49219; observations: 3049903.
- Matured sampled outcomes across 1/6/24/48h: 143875; gap abstentions: 49109. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1003 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51127842871 · **Generation:** 5049 · **Legacy run:** 51127842871
**Main quote time:** 2026-12-22T17:53:41.974254+00:00 · **Legacy report time:** 2026-12-22T17:54:31.177648+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10456 | 101.95 | +0.64% | 1.40x | STRONG 100/100 | HIGH 61/100 | Watch |
| 2 | CC/USD | 0.08518 | 74.73 | +0.01% | 0.21x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 3 | DCR/USD | 7.435 | 56.84 | -0.15% | 3.79x | MODERATE 58/100 | VERY_HIGH 73/100 | Watch |
| 4 | DGAI/USD | 0.72594 | 52.99 | -0.05% | 1.10x | WEAK 26/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | CAP/USD | 0.096929 | 52.21 | -0.33% | 2.31x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 6 | ONDO/USD | 0.14871 | 48.27 | +0.47% | 0.38x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 7 | TRX/USD | 0.278222 | 41.62 | +0.02% | 0.24x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |
| 8 | W/USD | 0.006215 | 27.16 | +0.27% | 0.46x | WEAK 34/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10456 | 88.53 | +0.64% | 1.40x | 13800 | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 45070.3 | 57.27 | +0.29% | 1.63x | 154364 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
