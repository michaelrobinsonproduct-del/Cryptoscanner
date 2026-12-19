# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T21:36:37.019474+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50542054890
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3f986790a635f86513115c12e1edfee66b94c012 (atomic ledger/results publication)
**Ledger generation:** 4719 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.0278 | 111.363 | 97.444 | +8.41% | -0.22% | 2.67x | 5.1 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ENA/USD | 0.1337 | 110.484 | 90.575 | +11.14% | +0.98% | 2.99x | 15.0 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | PEPE/USD | 4.144e-06 | 102.349 | 86.503 | +4.67% | +0.17% | 5.09x | 2.4 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03883 | 102.347 | 89.526 | +8.22% | -0.44% | 3.11x | 2.6 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | INJ/USD | 5.166 | 97.439 | 79.520 | +5.95% | +0.58% | 6.41x | 3.9 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 47142.1 | 91.766 | 77.077 | +3.16% | -0.06% | 7.72x | 0.0 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ICP/USD | 1.572 | 91.725 | 75.771 | +6.22% | +0.19% | 2.55x | 6.4 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0497649 | 90.876 | 75.505 | +3.92% | +0.07% | 6.45x | 1.1 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79241 | 90.137 | 75.200 | +2.90% | -0.01% | 5.73x | 0.3 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ETH/USD | 1556.15 | 89.059 | 74.171 | +2.74% | -0.02% | 3.20x | 0.1 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LTC/USD | 44.04 | 84.380 | 90.593 | +5.41% | -0.05% | 0.40x | 4.5 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XMR/USD | 377.1 | 81.965 | 83.254 | +5.34% | +0.42% | 0.66x | 18.3 | 2026-12-19T21:36:28.315935+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.444 | 178.0278 | -0.22% | 2.67x |
| 2 | LTC/USD | 90.593 | 44.04 | -0.05% | 0.40x |
| 3 | ENA/USD | 90.575 | 0.1337 | +0.98% | 2.99x |
| 4 | NIGHT/USD | 89.526 | 0.03883 | -0.44% | 3.11x |
| 5 | PEPE/USD | 86.503 | 4.144e-06 | +0.17% | 5.09x |
| 6 | XMR/USD | 83.254 | 377.1 | +0.42% | 0.66x |
| 7 | INJ/USD | 79.520 | 5.166 | +0.58% | 6.41x |
| 8 | XBT/USD | 77.077 | 47142.1 | -0.06% | 7.72x |
| 9 | ICP/USD | 75.771 | 1.572 | +0.19% | 2.55x |
| 10 | XDG/USD | 75.505 | 0.0497649 | +0.07% | 6.45x |
| 11 | XRP/USD | 75.200 | 0.79241 | -0.01% | 5.73x |
| 12 | ETH/USD | 74.171 | 1556.15 | -0.02% | 3.20x |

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

- Persisted scans: 4719; predictions: 46492; observations: 2851549.
- Matured sampled outcomes across 1/6/24/48h: 136966; gap abstentions: 44978. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50542054890 · **Generation:** 4719 · **Legacy run:** 50542054890
**Main quote time:** 2026-12-19T21:36:37.019474+00:00 · **Legacy report time:** 2026-12-19T21:37:03.362518+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 178.0278 | 111.36 | -0.22% | 2.67x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1337 | 110.48 | +0.98% | 2.99x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 4.144e-06 | 102.35 | +0.17% | 5.09x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | NIGHT/USD | 0.03883 | 102.35 | -0.44% | 3.11x | STRONG 80/100 | HIGH 61/100 | Watch |
| 5 | INJ/USD ⭐ | 5.166 | 97.44 | +0.58% | 6.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD | 47142.1 | 91.77 | -0.06% | 7.72x | STRONG 76/100 | HIGH 61/100 | Watch |
| 7 | ICP/USD | 1.572 | 91.73 | +0.19% | 2.55x | STRONG 91/100 | HIGH 60/100 | Watch |
| 8 | XDG/USD ⭐ | 0.0497649 | 90.88 | +0.07% | 6.45x | STRONG 100/100 | HIGH 55/100 | Watch |
| 9 | XRP/USD | 0.79241 | 90.14 | -0.01% | 5.73x | STRONG 75/100 | HIGH 61/100 | Watch |
| 10 | ETH/USD | 1556.15 | 89.06 | -0.02% | 3.20x | STRONG 75/100 | HIGH 61/100 | Watch |
| 11 | LTC/USD | 44.04 | 84.38 | -0.05% | 0.40x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 12 | XMR/USD | 377.1 | 81.97 | +0.42% | 0.66x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.144e-06 | 100.00 | +0.17% | 5.09x | 11873 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0497649 | 100.00 | +0.07% | 6.45x | 8826 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1338 | 94.82 | +0.98% | 2.99x | 7428 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | UNI/USD | 4.5104 | 87.20 | +0.30% | 19.73x | 7376 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | INJ/USD ⭐ | 5.169 | 85.66 | +0.58% | 6.41x | 4107 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD | 0.6045 | 85.58 | +0.22% | 4.17x | 7957 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ENA/USD, PEPE/USD, INJ/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
