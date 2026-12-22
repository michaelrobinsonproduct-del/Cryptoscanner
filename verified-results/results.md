# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T07:15:26.996693+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50997271528
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5863f8eba65c69678637e7151a3df6781de32950 (atomic ledger/results publication)
**Ledger generation:** 4985 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15413 | 85.170 | 78.748 | +4.37% | +2.18% | 0.55x | 13.6 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09667 | 68.950 | 51.344 | +0.29% | +0.52% | 7.01x | 11.4 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 3 | FET/USD | 0.0815 | 68.793 | 51.330 | +3.16% | +0.49% | 5.52x | 12.3 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | STRONG 84/100 | HIGH 66/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.73229 | 56.139 | 57.253 | +3.95% | -0.27% | 1.02x | 28.0 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | ENSO/USD | 0.343 | 52.498 | 57.616 | +6.59% | +0.15% | 0.42x | 38.0 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | PROS/USD | 0.691 | 51.974 | 48.297 | +3.77% | +1.92% | 0.41x | 18.9 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | VVV/USD | 29.34 | 48.258 | 57.087 | +0.80% | -0.85% | 0.54x | 5.1 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.4462 | 42.482 | 41.502 | +1.91% | +0.44% | 0.88x | 14.6 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | CAP/USD | 0.097622 | 39.817 | 39.527 | +2.21% | +0.57% | 0.74x | 15.4 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | CC/USD | 0.08186 | 39.518 | 49.756 | +1.99% | -0.62% | 0.29x | 1.2 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | WLD/USD | 0.2418 | 36.028 | 35.498 | +1.13% | +0.75% | 0.68x | 16.6 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | DCR/USD | 7.43 | 33.816 | 40.189 | +1.78% | +0.18% | 0.28x | 8.1 | 2026-12-22T07:15:20.619057+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 78.748 | 0.15413 | +2.18% | 0.55x |
| 2 | ENSO/USD | 57.616 | 0.343 | +0.15% | 0.42x |
| 3 | DGAI/USD | 57.253 | 0.73229 | -0.27% | 1.02x |
| 4 | VVV/USD | 57.087 | 29.34 | -0.85% | 0.54x |
| 5 | ALGO/USD | 51.344 | 0.09667 | +0.52% | 7.01x |
| 6 | FET/USD | 51.330 | 0.0815 | +0.49% | 5.52x |
| 7 | CC/USD | 49.756 | 0.08186 | -0.62% | 0.29x |
| 8 | PROS/USD | 48.297 | 0.691 | +1.92% | 0.41x |
| 9 | PEARL/USD | 41.502 | 1.4462 | +0.44% | 0.88x |
| 10 | DCR/USD | 40.189 | 7.43 | +0.18% | 0.28x |
| 11 | CAP/USD | 39.527 | 0.097622 | +0.57% | 0.74x |
| 12 | WLD/USD | 35.498 | 0.2418 | +0.75% | 0.68x |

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

- Persisted scans: 4985; predictions: 48510; observations: 3012053.
- Matured sampled outcomes across 1/6/24/48h: 142265; gap abstentions: 48669. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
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

**Writer:** 50997271528 · **Generation:** 4985 · **Legacy run:** 50997271528
**Main quote time:** 2026-12-22T07:15:26.996693+00:00 · **Legacy report time:** 2026-12-22T07:16:16.504105+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15413 | 85.17 | +2.18% | 0.55x | MODERATE 68/100 | VERY_HIGH 76/100 | Watch |
| 2 | ALGO/USD | 0.09667 | 68.95 | +0.52% | 7.01x | STRONG 84/100 | HIGH 61/100 | Watch |
| 3 | FET/USD ⭐ | 0.0815 | 68.79 | +0.49% | 5.52x | STRONG 94/100 | HIGH 66/100 | Consider small entry |
| 4 | DGAI/USD | 0.73229 | 56.14 | -0.27% | 1.02x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | ENSO/USD | 0.343 | 52.50 | +0.15% | 0.42x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 6 | PROS/USD | 0.691 | 51.97 | +1.92% | 0.41x | MODERATE 51/100 | EXTREME 88/100 | Do nothing |
| 7 | VVV/USD | 29.34 | 48.26 | -0.85% | 0.54x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PEARL/USD | 1.4462 | 42.48 | +0.44% | 0.88x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 9 | CAP/USD | 0.097622 | 39.82 | +0.57% | 0.74x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 10 | CC/USD | 0.08186 | 39.52 | -0.62% | 0.29x | WEAK 25/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | WLD/USD | 0.2418 | 36.03 | +0.75% | 0.68x | WEAK 43/100 | VERY_HIGH 81/100 | Watch |
| 12 | DCR/USD | 7.43 | 33.82 | +0.18% | 0.28x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0814 | 71.13 | +0.49% | 5.52x | 4495 | STRONG 91/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
