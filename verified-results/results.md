# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T11:58:11.689932+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52515069851
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f8b51923d8b84333a5916cb9617936f5c53c8390 (atomic ledger/results publication)
**Ledger generation:** 5799 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.00338 | 92.597 | 72.219 | +6.59% | +1.08% | 3.01x | 11.8 | 2026-12-29T11:58:05.118782+00:00 | Not calibrated | STRONG 96/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09589 | 88.280 | 87.338 | +8.35% | +0.31% | 0.94x | 8.3 | 2026-12-29T11:58:05.118782+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 3 | VVV/USD | 38.25 | 70.704 | 77.584 | +4.18% | -0.07% | 0.34x | 13.3 | 2026-12-29T11:58:05.118782+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00039656 | 63.981 | 64.403 | +6.66% | -1.33% | 1.62x | 25.4 | 2026-12-29T11:58:05.118782+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10823 | 63.089 | 49.700 | +1.52% | -0.32% | 3.22x | 11.1 | 2026-12-29T11:58:05.118782+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 6 | ZEREBRO/USD | 0.02218 | 58.873 | 60.567 | +6.18% | +0.54% | 0.56x | 27.0 | 2026-12-29T11:58:05.118782+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.2298 | 54.329 | 60.469 | +1.07% | -0.02% | 0.40x | 4.0 | 2026-12-29T11:58:05.118782+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.286439 | 42.656 | 42.101 | +0.76% | +0.13% | 0.99x | 2.5 | 2026-12-29T11:58:05.118782+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XDC/USD | 0.02368 | 40.635 | 24.790 | +0.30% | +0.17% | 2.53x | 16.9 | 2026-12-29T11:58:05.118782+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | ZAMA/USD | 0.02963 | 37.510 | 44.511 | +2.38% | +0.07% | 0.27x | 6.7 | 2026-12-29T11:58:05.118782+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | DGAI/USD | 0.72043 | 36.271 | 33.810 | +0.32% | +0.08% | 1.20x | 23.5 | 2026-12-29T11:58:05.118782+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 87.338 | 0.09589 | +0.31% | 0.94x |
| 2 | VVV/USD | 77.584 | 38.25 | -0.07% | 0.34x |
| 3 | PENGU/USD | 72.219 | 0.00338 | +1.08% | 3.01x |
| 4 | AKE/USD | 64.403 | 0.00039656 | -1.33% | 1.62x |
| 5 | ZEREBRO/USD | 60.567 | 0.02218 | +0.54% | 0.56x |
| 6 | NEAR/USD | 60.469 | 2.2298 | -0.02% | 0.40x |
| 7 | ALGO/USD | 49.700 | 0.10823 | -0.32% | 3.22x |
| 8 | ZAMA/USD | 44.511 | 0.02963 | +0.07% | 0.27x |
| 9 | TRX/USD | 42.101 | 0.286439 | +0.13% | 0.99x |
| 10 | DGAI/USD | 33.810 | 0.72043 | +0.08% | 1.20x |
| 11 | XDC/USD | 24.790 | 0.02368 | +0.17% | 2.53x |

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

- Persisted scans: 5799; predictions: 55677; observations: 3502014.
- Matured sampled outcomes across 1/6/24/48h: 169444; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52515069851 · **Generation:** 5799 · **Legacy run:** 52515069851
**Main quote time:** 2026-12-29T11:58:11.689932+00:00 · **Legacy report time:** 2026-12-29T11:58:41.775882+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.00338 | 92.60 | +1.08% | 3.01x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | CC/USD | 0.09589 | 88.28 | +0.31% | 0.94x | STRONG 74/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD | 38.25 | 70.70 | -0.07% | 0.34x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 4 | AKE/USD | 0.00039656 | 63.98 | -1.33% | 1.62x | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | ALGO/USD | 0.10823 | 63.09 | -0.32% | 3.22x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 6 | ZEREBRO/USD | 0.02218 | 58.87 | +0.54% | 0.56x | MODERATE 49/100 | EXTREME 94/100 | Do nothing |
| 7 | NEAR/USD | 2.2298 | 54.33 | -0.02% | 0.40x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRX/USD | 0.286439 | 42.66 | +0.13% | 0.99x | WEAK 41/100 | HIGH 62/100 | Watch |
| 9 | XDC/USD | 0.02368 | 40.63 | +0.17% | 2.53x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 10 | ZAMA/USD | 0.02963 | 37.51 | +0.07% | 0.27x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 11 | DGAI/USD | 0.72043 | 36.27 | +0.08% | 1.20x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.00338 | 81.18 | +1.08% | 3.01x | 2408 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
