# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T03:11:17.324751+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49202754923
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cdadd89a329693ae1e22ad0071422b9825681f01 (atomic ledger/results publication)
**Ledger generation:** 4065 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5346 | 73.811 | 61.187 | +1.14% | -0.11% | 2.32x | 3.5 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09514 | 70.225 | 55.225 | +2.36% | +0.00% | 8.01x | 8.4 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 3 | UNI/USD | 4.0116 | 63.363 | 49.769 | +1.41% | -0.28% | 2.59x | 6.5 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04155 | 61.950 | 62.561 | +8.18% | +0.27% | 0.81x | 33.7 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | SOL/USD | 57.79 | 59.536 | 58.523 | +0.63% | -0.02% | 1.11x | 1.7 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0482368 | 58.096 | 44.473 | +0.78% | -0.28% | 2.93x | 0.5 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TIA/USD | 0.243 | 56.805 | 51.901 | +3.27% | -0.65% | 1.82x | 4.1 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | LTC/USD | 40.37 | 54.450 | 56.241 | +0.87% | -0.25% | 0.94x | 5.0 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | NIGHT/USD | 0.03862 | 52.228 | 46.720 | +1.52% | +0.71% | 1.20x | 5.2 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 10 | CC/USD | 0.0723 | 51.323 | 49.113 | +3.09% | -0.04% | 1.24x | 12.5 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1478.33 | 48.955 | 58.770 | +0.63% | -0.48% | 0.26x | 1.2 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.5693 | 46.482 | 46.038 | +2.34% | +0.19% | 0.95x | 5.3 | 2026-12-14T03:11:11.197825+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 62.561 | 0.04155 | +0.27% | 0.81x |
| 2 | NEAR/USD | 61.187 | 2.5346 | -0.11% | 2.32x |
| 3 | ETH/USD | 58.770 | 1478.33 | -0.48% | 0.26x |
| 4 | SOL/USD | 58.523 | 57.79 | -0.02% | 1.11x |
| 5 | LTC/USD | 56.241 | 40.37 | -0.25% | 0.94x |
| 6 | ALGO/USD | 55.225 | 0.09514 | +0.00% | 8.01x |
| 7 | TIA/USD | 51.901 | 0.243 | -0.65% | 1.82x |
| 8 | UNI/USD | 49.769 | 4.0116 | -0.28% | 2.59x |
| 9 | CC/USD | 49.113 | 0.0723 | -0.04% | 1.24x |
| 10 | NIGHT/USD | 46.720 | 0.03862 | +0.71% | 1.20x |
| 11 | DOT/USD | 46.038 | 0.5693 | +0.19% | 0.95x |
| 12 | XDG/USD | 44.473 | 0.0482368 | -0.28% | 2.93x |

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

- Persisted scans: 4065; predictions: 38978; observations: 2459486.
- Matured sampled outcomes across 1/6/24/48h: 115275; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49202754923 · **Generation:** 4065 · **Legacy run:** 49202754923
**Main quote time:** 2026-12-14T03:11:17.324751+00:00 · **Legacy report time:** 2026-12-14T03:12:11.601509+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.5346 | 73.81 | -0.11% | 2.32x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD | 0.09514 | 70.22 | +0.00% | 8.01x | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | UNI/USD | 4.0116 | 63.36 | -0.28% | 2.59x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD | 0.04155 | 61.95 | +0.27% | 0.81x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 5 | SOL/USD | 57.79 | 59.54 | -0.02% | 1.11x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | XDG/USD | 0.0482368 | 58.10 | -0.28% | 2.93x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | TIA/USD | 0.243 | 56.81 | -0.65% | 1.82x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 8 | LTC/USD | 40.37 | 54.45 | -0.25% | 0.94x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 9 | NIGHT/USD ⭐ | 0.03862 | 52.23 | +0.71% | 1.20x | STRONG 71/100 | HIGH 62/100 | Watch |
| 10 | CC/USD | 0.0723 | 51.32 | -0.04% | 1.24x | WEAK 31/100 | VERY_HIGH 79/100 | Do nothing |
| 11 | ETH/USD | 1478.33 | 48.95 | -0.48% | 0.26x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | DOT/USD | 0.5693 | 46.48 | +0.19% | 0.95x | WEAK 43/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03865 | 59.17 | +0.71% | 1.20x | 13836 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
