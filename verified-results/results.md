# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T07:12:52.921200+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46830367116
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** fbd32d9743129aa16cc9e9f2e16c42612ce98d0f (atomic ledger/results publication)
**Ledger generation:** 2698 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00928 | 86.999 | 79.970 | +7.66% | -1.59% | 20.45x | 10.8 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | CT/USD | 0.1464 | 85.055 | 65.819 | +8.85% | +0.89% | 2.48x | 20.5 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | XMR/USD | 396.91 | 74.786 | 62.054 | +2.25% | -0.19% | 2.37x | 17.4 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 4 | QNT/USD | 148.13 | 67.328 | 56.995 | +3.30% | -0.93% | 2.83x | 7.4 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CAP/USD | 0.095852 | 62.641 | 44.596 | +2.23% | +0.61% | 3.82x | 7.9 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0592403 | 59.468 | 58.309 | +0.95% | -0.27% | 1.25x | 0.0 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRX/USD | 0.290333 | 58.282 | 47.525 | +0.71% | -0.08% | 2.11x | 0.0 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.08054 | 49.542 | 35.781 | +0.39% | -0.25% | 4.55x | 6.2 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SPACE/USD | 0.00628 | 45.106 | 45.247 | +2.65% | +0.39% | 0.79x | 9.6 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | WIF/USD | 0.1374 | 37.516 | 30.350 | +0.44% | -0.58% | 2.01x | 7.3 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | XAUT/USD | 3600.6 | 33.023 | 36.415 | +0.31% | -0.10% | 0.71x | 0.3 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | SHX/USD | 0.003277 | 26.819 | 24.511 | +0.43% | +0.74% | 0.86x | 18.3 | 2026-12-02T07:12:43.990673+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 79.970 | 0.00928 | -1.59% | 20.45x |
| 2 | CT/USD | 65.819 | 0.1464 | +0.89% | 2.48x |
| 3 | XMR/USD | 62.054 | 396.91 | -0.19% | 2.37x |
| 4 | XDG/USD | 58.309 | 0.0592403 | -0.27% | 1.25x |
| 5 | QNT/USD | 56.995 | 148.13 | -0.93% | 2.83x |
| 6 | TRX/USD | 47.525 | 0.290333 | -0.08% | 2.11x |
| 7 | SPACE/USD | 45.247 | 0.00628 | +0.39% | 0.79x |
| 8 | CAP/USD | 44.596 | 0.095852 | +0.61% | 3.82x |
| 9 | XAUT/USD | 36.415 | 3600.6 | -0.10% | 0.71x |
| 10 | ALGO/USD | 35.781 | 0.08054 | -0.25% | 4.55x |
| 11 | WIF/USD | 30.350 | 0.1374 | -0.58% | 2.01x |
| 12 | SHX/USD | 24.511 | 0.003277 | +0.74% | 0.86x |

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

- Persisted scans: 2698; predictions: 24475; observations: 1635814.
- Matured sampled outcomes across 1/6/24/48h: 66486; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 287 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46830367116 · **Generation:** 2698 · **Legacy run:** 46830367116
**Main quote time:** 2026-12-02T07:12:52.921200+00:00 · **Legacy report time:** 2026-12-02T07:13:52.863311+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00928 | 87.00 | -1.59% | 20.45x | MODERATE 68/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | CT/USD ⭐ | 0.1464 | 85.05 | +0.89% | 2.48x | STRONG 98/100 | VERY_HIGH 79/100 | Watch |
| 3 | XMR/USD | 396.91 | 74.79 | -0.19% | 2.37x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 4 | QNT/USD | 148.13 | 67.33 | -0.93% | 2.83x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | CAP/USD ⭐ | 0.095852 | 62.64 | +0.61% | 3.82x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 6 | XDG/USD | 0.0592403 | 59.47 | -0.27% | 1.25x | WEAK 40/100 | HIGH 61/100 | Watch |
| 7 | TRX/USD | 0.290333 | 58.28 | -0.08% | 2.11x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 8 | ALGO/USD | 0.08054 | 49.54 | -0.25% | 4.55x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 9 | SPACE/USD | 0.00628 | 45.11 | +0.39% | 0.79x | MODERATE 53/100 | VERY_HIGH 74/100 | Watch |
| 10 | WIF/USD | 0.1374 | 37.52 | -0.58% | 2.01x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 11 | XAUT/USD | 3600.6 | 33.02 | -0.10% | 0.71x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | SHX/USD | 0.003277 | 26.82 | +0.74% | 0.86x | WEAK 38/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1464 | 68.41 | +0.89% | 2.48x | 1342 | STRONG 89/100 | VERY_HIGH 79/100 | Watch |
| 2 | CAP/USD ⭐ | 0.096077 | 63.24 | +0.61% | 3.82x | 7884 | STRONG 92/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** CT/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
