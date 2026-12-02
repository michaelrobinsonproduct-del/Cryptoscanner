# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T21:29:25.579908+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46974007636
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 54449a39f35f2b594446445fff0093545efe5e5c (atomic ledger/results publication)
**Ledger generation:** 2779 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 0.8336 | 77.355 | 59.755 | +5.52% | +0.52% | 3.82x | 22.8 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | STRONG 84/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | MON/USD | 0.00912 | 76.776 | 74.062 | +5.80% | +0.00% | 1.27x | 22.0 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.2903 | 76.150 | 84.340 | +4.52% | -0.60% | 0.48x | 4.6 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.10145 | 67.303 | 71.430 | +9.71% | +0.83% | 0.17x | 22.7 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6707 | 57.792 | 53.322 | +0.51% | -0.10% | 1.50x | 3.0 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 6 | FIGHT/USD | 0.02602 | 57.300 | 64.558 | +4.04% | -0.30% | 0.43x | 27.0 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3648.2 | 57.263 | 44.355 | +1.64% | -0.05% | 2.31x | 0.3 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1224 | 55.127 | 63.449 | +5.79% | -1.21% | 0.77x | 16.4 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | WEAK 28/100 | EXTREME 90/100 | Do nothing | WATCH |
| 9 | SENT/USD | 0.026608 | 50.982 | 57.333 | +3.76% | -0.25% | 0.49x | 1.1 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | WEAK 30/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | AUD/USD | 0.66414 | 50.778 | 35.785 | +0.27% | -0.00% | 7.12x | 1.8 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 11 | TAO/USD | 184.7495 | 49.109 | 57.691 | +1.72% | -0.20% | 0.24x | 9.3 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SPX/USD | 0.2776 | 41.734 | 28.353 | +0.40% | -0.32% | 14.69x | 10.8 | 2026-12-02T21:29:17.278650+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 84.340 | 3.2903 | -0.60% | 0.48x |
| 2 | MON/USD | 74.062 | 0.00912 | +0.00% | 1.27x |
| 3 | USELESS/USD | 71.430 | 0.10145 | +0.83% | 0.17x |
| 4 | FIGHT/USD | 64.558 | 0.02602 | -0.30% | 0.43x |
| 5 | PONS/USD | 63.449 | 0.1224 | -1.21% | 0.77x |
| 6 | RIVER/USD | 59.755 | 0.8336 | +0.52% | 3.82x |
| 7 | TAO/USD | 57.691 | 184.7495 | -0.20% | 0.24x |
| 8 | SENT/USD | 57.333 | 0.026608 | -0.25% | 0.49x |
| 9 | SUI/USD | 53.322 | 0.6707 | -0.10% | 1.50x |
| 10 | XAUT/USD | 44.355 | 3648.2 | -0.05% | 2.31x |
| 11 | AUD/USD | 35.785 | 0.66414 | -0.00% | 7.12x |
| 12 | SPX/USD | 28.353 | 0.2776 | -0.32% | 14.69x |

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

- Persisted scans: 2779; predictions: 25414; observations: 1685279.
- Matured sampled outcomes across 1/6/24/48h: 70294; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 348 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46974007636 · **Generation:** 2779 · **Legacy run:** 46974007636
**Main quote time:** 2026-12-02T21:29:25.579908+00:00 · **Legacy report time:** 2026-12-02T21:30:20.481170+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 0.8336 | 77.36 | +0.52% | 3.82x | STRONG 94/100 | VERY_HIGH 72/100 | Watch |
| 2 | MON/USD | 0.00912 | 76.78 | +0.00% | 1.27x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 3 | NEAR/USD | 3.2903 | 76.15 | -0.60% | 0.48x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 4 | USELESS/USD | 0.10145 | 67.30 | +0.83% | 0.17x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 5 | SUI/USD | 0.6707 | 57.79 | -0.10% | 1.50x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 6 | FIGHT/USD | 0.02602 | 57.30 | -0.30% | 0.43x | WEAK 24/100 | EXTREME 88/100 | Do nothing |
| 7 | XAUT/USD | 3648.2 | 57.26 | -0.05% | 2.31x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 8 | PONS/USD | 0.1224 | 55.13 | -1.21% | 0.77x | WEAK 28/100 | EXTREME 90/100 | Do nothing |
| 9 | SENT/USD | 0.026608 | 50.98 | -0.25% | 0.49x | WEAK 30/100 | EXTREME 88/100 | Do nothing |
| 10 | AUD/USD | 0.66414 | 50.78 | -0.00% | 7.12x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 11 | TAO/USD | 184.7495 | 49.11 | -0.20% | 0.24x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SPX/USD | 0.2776 | 41.73 | -0.32% | 14.69x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 0.829 | 75.57 | +0.72% | 2.17x | 2310 | STRONG 93/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
