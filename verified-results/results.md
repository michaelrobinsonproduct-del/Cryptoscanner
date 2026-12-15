# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T11:29:49.818910+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49528899132
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 81d977c953f9273878cdd360ddbefa27e8b59119 (atomic ledger/results publication)
**Ledger generation:** 4237 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09586 | 85.842 | 83.464 | +5.34% | +0.68% | 0.90x | 6.3 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03621 | 83.380 | 86.160 | +5.23% | +0.55% | 0.45x | 2.8 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ENA/USD | 0.103 | 80.708 | 63.260 | +3.52% | +0.49% | 6.61x | 9.7 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 2.3067 | 70.026 | 54.046 | +0.48% | +0.20% | 7.69x | 8.7 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | MON/USD | 0.00767 | 67.149 | 72.925 | +5.50% | -0.51% | 0.68x | 13.0 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | VVV/USD | 21.853 | 65.244 | 50.588 | +1.55% | -0.07% | 2.51x | 8.2 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ADA/USD | 0.119969 | 61.764 | 56.903 | +1.93% | -0.50% | 1.74x | 6.0 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CC/USD | 0.07307 | 61.573 | 65.937 | +4.46% | -0.08% | 0.60x | 5.5 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SAPIEN/USD | 0.04089 | 58.202 | 69.383 | +6.43% | -2.33% | 1.05x | 14.7 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.74949 | 56.414 | 58.793 | +0.55% | -0.04% | 0.78x | 0.1 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PUMP/USD | 0.002336 | 47.845 | 42.031 | +0.82% | +0.04% | 1.56x | 8.5 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 12 | LINK/USD | 6.91169 | 47.338 | 52.863 | +0.32% | -0.20% | 0.55x | 4.9 | 2026-12-15T11:29:41.479137+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 86.160 | 0.03621 | +0.55% | 0.45x |
| 2 | ALGO/USD | 83.464 | 0.09586 | +0.68% | 0.90x |
| 3 | MON/USD | 72.925 | 0.00767 | -0.51% | 0.68x |
| 4 | SAPIEN/USD | 69.383 | 0.04089 | -2.33% | 1.05x |
| 5 | CC/USD | 65.937 | 0.07307 | -0.08% | 0.60x |
| 6 | ENA/USD | 63.260 | 0.103 | +0.49% | 6.61x |
| 7 | XRP/USD | 58.793 | 0.74949 | -0.04% | 0.78x |
| 8 | ADA/USD | 56.903 | 0.119969 | -0.50% | 1.74x |
| 9 | NEAR/USD | 54.046 | 2.3067 | +0.20% | 7.69x |
| 10 | LINK/USD | 52.863 | 6.91169 | -0.20% | 0.55x |
| 11 | VVV/USD | 50.588 | 21.853 | -0.07% | 2.51x |
| 12 | PUMP/USD | 42.031 | 0.002336 | +0.04% | 1.56x |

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

- Persisted scans: 4237; predictions: 40756; observations: 2562917.
- Matured sampled outcomes across 1/6/24/48h: 121553; gap abstentions: 37039. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49528899132 · **Generation:** 4237 · **Legacy run:** 49528899132
**Main quote time:** 2026-12-15T11:29:49.818910+00:00 · **Legacy report time:** 2026-12-15T11:30:21.870913+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09586 | 85.84 | +0.68% | 0.90x | STRONG 73/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.03621 | 83.38 | +0.55% | 0.45x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 3 | ENA/USD ⭐ | 0.103 | 80.71 | +0.49% | 6.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 2.3067 | 70.03 | +0.20% | 7.69x | STRONG 80/100 | HIGH 55/100 | Watch |
| 5 | MON/USD | 0.00767 | 67.15 | -0.51% | 0.68x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | VVV/USD | 21.853 | 65.24 | -0.07% | 2.51x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | ADA/USD | 0.119969 | 61.76 | -0.50% | 1.74x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 8 | CC/USD | 0.07307 | 61.57 | -0.08% | 0.60x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | SAPIEN/USD | 0.04089 | 58.20 | -2.33% | 1.05x | WEAK 34/100 | VERY_HIGH 83/100 | Do nothing |
| 10 | XRP/USD | 0.74949 | 56.41 | -0.04% | 0.78x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | PUMP/USD | 0.002336 | 47.84 | +0.04% | 1.56x | MODERATE 59/100 | HIGH 55/100 | Watch |
| 12 | LINK/USD | 6.91169 | 47.34 | -0.20% | 0.55x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1031 | 83.28 | +0.59% | 3.38x | 3934 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
