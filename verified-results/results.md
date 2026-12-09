# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T01:04:13.369787+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48200917638
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 888b51a7356003a847159c4efe3791346207ca23 (atomic ledger/results publication)
**Ledger generation:** 3477 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.096 | 51.006 | 39.702 | +0.59% | +0.10% | 2.08x | 5.9 | 2026-12-09T01:04:05.497636+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XAUT/USD | 3748 | 49.819 | 35.020 | +0.46% | -0.04% | 4.20x | 0.3 | 2026-12-09T01:04:05.497636+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 3 | SOL/USD | 59.86 | 48.663 | 56.276 | +0.30% | -0.35% | 0.41x | 1.7 | 2026-12-09T01:04:05.497636+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.04465 | 48.101 | 45.362 | +0.56% | -0.16% | 1.35x | 2.2 | 2026-12-09T01:04:05.497636+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ADA/USD | 0.127866 | 46.364 | 54.543 | +0.27% | -0.10% | 0.23x | 4.7 | 2026-12-09T01:04:05.497636+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XLM/USD | 0.12206 | 45.694 | 50.442 | +0.65% | +0.15% | 0.45x | 4.2 | 2026-12-09T01:04:05.497636+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | APE/USD | 0.04124 | 44.478 | 42.520 | +2.41% | -1.02% | 1.71x | 14.6 | 2026-12-09T01:04:05.497636+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1107 | 42.329 | 52.348 | +0.91% | -0.71% | 0.36x | 18.1 | 2026-12-09T01:04:05.497636+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | XCN/USD | 0.002711 | 19.721 | 29.881 | +0.82% | -0.26% | 0.11x | 14.8 | 2026-12-09T01:04:05.497636+00:00 | Not calibrated | WEAK 10/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 56.276 | 59.86 | -0.35% | 0.41x |
| 2 | ADA/USD | 54.543 | 0.127866 | -0.10% | 0.23x |
| 3 | ENA/USD | 52.348 | 0.1107 | -0.71% | 0.36x |
| 4 | XLM/USD | 50.442 | 0.12206 | +0.15% | 0.45x |
| 5 | NIGHT/USD | 45.362 | 0.04465 | -0.16% | 1.35x |
| 6 | APE/USD | 42.520 | 0.04124 | -1.02% | 1.71x |
| 7 | INJ/USD | 39.702 | 5.096 | +0.10% | 2.08x |
| 8 | XAUT/USD | 35.020 | 3748 | -0.04% | 4.20x |
| 9 | XCN/USD | 29.881 | 0.002711 | -0.26% | 0.11x |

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

- Persisted scans: 3477; predictions: 32632; observations: 2107998.
- Matured sampled outcomes across 1/6/24/48h: 92246; gap abstentions: 35197. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48200917638 · **Generation:** 3477 · **Legacy run:** 48200917638
**Main quote time:** 2026-12-09T01:04:13.369787+00:00 · **Legacy report time:** 2026-12-09T01:04:48.066418+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.096 | 51.01 | +0.10% | 2.08x | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | XAUT/USD | 3748 | 49.82 | -0.04% | 4.20x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 3 | SOL/USD | 59.86 | 48.66 | -0.35% | 0.41x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | NIGHT/USD | 0.04465 | 48.10 | -0.16% | 1.35x | WEAK 44/100 | HIGH 61/100 | Watch |
| 5 | ADA/USD | 0.127866 | 46.36 | -0.10% | 0.23x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XLM/USD | 0.12206 | 45.69 | +0.15% | 0.45x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 7 | APE/USD | 0.04124 | 44.48 | -1.02% | 1.71x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | ENA/USD | 0.1107 | 42.33 | -0.71% | 0.36x | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | XCN/USD | 0.002711 | 19.72 | -0.26% | 0.11x | WEAK 10/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.108 | 48.84 | +0.10% | 2.08x | 4668 | STRONG 79/100 | HIGH 55/100 | Watch |
| 2 | MON/USD | 0.00762 | 35.25 | +0.13% | 1.14x | 3790 | WEAK 38/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
