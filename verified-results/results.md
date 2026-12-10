# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T12:39:14.213203+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48547006343
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b80e1a89a7f1c4c6ccf6fefb330b2369ffa112e7 (atomic ledger/results publication)
**Ledger generation:** 3677 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 579; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.375 | 111.218 | 94.014 | +6.12% | +0.44% | 6.73x | 7.6 | 2026-12-10T12:39:07.694190+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | FET/USD | 0.0931 | 99.344 | 84.269 | +7.13% | +1.31% | 1.85x | 10.8 | 2026-12-10T12:39:07.694190+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | CAP/USD | 0.095791 | 68.329 | 60.704 | +2.85% | +0.83% | 1.35x | 3.7 | 2026-12-10T12:39:07.694190+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 151.3393 | 65.418 | 58.760 | +0.81% | +0.09% | 1.62x | 3.8 | 2026-12-10T12:39:07.694190+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5435 | 64.642 | 49.642 | +0.93% | +0.00% | 7.13x | 3.7 | 2026-12-10T12:39:07.694190+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TRUST/USD | 0.07997 | 57.763 | 56.496 | +3.99% | +0.01% | 1.12x | 17.6 | 2026-12-10T12:39:07.694190+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 7 | APE/USD | 0.04988 | 56.166 | 39.260 | +2.55% | +0.93% | 2.23x | 20.1 | 2026-12-10T12:39:07.694190+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | MORPHO/USD | 1.2907 | 36.669 | 30.265 | +0.63% | +0.61% | 1.33x | 12.1 | 2026-12-10T12:39:07.694190+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 9 | XDC/USD | 0.02441 | 35.912 | 42.987 | +2.01% | +0.04% | 0.27x | 8.2 | 2026-12-10T12:39:07.694190+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.014 | 26.375 | +0.44% | 6.73x |
| 2 | FET/USD | 84.269 | 0.0931 | +1.31% | 1.85x |
| 3 | CAP/USD | 60.704 | 0.095791 | +0.83% | 1.35x |
| 4 | TAO/USD | 58.760 | 151.3393 | +0.09% | 1.62x |
| 5 | TRUST/USD | 56.496 | 0.07997 | +0.01% | 1.12x |
| 6 | DOT/USD | 49.642 | 0.5435 | +0.00% | 7.13x |
| 7 | XDC/USD | 42.987 | 0.02441 | +0.04% | 0.27x |
| 8 | APE/USD | 39.260 | 0.04988 | +0.93% | 2.23x |
| 9 | MORPHO/USD | 30.265 | 1.2907 | +0.61% | 1.33x |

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

- Persisted scans: 3677; predictions: 34514; observations: 2227234.
- Matured sampled outcomes across 1/6/24/48h: 97358; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48547006343 · **Generation:** 3677 · **Legacy run:** 48547006343
**Main quote time:** 2026-12-10T12:39:14.213203+00:00 · **Legacy report time:** 2026-12-10T12:39:54.188119+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.375 | 111.22 | +0.44% | 6.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FET/USD ⭐ | 0.0931 | 99.34 | +1.31% | 1.85x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.095791 | 68.33 | +0.83% | 1.35x | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD ⭐ | 151.3393 | 65.42 | +0.09% | 1.62x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | DOT/USD | 0.5435 | 64.64 | +0.00% | 7.13x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | TRUST/USD | 0.07997 | 57.76 | +0.01% | 1.12x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 7 | APE/USD ⭐ | 0.04988 | 56.17 | +0.93% | 2.23x | STRONG 83/100 | VERY_HIGH 79/100 | Watch |
| 8 | MORPHO/USD | 1.2907 | 36.67 | +0.61% | 1.33x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 9 | XDC/USD | 0.02441 | 35.91 | +0.04% | 0.27x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.403 | 94.32 | +0.44% | 6.73x | 11947 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FET/USD ⭐ | 0.093 | 86.12 | +1.31% | 1.85x | 6736 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.096024 | 70.67 | +0.83% | 1.35x | 17553 | STRONG 80/100 | HIGH 67/100 | Watch |
| 4 | APE/USD ⭐ | 0.04984 | 60.17 | +0.93% | 2.23x | 5010 | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 5 | TAO/USD ⭐ | 151.3332 | 49.41 | +0.09% | 1.62x | 9167 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, FET/USD, CAP/USD, TAO/USD, APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
