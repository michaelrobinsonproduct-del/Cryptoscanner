# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T08:30:34.823444+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49086889886
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b7240fc38daed8bb57c353a3b3d9b0a3eac2daf0 (atomic ledger/results publication)
**Ledger generation:** 3987 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAS/USD | 0.02448 | 79.602 | 74.778 | +9.87% | -0.69% | 1.83x | 16.4 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 23.733 | 73.034 | 79.175 | +6.58% | +0.08% | 0.35x | 7.6 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.39 | 69.014 | 77.465 | +3.54% | -0.90% | 0.61x | 3.3 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | UNI/USD | 3.9985 | 68.945 | 76.244 | +5.60% | -0.07% | 0.30x | 5.8 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | DOT/USD | 0.556 | 67.920 | 54.443 | +3.33% | -0.30% | 4.24x | 1.8 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 6 | ICNT/USD | 0.3092 | 63.429 | 70.041 | +9.18% | +0.32% | 0.18x | 19.3 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | ETH/USD | 1486.83 | 63.348 | 69.048 | +2.01% | -0.27% | 0.57x | 0.1 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ZEC/USD | 728.93 | 60.958 | 67.657 | +2.09% | -0.37% | 0.51x | 4.0 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XBT/USD | 48391.3 | 58.840 | 66.586 | +1.66% | -0.29% | 0.37x | 0.0 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | NEAR/USD | 2.5242 | 58.339 | 66.463 | +2.06% | -0.69% | 0.53x | 5.9 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0489 | 58.240 | 58.827 | +2.82% | -0.27% | 1.08x | 1.2 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XRP/USD | 0.78989 | 57.128 | 65.815 | +1.64% | -0.34% | 0.30x | 1.3 | 2026-12-13T08:30:29.219911+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 79.175 | 23.733 | +0.08% | 0.35x |
| 2 | HYPE/USD | 77.465 | 61.39 | -0.90% | 0.61x |
| 3 | UNI/USD | 76.244 | 3.9985 | -0.07% | 0.30x |
| 4 | KAS/USD | 74.778 | 0.02448 | -0.69% | 1.83x |
| 5 | ICNT/USD | 70.041 | 0.3092 | +0.32% | 0.18x |
| 6 | ETH/USD | 69.048 | 1486.83 | -0.27% | 0.57x |
| 7 | ZEC/USD | 67.657 | 728.93 | -0.37% | 0.51x |
| 8 | XBT/USD | 66.586 | 48391.3 | -0.29% | 0.37x |
| 9 | NEAR/USD | 66.463 | 2.5242 | -0.69% | 0.53x |
| 10 | XRP/USD | 65.815 | 0.78989 | -0.34% | 0.30x |
| 11 | XDG/USD | 58.827 | 0.0489 | -0.27% | 1.08x |
| 12 | DOT/USD | 54.443 | 0.556 | -0.30% | 4.24x |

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

- Persisted scans: 3987; predictions: 38072; observations: 2412530.
- Matured sampled outcomes across 1/6/24/48h: 111415; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 921 (sampled only; not a success-rate estimate).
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

**Writer:** 49086889886 · **Generation:** 3987 · **Legacy run:** 49086889886
**Main quote time:** 2026-12-13T08:30:34.823444+00:00 · **Legacy report time:** 2026-12-13T08:31:13.479954+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD | 0.02448 | 79.60 | -0.69% | 1.83x | MODERATE 55/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD | 23.733 | 73.03 | +0.08% | 0.35x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD | 61.39 | 69.01 | -0.90% | 0.61x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 4 | UNI/USD | 3.9985 | 68.94 | -0.07% | 0.30x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 5 | DOT/USD | 0.556 | 67.92 | -0.30% | 4.24x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 6 | ICNT/USD | 0.3092 | 63.43 | +0.32% | 0.18x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 7 | ETH/USD | 1486.83 | 63.35 | -0.27% | 0.57x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | ZEC/USD | 728.93 | 60.96 | -0.37% | 0.51x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | XBT/USD | 48391.3 | 58.84 | -0.29% | 0.37x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | NEAR/USD | 2.5242 | 58.34 | -0.69% | 0.53x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD | 0.0489 | 58.24 | -0.27% | 1.08x | WEAK 39/100 | HIGH 68/100 | Watch |
| 12 | XRP/USD | 0.78989 | 57.13 | -0.34% | 0.30x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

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
