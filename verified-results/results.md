# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T11:58:46.125625+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46259543536
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 81e0e6a22d998aa14c891eca7a3f02758f0a0063 (atomic ledger/results publication)
**Ledger generation:** 2297 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 9.16328 | 64.249 | 51.545 | +1.36% | -0.44% | 2.49x | 5.5 | 2026-11-29T11:58:40.206749+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05359 | 61.042 | 66.427 | +1.77% | -0.91% | 0.92x | 1.9 | 2026-11-29T11:58:40.206749+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.386e-06 | 54.118 | 39.712 | +0.30% | -0.12% | 5.99x | 11.8 | 2026-11-29T11:58:40.206749+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 4 | SENT/USD | 0.02529 | 35.525 | 30.766 | +0.31% | +0.81% | 1.07x | 5.1 | 2026-11-29T11:58:40.206749+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | CT/USD | 0.1307 | 33.041 | 39.810 | +3.48% | +0.31% | 0.17x | 30.8 | 2026-11-29T11:58:40.206749+00:00 | Not calibrated | WEAK 37/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | XDC/USD | 0.02522 | 31.831 | 28.571 | +0.48% | +0.84% | 0.91x | 11.9 | 2026-11-29T11:58:40.206749+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 66.427 | 0.05359 | -0.91% | 0.92x |
| 2 | LINK/USD | 51.545 | 9.16328 | -0.44% | 2.49x |
| 3 | CT/USD | 39.810 | 0.1307 | +0.31% | 0.17x |
| 4 | PEPE/USD | 39.712 | 3.386e-06 | -0.12% | 5.99x |
| 5 | SENT/USD | 30.766 | 0.02529 | +0.81% | 1.07x |
| 6 | XDC/USD | 28.571 | 0.02522 | +0.84% | 0.91x |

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

- Persisted scans: 2297; predictions: 20019; observations: 1391287.
- Matured sampled outcomes across 1/6/24/48h: 50668; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46259543536 · **Generation:** 2297 · **Legacy run:** 46259543536
**Main quote time:** 2026-11-29T11:58:46.125625+00:00 · **Legacy report time:** 2026-11-29T11:59:32.108074+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 9.16328 | 64.25 | -0.44% | 2.49x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.05359 | 61.04 | -0.91% | 0.92x | WEAK 36/100 | HIGH 68/100 | Watch |
| 3 | PEPE/USD | 3.386e-06 | 54.12 | -0.12% | 5.99x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 4 | SENT/USD ⭐ | 0.02529 | 35.53 | +0.81% | 1.07x | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 5 | CT/USD | 0.1307 | 33.04 | +0.31% | 0.17x | WEAK 37/100 | EXTREME 94/100 | Do nothing |
| 6 | XDC/USD | 0.02522 | 31.83 | +0.84% | 0.91x | WEAK 41/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.02529 | 34.65 | +0.81% | 1.07x | 5303 | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
