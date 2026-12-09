# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T18:44:43.161593+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48376497824
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cdeb1dfb27186b35e65df7a16bf271cf14ba7610 (atomic ledger/results publication)
**Ledger generation:** 3576 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 50713.1 | 94.874 | 99.990 | +7.23% | -0.02% | 0.50x | 0.0 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.25 | 92.866 | 99.210 | +6.63% | -0.06% | 0.40x | 1.6 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ETH/USD | 1506.09 | 89.829 | 93.050 | +5.44% | -0.14% | 0.75x | 0.1 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | SOL/USD | 62.16 | 87.284 | 83.284 | +4.16% | +0.02% | 1.39x | 1.6 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | LINK/USD | 7.46206 | 86.995 | 71.665 | +2.70% | +0.07% | 6.37x | 4.5 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ADA/USD | 0.130932 | 79.828 | 72.496 | +2.67% | +0.25% | 1.61x | 2.4 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | LTC/USD | 35.89 | 76.350 | 72.096 | +2.72% | -0.33% | 1.59x | 2.8 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.07675 | 74.373 | 81.957 | +9.10% | -0.21% | 0.35x | 18.2 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | VVV/USD | 23.999 | 70.713 | 72.066 | +4.36% | -0.06% | 0.89x | 7.1 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XRP/USD | 0.81401 | 70.235 | 77.269 | +3.23% | -0.04% | 0.32x | 0.7 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | TAO/USD | 150.5766 | 59.558 | 60.505 | +0.79% | +0.02% | 0.89x | 0.1 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0492517 | 56.529 | 65.044 | +1.50% | -0.01% | 0.16x | 0.9 | 2026-12-09T18:44:37.117758+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50713.1 | -0.02% | 0.50x |
| 2 | HYPE/USD | 99.210 | 63.25 | -0.06% | 0.40x |
| 3 | ETH/USD | 93.050 | 1506.09 | -0.14% | 0.75x |
| 4 | SOL/USD | 83.284 | 62.16 | +0.02% | 1.39x |
| 5 | TRUST/USD | 81.957 | 0.07675 | -0.21% | 0.35x |
| 6 | XRP/USD | 77.269 | 0.81401 | -0.04% | 0.32x |
| 7 | ADA/USD | 72.496 | 0.130932 | +0.25% | 1.61x |
| 8 | LTC/USD | 72.096 | 35.89 | -0.33% | 1.59x |
| 9 | VVV/USD | 72.066 | 23.999 | -0.06% | 0.89x |
| 10 | LINK/USD | 71.665 | 7.46206 | +0.07% | 6.37x |
| 11 | XDG/USD | 65.044 | 0.0492517 | -0.01% | 0.16x |
| 12 | TAO/USD | 60.505 | 150.5766 | +0.02% | 0.89x |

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

- Persisted scans: 3576; predictions: 33640; observations: 2167014.
- Matured sampled outcomes across 1/6/24/48h: 94387; gap abstentions: 36445. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48376497824 · **Generation:** 3576 · **Legacy run:** 48376497824
**Main quote time:** 2026-12-09T18:44:43.161593+00:00 · **Legacy report time:** 2026-12-09T18:45:18.478306+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 50713.1 | 94.87 | -0.02% | 0.50x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 2 | HYPE/USD | 63.25 | 92.87 | -0.06% | 0.40x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | ETH/USD | 1506.09 | 89.83 | -0.14% | 0.75x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 4 | SOL/USD | 62.16 | 87.28 | +0.02% | 1.39x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | LINK/USD | 7.46206 | 87.00 | +0.07% | 6.37x | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | ADA/USD | 0.130932 | 79.83 | +0.25% | 1.61x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 7 | LTC/USD | 35.89 | 76.35 | -0.33% | 1.59x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | TRUST/USD | 0.07675 | 74.37 | -0.21% | 0.35x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 9 | VVV/USD | 23.999 | 70.71 | -0.06% | 0.89x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | XRP/USD | 0.81401 | 70.24 | -0.04% | 0.32x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 11 | TAO/USD | 150.5766 | 59.56 | +0.02% | 0.89x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 12 | XDG/USD | 0.0492517 | 56.53 | -0.01% | 0.16x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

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
