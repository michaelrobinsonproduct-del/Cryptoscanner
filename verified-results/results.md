# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T21:09:49.020437+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50679176073
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3a26f58d2f0e08a829349c45c498884ba1a69d82 (atomic ledger/results publication)
**Ledger generation:** 4818 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11167 | 104.373 | 88.963 | +6.88% | +1.04% | 2.02x | 8.1 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 31.943 | 96.813 | 94.834 | +11.79% | -0.64% | 1.52x | 10.3 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 3 | PROS/USD | 0.6588 | 76.445 | 75.427 | +9.73% | +0.23% | 0.99x | 4.5 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.5313 | 73.382 | 59.259 | +4.70% | -0.18% | 2.99x | 15.7 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04108 | 71.673 | 78.578 | +5.31% | -0.15% | 0.38x | 2.4 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 3.8519 | 67.857 | 73.737 | +7.13% | -0.02% | 0.42x | 10.7 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | XMR/USD | 387.22 | 60.425 | 64.173 | +1.81% | +0.35% | 0.45x | 7.0 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HYPE/USD | 67.43 | 55.195 | 63.413 | +1.41% | -0.27% | 0.31x | 3.0 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LINK/USD | 7.92693 | 46.751 | 46.849 | +0.32% | -0.19% | 1.09x | 4.7 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | PONS/USD | 0.1547 | 40.438 | 29.717 | +0.59% | +0.19% | 1.98x | 12.9 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | MODERATE 50/100 | HIGH 66/100 | Watch | WATCH |
| 11 | VET/USD | 0.004615 | 37.255 | 32.123 | +1.16% | +0.48% | 1.27x | 17.4 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | MODERATE 49/100 | HIGH 66/100 | Watch | WATCH |
| 12 | LUNA/USD | 3.798e-05 | 22.526 | 29.732 | +0.93% | +0.08% | 0.24x | 15.8 | 2026-12-20T21:09:43.545048+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.834 | 31.943 | -0.64% | 1.52x |
| 2 | ALGO/USD | 88.963 | 0.11167 | +1.04% | 2.02x |
| 3 | NIGHT/USD | 78.578 | 0.04108 | -0.15% | 0.38x |
| 4 | PROS/USD | 75.427 | 0.6588 | +0.23% | 0.99x |
| 5 | PIEVERSE/USD | 73.737 | 3.8519 | -0.02% | 0.42x |
| 6 | XMR/USD | 64.173 | 387.22 | +0.35% | 0.45x |
| 7 | HYPE/USD | 63.413 | 67.43 | -0.27% | 0.31x |
| 8 | PEARL/USD | 59.259 | 1.5313 | -0.18% | 2.99x |
| 9 | LINK/USD | 46.849 | 7.92693 | -0.19% | 1.09x |
| 10 | VET/USD | 32.123 | 0.004615 | +0.48% | 1.27x |
| 11 | LUNA/USD | 29.732 | 3.798e-05 | +0.08% | 0.24x |
| 12 | PONS/USD | 29.717 | 0.1547 | +0.19% | 1.98x |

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

- Persisted scans: 4818; predictions: 47407; observations: 2911200.
- Matured sampled outcomes across 1/6/24/48h: 140012; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50679176073 · **Generation:** 4818 · **Legacy run:** 50679176073
**Main quote time:** 2026-12-20T21:09:49.020437+00:00 · **Legacy report time:** 2026-12-20T21:10:31.844719+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11167 | 104.37 | +1.04% | 2.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 31.943 | 96.81 | -0.64% | 1.52x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 3 | PROS/USD | 0.6588 | 76.44 | +0.23% | 0.99x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 4 | PEARL/USD | 1.5313 | 73.38 | -0.18% | 2.99x | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |
| 5 | NIGHT/USD | 0.04108 | 71.67 | -0.15% | 0.38x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 6 | PIEVERSE/USD | 3.8519 | 67.86 | -0.02% | 0.42x | WEAK 34/100 | EXTREME 87/100 | Do nothing |
| 7 | XMR/USD | 387.22 | 60.42 | +0.35% | 0.45x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 8 | HYPE/USD | 67.43 | 55.20 | -0.27% | 0.31x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LINK/USD | 7.92693 | 46.75 | -0.19% | 1.09x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | PONS/USD ⭐ | 0.1547 | 40.44 | +0.19% | 1.98x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 11 | VET/USD ⭐ | 0.004615 | 37.25 | +0.48% | 1.27x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 12 | LUNA/USD | 3.798e-05 | 22.53 | +0.08% | 0.24x | WEAK 26/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11179 | 88.99 | +0.69% | 2.35x | 9070 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VET/USD ⭐ | 0.004615 | 42.46 | +0.72% | 1.91x | 2532 | STRONG 71/100 | HIGH 66/100 | Watch |
| 3 | PONS/USD ⭐ | 0.1547 | 37.92 | +0.45% | 2.05x | 4901 | STRONG 84/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, PONS/USD, VET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
