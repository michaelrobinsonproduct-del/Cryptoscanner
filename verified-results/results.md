# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T17:13:27.744021+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46932022414
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 4721808fbeb3f833478389aefd47077dff9b0f6f (atomic ledger/results publication)
**Ledger generation:** 2755 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.09733 | 77.087 | 59.894 | +5.26% | +1.64% | 1.90x | 26.8 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | BILL/USD | 0.00477 | 76.321 | 71.071 | +11.87% | +1.54% | 0.75x | 10.5 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | SENT/USD | 0.02698 | 69.338 | 67.528 | +5.21% | -0.44% | 1.40x | 0.7 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | TAO/USD | 182.7746 | 64.434 | 51.301 | +0.63% | -0.37% | 4.97x | 5.7 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | QNT/USD | 147.76 | 54.811 | 58.184 | +3.04% | -0.51% | 0.92x | 4.7 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.07776 | 54.596 | 57.941 | +3.67% | -0.27% | 0.80x | 6.4 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | MON/USD | 0.00886 | 51.940 | 52.177 | +2.78% | -0.56% | 1.26x | 22.6 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | UNI/USD | 4.8374 | 50.583 | 38.425 | +0.53% | -0.57% | 10.64x | 3.5 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 9 | TRX/USD | 0.29092 | 43.977 | 45.003 | +0.92% | -0.02% | 0.91x | 0.9 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | WEAK 27/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | CSPR/USD | 0.0017224 | 37.580 | 40.140 | +1.63% | -0.25% | 0.87x | 4.1 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | PAXG/USD | 3630.66 | 35.918 | 43.902 | +1.19% | -0.08% | 0.24x | 0.6 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | PENGU/USD | 0.004471 | 34.105 | 36.807 | +1.09% | -0.27% | 0.86x | 4.5 | 2026-12-02T17:13:18.782376+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BILL/USD | 71.071 | 0.00477 | +1.54% | 0.75x |
| 2 | SENT/USD | 67.528 | 0.02698 | -0.44% | 1.40x |
| 3 | USELESS/USD | 59.894 | 0.09733 | +1.64% | 1.90x |
| 4 | QNT/USD | 58.184 | 147.76 | -0.51% | 0.92x |
| 5 | CC/USD | 57.941 | 0.07776 | -0.27% | 0.80x |
| 6 | MON/USD | 52.177 | 0.00886 | -0.56% | 1.26x |
| 7 | TAO/USD | 51.301 | 182.7746 | -0.37% | 4.97x |
| 8 | TRX/USD | 45.003 | 0.29092 | -0.02% | 0.91x |
| 9 | PAXG/USD | 43.902 | 3630.66 | -0.08% | 0.24x |
| 10 | CSPR/USD | 40.140 | 0.0017224 | -0.25% | 0.87x |
| 11 | UNI/USD | 38.425 | 4.8374 | -0.57% | 10.64x |
| 12 | PENGU/USD | 36.807 | 0.004471 | -0.27% | 0.86x |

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

- Persisted scans: 2755; predictions: 25126; observations: 1670639.
- Matured sampled outcomes across 1/6/24/48h: 69126; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 327 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46932022414 · **Generation:** 2755 · **Legacy run:** 46932022414
**Main quote time:** 2026-12-02T17:13:27.744021+00:00 · **Legacy report time:** 2026-12-02T17:14:26.905554+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.09733 | 77.09 | +1.64% | 1.90x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 2 | BILL/USD | 0.00477 | 76.32 | +1.54% | 0.75x | MODERATE 63/100 | VERY_HIGH 80/100 | Watch |
| 3 | SENT/USD | 0.02698 | 69.34 | -0.44% | 1.40x | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |
| 4 | TAO/USD | 182.7746 | 64.43 | -0.37% | 4.97x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | QNT/USD | 147.76 | 54.81 | -0.51% | 0.92x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 6 | CC/USD | 0.07776 | 54.60 | -0.27% | 0.80x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | MON/USD | 0.00886 | 51.94 | -0.56% | 1.26x | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | UNI/USD | 4.8374 | 50.58 | -0.57% | 10.64x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 9 | TRX/USD | 0.29092 | 43.98 | -0.02% | 0.91x | WEAK 27/100 | HIGH 68/100 | Do nothing |
| 10 | CSPR/USD | 0.0017224 | 37.58 | -0.25% | 0.87x | WEAK 24/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | PAXG/USD | 3630.66 | 35.92 | -0.08% | 0.24x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | PENGU/USD | 0.004471 | 34.10 | -0.27% | 0.86x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.09725 | 82.42 | +1.64% | 1.90x | 3276 | STRONG 91/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
