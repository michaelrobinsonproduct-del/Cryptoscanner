# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T18:48:53.852612+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46296941557
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 80f8c4af7254230664bbf1f5bb3e5f150368c695 (atomic ledger/results publication)
**Ledger generation:** 2339 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZRO/USD | 1.147 | 89.635 | 72.430 | +8.21% | +0.44% | 17.24x | 17.5 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | STRONG 95/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.523e-06 | 88.692 | 74.260 | +4.35% | -0.11% | 5.51x | 2.8 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 72.43 | 87.780 | 73.677 | +2.77% | -0.18% | 5.28x | 1.4 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 748.94 | 87.010 | 82.914 | +4.13% | -0.70% | 1.76x | 2.0 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 60569.3 | 83.768 | 69.695 | +2.10% | -0.19% | 11.22x | 0.0 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 66.17 | 83.612 | 91.993 | +5.50% | -0.33% | 0.33x | 3.0 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.0548 | 83.516 | 82.534 | +4.06% | -0.54% | 1.37x | 1.8 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1162 | 83.464 | 71.594 | +9.21% | +3.49% | 0.44x | 8.6 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | STRONG 72/100 | EXTREME 92/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1669.97 | 79.121 | 64.599 | +1.45% | -0.10% | 5.81x | 1.1 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.002706 | 76.637 | 74.162 | +6.58% | -0.15% | 1.32x | 11.1 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | TAO/USD | 187.0644 | 75.846 | 71.235 | +2.89% | -0.29% | 1.61x | 5.9 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SYRUP/USD | 0.06999 | 70.157 | 69.079 | +6.97% | +0.50% | 0.86x | 14.3 | 2026-11-29T18:48:46.206716+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 91.993 | 66.17 | -0.33% | 0.33x |
| 2 | ZEC/USD | 82.914 | 748.94 | -0.70% | 1.76x |
| 3 | NIGHT/USD | 82.534 | 0.0548 | -0.54% | 1.37x |
| 4 | PEPE/USD | 74.260 | 3.523e-06 | -0.11% | 5.51x |
| 5 | PUMP/USD | 74.162 | 0.002706 | -0.15% | 1.32x |
| 6 | SOL/USD | 73.677 | 72.43 | -0.18% | 5.28x |
| 7 | ZRO/USD | 72.430 | 1.147 | +0.44% | 17.24x |
| 8 | PONS/USD | 71.594 | 0.1162 | +3.49% | 0.44x |
| 9 | TAO/USD | 71.235 | 187.0644 | -0.29% | 1.61x |
| 10 | XBT/USD | 69.695 | 60569.3 | -0.19% | 11.22x |
| 11 | SYRUP/USD | 69.079 | 0.06999 | +0.50% | 0.86x |
| 12 | ETH/USD | 64.599 | 1669.97 | -0.10% | 5.81x |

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

- Persisted scans: 2339; predictions: 20481; observations: 1416865.
- Matured sampled outcomes across 1/6/24/48h: 51943; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 169 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46296941557 · **Generation:** 2339 · **Legacy run:** 46296941557
**Main quote time:** 2026-11-29T18:48:53.852612+00:00 · **Legacy report time:** 2026-11-29T18:49:43.226068+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZRO/USD | 1.147 | 89.63 | +0.44% | 17.24x | STRONG 95/100 | HIGH 66/100 | Consider small entry |
| 2 | PEPE/USD | 3.523e-06 | 88.69 | -0.11% | 5.51x | STRONG 74/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD | 72.43 | 87.78 | -0.18% | 5.28x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 748.94 | 87.01 | -0.70% | 1.76x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 60569.3 | 83.77 | -0.19% | 11.22x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 66.17 | 83.61 | -0.33% | 0.33x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 7 | NIGHT/USD | 0.0548 | 83.52 | -0.54% | 1.37x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | PONS/USD | 0.1162 | 83.46 | +3.49% | 0.44x | STRONG 72/100 | EXTREME 92/100 | Do nothing |
| 9 | ETH/USD | 1669.97 | 79.12 | -0.10% | 5.81x | STRONG 70/100 | HIGH 61/100 | Watch |
| 10 | PUMP/USD | 0.002706 | 76.64 | -0.15% | 1.32x | MODERATE 53/100 | VERY_HIGH 72/100 | Watch |
| 11 | TAO/USD | 187.0644 | 75.85 | -0.29% | 1.61x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | SYRUP/USD | 0.06999 | 70.16 | +0.50% | 0.86x | MODERATE 60/100 | VERY_HIGH 80/100 | Watch |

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
