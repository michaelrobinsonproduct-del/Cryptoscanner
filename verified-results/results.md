# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T12:19:24.171056+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46416716129
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 5fa62e30b5f49d88e76cbb4881c70d87ec705b95 (atomic ledger/results publication)
**Ledger generation:** 2443 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 760.62 | 75.680 | 62.805 | +1.36% | -0.42% | 2.79x | 3.4 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SKY/USD | 0.04945 | 72.244 | 67.558 | +5.55% | +0.29% | 1.33x | 10.1 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |
| 3 | XDG/USD | 0.057814 | 70.721 | 58.614 | +0.66% | -0.04% | 2.23x | 2.0 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | USELESS/USD | 0.0785 | 63.560 | 69.307 | +8.64% | -1.02% | 0.94x | 21.6 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | WEAK 27/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | SYRUP/USD | 0.07205 | 57.492 | 58.219 | +4.86% | +0.27% | 0.79x | 13.9 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | XLM/USD | 0.122523 | 54.007 | 48.459 | +0.42% | -0.10% | 1.60x | 0.1 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.48e-06 | 50.092 | 43.053 | +0.26% | -0.32% | 1.86x | 2.9 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CC/USD | 0.0746 | 49.754 | 35.223 | +0.34% | -0.09% | 4.19x | 4.0 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 9 | DOT/USD | 0.6416 | 45.198 | 43.911 | +1.73% | -0.17% | 1.21x | 1.6 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | SENT/USD | 0.023962 | 43.813 | 31.938 | +0.44% | +1.27% | 1.55x | 3.8 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 11 | AAVE/USD | 92.17 | 30.223 | 37.444 | +0.61% | +0.02% | 0.27x | 5.4 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | DRV/USD | 0.37252 | 26.646 | 32.645 | +0.38% | -0.72% | 0.76x | 9.1 | 2026-11-30T12:19:17.471408+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 69.307 | 0.0785 | -1.02% | 0.94x |
| 2 | SKY/USD | 67.558 | 0.04945 | +0.29% | 1.33x |
| 3 | ZEC/USD | 62.805 | 760.62 | -0.42% | 2.79x |
| 4 | XDG/USD | 58.614 | 0.057814 | -0.04% | 2.23x |
| 5 | SYRUP/USD | 58.219 | 0.07205 | +0.27% | 0.79x |
| 6 | XLM/USD | 48.459 | 0.122523 | -0.10% | 1.60x |
| 7 | DOT/USD | 43.911 | 0.6416 | -0.17% | 1.21x |
| 8 | PEPE/USD | 43.053 | 3.48e-06 | -0.32% | 1.86x |
| 9 | AAVE/USD | 37.444 | 92.17 | +0.02% | 0.27x |
| 10 | CC/USD | 35.223 | 0.0746 | -0.09% | 4.19x |
| 11 | DRV/USD | 32.645 | 0.37252 | -0.72% | 0.76x |
| 12 | SENT/USD | 31.938 | 0.023962 | +1.27% | 1.55x |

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

- Persisted scans: 2443; predictions: 21659; observations: 1480193.
- Matured sampled outcomes across 1/6/24/48h: 55914; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46416716129 · **Generation:** 2443 · **Legacy run:** 46416716129
**Main quote time:** 2026-11-30T12:19:24.171056+00:00 · **Legacy report time:** 2026-11-30T12:20:17.429591+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 760.62 | 75.68 | -0.42% | 2.79x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | SKY/USD ⭐ | 0.04945 | 72.24 | +0.29% | 1.33x | STRONG 86/100 | HIGH 66/100 | Watch |
| 3 | XDG/USD ⭐ | 0.057814 | 70.72 | -0.04% | 2.23x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | USELESS/USD | 0.0785 | 63.56 | -1.02% | 0.94x | WEAK 27/100 | EXTREME 89/100 | Do nothing |
| 5 | SYRUP/USD | 0.07205 | 57.49 | +0.27% | 0.79x | MODERATE 54/100 | VERY_HIGH 80/100 | Watch |
| 6 | XLM/USD ⭐ | 0.122523 | 54.01 | -0.10% | 1.60x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 3.48e-06 | 50.09 | -0.32% | 1.86x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 8 | CC/USD | 0.0746 | 49.75 | -0.09% | 4.19x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 9 | DOT/USD ⭐ | 0.6416 | 45.20 | -0.17% | 1.21x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 10 | SENT/USD | 0.023962 | 43.81 | +1.27% | 1.55x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 11 | AAVE/USD | 92.17 | 30.22 | +0.02% | 0.27x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 12 | DRV/USD | 0.37252 | 26.65 | -0.72% | 0.76x | WEAK 18/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04934 | 84.40 | +1.11% | 1.48x | 4499 | STRONG 97/100 | HIGH 60/100 | Watch |
| 2 | XDG/USD ⭐ | 0.05783 | 65.50 | +0.08% | 2.34x | 7865 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | DOT/USD ⭐ | 0.6415 | 58.43 | +0.39% | 1.32x | 8183 | STRONG 84/100 | HIGH 60/100 | Watch |
| 4 | XLM/USD ⭐ | 0.122609 | 47.85 | +0.12% | 1.58x | 8087 | MODERATE 69/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SKY/USD, XDG/USD, XLM/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
