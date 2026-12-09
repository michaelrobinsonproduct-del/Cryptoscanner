# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T21:34:23.136708+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48409727051
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9238533cfd1813ffa98704511cd2aa4b2d63b006 (atomic ledger/results publication)
**Ledger generation:** 3592 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63 | 99.900 | 96.839 | +6.20% | +0.14% | 1.23x | 3.2 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ETH/USD | 1506.6 | 98.939 | 92.901 | +5.48% | -0.10% | 1.65x | 0.9 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 50125.4 | 91.130 | 96.901 | +5.99% | -0.06% | 0.45x | 0.0 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PAXG/USD | 3809.78 | 83.031 | 68.364 | +2.16% | -0.04% | 2.49x | 0.4 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.81424 | 82.523 | 77.351 | +3.26% | +0.29% | 1.37x | 1.0 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 62.01 | 77.613 | 81.523 | +3.90% | +0.00% | 0.61x | 1.6 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TRUST/USD | 0.07744 | 73.297 | 79.260 | +10.08% | -0.89% | 0.85x | 20.6 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | VVV/USD | 24.154 | 70.835 | 76.570 | +5.03% | -0.05% | 0.45x | 8.7 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | AUD/USD | 0.65945 | 68.195 | 53.324 | +0.32% | -0.03% | 6.58x | 1.4 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ADA/USD | 0.130397 | 66.910 | 67.253 | +2.25% | +0.03% | 0.95x | 7.1 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 11 | LINK/USD | 7.44434 | 65.649 | 69.847 | +2.45% | -0.05% | 0.60x | 4.7 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | AERO/USD | 0.3317 | 59.953 | 66.356 | +6.35% | -0.66% | 0.69x | 24.1 | 2026-12-09T21:34:17.086019+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 96.901 | 50125.4 | -0.06% | 0.45x |
| 2 | HYPE/USD | 96.839 | 63 | +0.14% | 1.23x |
| 3 | ETH/USD | 92.901 | 1506.6 | -0.10% | 1.65x |
| 4 | SOL/USD | 81.523 | 62.01 | +0.00% | 0.61x |
| 5 | TRUST/USD | 79.260 | 0.07744 | -0.89% | 0.85x |
| 6 | XRP/USD | 77.351 | 0.81424 | +0.29% | 1.37x |
| 7 | VVV/USD | 76.570 | 24.154 | -0.05% | 0.45x |
| 8 | LINK/USD | 69.847 | 7.44434 | -0.05% | 0.60x |
| 9 | PAXG/USD | 68.364 | 3809.78 | -0.04% | 2.49x |
| 10 | ADA/USD | 67.253 | 0.130397 | +0.03% | 0.95x |
| 11 | AERO/USD | 66.356 | 0.3317 | -0.66% | 0.69x |
| 12 | AUD/USD | 53.324 | 0.65945 | -0.03% | 6.58x |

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

- Persisted scans: 3592; predictions: 33832; observations: 2176582.
- Matured sampled outcomes across 1/6/24/48h: 94951; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48409727051 · **Generation:** 3592 · **Legacy run:** 48409727051
**Main quote time:** 2026-12-09T21:34:23.136708+00:00 · **Legacy report time:** 2026-12-09T21:34:50.014173+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63 | 99.90 | +0.14% | 1.23x | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | ETH/USD | 1506.6 | 98.94 | -0.10% | 1.65x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 50125.4 | 91.13 | -0.06% | 0.45x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 4 | PAXG/USD | 3809.78 | 83.03 | -0.04% | 2.49x | STRONG 72/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD ⭐ | 0.81424 | 82.52 | +0.29% | 1.37x | STRONG 96/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 62.01 | 77.61 | +0.00% | 0.61x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | TRUST/USD | 0.07744 | 73.30 | -0.89% | 0.85x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | VVV/USD | 24.154 | 70.83 | -0.05% | 0.45x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 9 | AUD/USD | 0.65945 | 68.20 | -0.03% | 6.58x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 10 | ADA/USD | 0.130397 | 66.91 | +0.03% | 0.95x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 11 | LINK/USD | 7.44434 | 65.65 | -0.05% | 0.60x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | AERO/USD | 0.3317 | 59.95 | -0.66% | 0.69x | WEAK 25/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.97 | 95.01 | +0.14% | 1.23x | 17477 | STRONG 83/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.81406 | 87.09 | +0.29% | 1.37x | 34144 | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | CC/USD | 0.07038 | 81.67 | +0.49% | 1.28x | 4364 | STRONG 76/100 | HIGH 60/100 | Watch |

**Same-run overlap:** HYPE/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
