# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T15:52:40.253744+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49326706429
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** da57217bef05a090dbf4afc36a79522716974aff (atomic ledger/results publication)
**Ledger generation:** 4128 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 157.5595 | 94.701 | 95.546 | +6.26% | +0.40% | 0.72x | 6.6 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | SOL/USD | 57.58 | 67.248 | 55.960 | +0.26% | +0.03% | 2.11x | 1.7 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7887 | 65.068 | 72.968 | +7.64% | -0.82% | 0.62x | 12.7 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | OP/USD | 0.06338 | 56.327 | 48.928 | +3.04% | -0.11% | 1.80x | 6.3 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.74 | 45.902 | 55.873 | +0.47% | -0.59% | 0.30x | 4.9 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | PUMP/USD | 0.002474 | 44.517 | 46.602 | +2.36% | +0.16% | 0.71x | 8.1 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | TIA/USD | 0.2411 | 44.072 | 47.508 | +2.46% | -0.25% | 0.78x | 4.2 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | CAP/USD | 0.130008 | 43.233 | 43.123 | +1.52% | -0.04% | 1.03x | 6.1 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | MORPHO/USD | 1.35745 | 41.995 | 51.432 | +3.58% | -0.18% | 0.15x | 9.4 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | ATOM/USD | 0.9915 | 41.386 | 35.359 | +1.57% | +0.19% | 1.51x | 13.1 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | WLD/USD | 0.2075 | 41.347 | 31.463 | +0.44% | -0.14% | 2.06x | 9.6 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | MODERATE 51/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02642 | 40.599 | 35.316 | +0.49% | +0.72% | 1.17x | 3.8 | 2026-12-14T15:52:32.524753+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 95.546 | 157.5595 | +0.40% | 0.72x |
| 2 | TRUMP/USD | 72.968 | 0.7887 | -0.82% | 0.62x |
| 3 | SOL/USD | 55.960 | 57.58 | +0.03% | 2.11x |
| 4 | HYPE/USD | 55.873 | 61.74 | -0.59% | 0.30x |
| 5 | MORPHO/USD | 51.432 | 1.35745 | -0.18% | 0.15x |
| 6 | OP/USD | 48.928 | 0.06338 | -0.11% | 1.80x |
| 7 | TIA/USD | 47.508 | 0.2411 | -0.25% | 0.78x |
| 8 | PUMP/USD | 46.602 | 0.002474 | +0.16% | 0.71x |
| 9 | CAP/USD | 43.123 | 0.130008 | -0.04% | 1.03x |
| 10 | ATOM/USD | 35.359 | 0.9915 | +0.19% | 1.51x |
| 11 | XPL/USD | 35.316 | 0.02642 | +0.72% | 1.17x |
| 12 | WLD/USD | 31.463 | 0.2075 | -0.14% | 2.06x |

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

- Persisted scans: 4128; predictions: 39708; observations: 2497411.
- Matured sampled outcomes across 1/6/24/48h: 117854; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49326706429 · **Generation:** 4128 · **Legacy run:** 49326706429
**Main quote time:** 2026-12-14T15:52:40.253744+00:00 · **Legacy report time:** 2026-12-14T15:53:30.909594+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 157.5595 | 94.70 | +0.40% | 0.72x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | SOL/USD | 57.58 | 67.25 | +0.03% | 2.11x | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | TRUMP/USD | 0.7887 | 65.07 | -0.82% | 0.62x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 4 | OP/USD | 0.06338 | 56.33 | -0.11% | 1.80x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 5 | HYPE/USD | 61.74 | 45.90 | -0.59% | 0.30x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | PUMP/USD | 0.002474 | 44.52 | +0.16% | 0.71x | WEAK 42/100 | VERY_HIGH 75/100 | Watch |
| 7 | TIA/USD | 0.2411 | 44.07 | -0.25% | 0.78x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | CAP/USD | 0.130008 | 43.23 | -0.04% | 1.03x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | MORPHO/USD | 1.35745 | 42.00 | -0.18% | 0.15x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 10 | ATOM/USD | 0.9915 | 41.39 | +0.19% | 1.51x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 11 | WLD/USD | 0.2075 | 41.35 | -0.14% | 2.06x | MODERATE 51/100 | HIGH 66/100 | Watch |
| 12 | XPL/USD | 0.02642 | 40.60 | +0.72% | 1.17x | MODERATE 55/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00763 | 80.07 | +1.21% | 1.04x | 5863 | STRONG 70/100 | HIGH 68/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
