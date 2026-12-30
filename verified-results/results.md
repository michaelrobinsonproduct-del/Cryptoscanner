# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T03:58:24.044931+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52674692708
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f4cee1e5edda3fb1635d7dd13129c9a9cb2f6faf (atomic ledger/results publication)
**Ledger generation:** 5892 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BASED/USD | 0.06345 | 85.252 | 62.135 | +5.35% | +1.62% | 3.31x | 15.7 | 2026-12-30T03:58:17.188046+00:00 | Not calibrated | STRONG 93/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09301 | 76.583 | 78.459 | +3.83% | +0.11% | 0.76x | 1.1 | 2026-12-30T03:58:17.188046+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06291 | 70.271 | 82.023 | +7.21% | -1.01% | 0.33x | 19.1 | 2026-12-30T03:58:17.188046+00:00 | Not calibrated | WEAK 35/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | PENGU/USD | 0.003417 | 62.791 | 68.279 | +4.27% | -0.73% | 0.82x | 11.7 | 2026-12-30T03:58:17.188046+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.04209 | 60.918 | 63.126 | +3.14% | -0.02% | 0.79x | 7.1 | 2026-12-30T03:58:17.188046+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ZEC/USD | 871.62 | 59.752 | 58.480 | +0.78% | -0.50% | 1.38x | 4.0 | 2026-12-30T03:58:17.188046+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 7 | VVV/USD | 36.577 | 59.230 | 65.730 | +2.59% | -0.28% | 0.49x | 14.8 | 2026-12-30T03:58:17.188046+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | HYPE/USD | 65.11 | 58.219 | 57.798 | +0.51% | -0.34% | 1.21x | 1.5 | 2026-12-30T03:58:17.188046+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TAO/USD | 179.027 | 48.675 | 57.446 | +1.07% | -0.68% | 0.46x | 10.1 | 2026-12-30T03:58:17.188046+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | ENSO/USD | 0.3217 | 37.639 | 41.600 | +2.00% | +0.06% | 0.57x | 6.2 | 2026-12-30T03:58:17.188046+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | PAXG/USD | 3531.33 | 34.770 | 36.165 | +0.29% | -0.07% | 0.89x | 1.8 | 2026-12-30T03:58:17.188046+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 82.023 | 0.06291 | -1.01% | 0.33x |
| 2 | CC/USD | 78.459 | 0.09301 | +0.11% | 0.76x |
| 3 | PENGU/USD | 68.279 | 0.003417 | -0.73% | 0.82x |
| 4 | VVV/USD | 65.730 | 36.577 | -0.28% | 0.49x |
| 5 | NIGHT/USD | 63.126 | 0.04209 | -0.02% | 0.79x |
| 6 | BASED/USD | 62.135 | 0.06345 | +1.62% | 3.31x |
| 7 | ZEC/USD | 58.480 | 871.62 | -0.50% | 1.38x |
| 8 | HYPE/USD | 57.798 | 65.11 | -0.34% | 1.21x |
| 9 | TAO/USD | 57.446 | 179.027 | -0.68% | 0.46x |
| 10 | ENSO/USD | 41.600 | 0.3217 | +0.06% | 0.57x |
| 11 | PAXG/USD | 36.165 | 3531.33 | -0.07% | 0.89x |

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

- Persisted scans: 5892; predictions: 56735; observations: 3558238.
- Matured sampled outcomes across 1/6/24/48h: 172866; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1158 (sampled only; not a success-rate estimate).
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

**Writer:** 52674692708 · **Generation:** 5892 · **Legacy run:** 52674692708
**Main quote time:** 2026-12-30T03:58:24.044931+00:00 · **Legacy report time:** 2026-12-30T03:58:55.840676+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BASED/USD ⭐ | 0.06345 | 85.25 | +1.62% | 3.31x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | CC/USD | 0.09301 | 76.58 | +0.11% | 0.76x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 3 | STRK/USD | 0.06291 | 70.27 | -1.01% | 0.33x | WEAK 35/100 | EXTREME 86/100 | Do nothing |
| 4 | PENGU/USD | 0.003417 | 62.79 | -0.73% | 0.82x | WEAK 31/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | NIGHT/USD | 0.04209 | 60.92 | -0.02% | 0.79x | WEAK 35/100 | HIGH 68/100 | Watch |
| 6 | ZEC/USD | 871.62 | 59.75 | -0.50% | 1.38x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 7 | VVV/USD | 36.577 | 59.23 | -0.28% | 0.49x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | HYPE/USD | 65.11 | 58.22 | -0.34% | 1.21x | WEAK 39/100 | HIGH 68/100 | Watch |
| 9 | TAO/USD | 179.027 | 48.67 | -0.68% | 0.46x | WEAK 24/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | ENSO/USD | 0.3217 | 37.64 | +0.06% | 0.57x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 11 | PAXG/USD | 3531.33 | 34.77 | -0.07% | 0.89x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02405 | 89.29 | +5.28% | 3.09x | 4786 | STRONG 85/100 | EXTREME 92/100 | Do nothing |
| 2 | BASED/USD ⭐ | 0.06355 | 82.88 | +1.62% | 3.31x | 2455 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** BASED/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
