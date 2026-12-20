# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T21:00:32.256062+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50677863918
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 17e804c59806af18d49c70edc83f13d7b10d6d0f (atomic ledger/results publication)
**Ledger generation:** 4817 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11093 | 103.676 | 86.412 | +6.17% | +0.45% | 9.38x | 9.0 | 2026-12-20T21:00:26.301109+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 31.948 | 101.909 | 94.522 | +11.80% | -0.33% | 1.91x | 11.0 | 2026-12-20T21:00:26.301109+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.5372 | 78.183 | 67.355 | +5.11% | -0.28% | 2.22x | 5.2 | 2026-12-20T21:00:26.301109+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6572 | 69.731 | 70.808 | +9.46% | -0.17% | 0.98x | 13.7 | 2026-12-20T21:00:26.301109+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.0409 | 69.519 | 75.390 | +4.84% | +0.10% | 0.36x | 2.4 | 2026-12-20T21:00:26.301109+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.8579 | 69.093 | 74.774 | +7.30% | -0.08% | 0.47x | 8.6 | 2026-12-20T21:00:26.301109+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | XMR/USD | 386.47 | 56.303 | 61.488 | +1.61% | +0.31% | 0.33x | 9.6 | 2026-12-20T21:00:26.301109+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HYPE/USD | 67.26 | 50.821 | 61.619 | +1.16% | -0.78% | 0.31x | 3.0 | 2026-12-20T21:00:26.301109+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LINK/USD | 7.94157 | 50.681 | 47.221 | +0.50% | -0.14% | 1.41x | 7.0 | 2026-12-20T21:00:26.301109+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 10 | VET/USD | 0.004589 | 30.475 | 29.156 | +0.59% | +0.37% | 0.95x | 15.3 | 2026-12-20T21:00:26.301109+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | GEN/USD | 0.0245 | 22.740 | 35.806 | +2.30% | -1.69% | 0.54x | 24.5 | 2026-12-20T21:00:26.301109+00:00 | Not calibrated | WEAK 6/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.522 | 31.948 | -0.33% | 1.91x |
| 2 | ALGO/USD | 86.412 | 0.11093 | +0.45% | 9.38x |
| 3 | NIGHT/USD | 75.390 | 0.0409 | +0.10% | 0.36x |
| 4 | PIEVERSE/USD | 74.774 | 3.8579 | -0.08% | 0.47x |
| 5 | PROS/USD | 70.808 | 0.6572 | -0.17% | 0.98x |
| 6 | PEARL/USD | 67.355 | 1.5372 | -0.28% | 2.22x |
| 7 | HYPE/USD | 61.619 | 67.26 | -0.78% | 0.31x |
| 8 | XMR/USD | 61.488 | 386.47 | +0.31% | 0.33x |
| 9 | LINK/USD | 47.221 | 7.94157 | -0.14% | 1.41x |
| 10 | GEN/USD | 35.806 | 0.0245 | -1.69% | 0.54x |
| 11 | VET/USD | 29.156 | 0.004589 | +0.37% | 0.95x |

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

- Persisted scans: 4817; predictions: 47395; observations: 2910597.
- Matured sampled outcomes across 1/6/24/48h: 139977; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50677863918 · **Generation:** 4817 · **Legacy run:** 50677863918
**Main quote time:** 2026-12-20T21:00:32.256062+00:00 · **Legacy report time:** 2026-12-20T21:01:02.000587+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11093 | 103.68 | +0.45% | 9.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 31.948 | 101.91 | -0.33% | 1.91x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 3 | PEARL/USD | 1.5372 | 78.18 | -0.28% | 2.22x | MODERATE 69/100 | HIGH 66/100 | Watch |
| 4 | PROS/USD | 0.6572 | 69.73 | -0.17% | 0.98x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 5 | NIGHT/USD | 0.0409 | 69.52 | +0.10% | 0.36x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 6 | PIEVERSE/USD | 3.8579 | 69.09 | -0.08% | 0.47x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 7 | XMR/USD | 386.47 | 56.30 | +0.31% | 0.33x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | HYPE/USD | 67.26 | 50.82 | -0.78% | 0.31x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LINK/USD | 7.94157 | 50.68 | -0.14% | 1.41x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 10 | VET/USD | 0.004589 | 30.47 | +0.37% | 0.95x | WEAK 40/100 | VERY_HIGH 73/100 | Watch |
| 11 | GEN/USD | 0.0245 | 22.74 | -1.69% | 0.54x | WEAK 6/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11085 | 89.97 | +0.45% | 9.38x | 9054 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
