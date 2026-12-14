# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T07:06:26.320244+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49231447590
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7ae2838bf5926a60cf1c4f2cee0656bee9beee45 (atomic ledger/results publication)
**Ledger generation:** 4081 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1486.85 | 72.546 | 62.631 | +1.21% | -0.01% | 1.99x | 1.6 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.5202 | 62.974 | 57.946 | +0.56% | +0.08% | 1.46x | 2.0 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LINK/USD | 7.32383 | 61.617 | 47.371 | +1.61% | -0.15% | 7.58x | 2.3 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | MON/USD | 0.00756 | 57.794 | 68.502 | +11.83% | -1.94% | 0.90x | 26.5 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 5 | UNI/USD | 4.0474 | 55.909 | 52.871 | +2.32% | -0.25% | 1.43x | 3.7 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SOL/USD | 58 | 51.947 | 61.085 | +0.99% | -0.24% | 0.21x | 1.7 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | VVV/USD | 23.609 | 50.081 | 39.032 | +0.54% | -0.79% | 4.99x | 8.9 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XPL/USD | 0.02715 | 47.351 | 52.090 | +3.27% | +0.22% | 0.41x | 7.4 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | XDC/USD | 0.02493 | 46.439 | 54.593 | +4.18% | +0.24% | 0.06x | 12.0 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0481191 | 45.292 | 39.456 | +0.53% | -0.28% | 1.72x | 2.5 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.03842 | 40.771 | 45.979 | +1.00% | -0.10% | 0.53x | 2.6 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.277278 | 39.086 | 36.642 | +0.39% | -0.04% | 1.27x | 1.2 | 2026-12-14T07:06:19.644109+00:00 | Not calibrated | WEAK 30/100 | HIGH 66/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 68.502 | 0.00756 | -1.94% | 0.90x |
| 2 | ETH/USD | 62.631 | 1486.85 | -0.01% | 1.99x |
| 3 | SOL/USD | 61.085 | 58 | -0.24% | 0.21x |
| 4 | NEAR/USD | 57.946 | 2.5202 | +0.08% | 1.46x |
| 5 | XDC/USD | 54.593 | 0.02493 | +0.24% | 0.06x |
| 6 | UNI/USD | 52.871 | 4.0474 | -0.25% | 1.43x |
| 7 | XPL/USD | 52.090 | 0.02715 | +0.22% | 0.41x |
| 8 | LINK/USD | 47.371 | 7.32383 | -0.15% | 7.58x |
| 9 | NIGHT/USD | 45.979 | 0.03842 | -0.10% | 0.53x |
| 10 | XDG/USD | 39.456 | 0.0481191 | -0.28% | 1.72x |
| 11 | VVV/USD | 39.032 | 23.609 | -0.79% | 4.99x |
| 12 | TRX/USD | 36.642 | 0.277278 | -0.04% | 1.27x |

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

- Persisted scans: 4081; predictions: 39170; observations: 2469118.
- Matured sampled outcomes across 1/6/24/48h: 116035; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49231447590 · **Generation:** 4081 · **Legacy run:** 49231447590
**Main quote time:** 2026-12-14T07:06:26.320244+00:00 · **Legacy report time:** 2026-12-14T07:07:19.699581+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1486.85 | 72.55 | -0.01% | 1.99x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 2.5202 | 62.97 | +0.08% | 1.46x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD | 7.32383 | 61.62 | -0.15% | 7.58x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | MON/USD | 0.00756 | 57.79 | -1.94% | 0.90x | WEAK 24/100 | VERY_HIGH 84/100 | Do nothing |
| 5 | UNI/USD | 4.0474 | 55.91 | -0.25% | 1.43x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 6 | SOL/USD | 58 | 51.95 | -0.24% | 0.21x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | VVV/USD | 23.609 | 50.08 | -0.79% | 4.99x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | XPL/USD | 0.02715 | 47.35 | +0.22% | 0.41x | MODERATE 54/100 | VERY_HIGH 75/100 | Watch |
| 9 | XDC/USD | 0.02493 | 46.44 | +0.24% | 0.06x | MODERATE 48/100 | EXTREME 88/100 | Do nothing |
| 10 | XDG/USD | 0.0481191 | 45.29 | -0.28% | 1.72x | WEAK 43/100 | HIGH 61/100 | Watch |
| 11 | NIGHT/USD | 0.03842 | 40.77 | -0.10% | 0.53x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.277278 | 39.09 | -0.04% | 1.27x | WEAK 30/100 | HIGH 66/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
