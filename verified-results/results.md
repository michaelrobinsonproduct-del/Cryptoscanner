# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T14:33:38.635886+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51604125927
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9fe62826130d296cd709625ae7695735004d343b (atomic ledger/results publication)
**Ledger generation:** 5282 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 752.68 | 92.111 | 90.757 | +5.75% | -0.02% | 1.14x | 9.0 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 2 | STRK/USD | 0.06128 | 83.060 | 72.859 | +11.34% | +1.02% | 1.51x | 26.1 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | VIRTUAL/USD | 0.3308 | 81.406 | 73.395 | +6.71% | +0.15% | 1.73x | 12.1 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | STRONG 71/100 | HIGH 66/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002958 | 78.501 | 83.272 | +5.95% | -0.17% | 0.61x | 6.8 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0502 | 75.897 | 61.492 | +0.93% | -0.12% | 6.67x | 0.0 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 6 | VVV/USD | 33.645 | 75.127 | 77.588 | +3.84% | -0.04% | 0.77x | 8.6 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 7 | CC/USD | 0.08306 | 71.026 | 70.618 | +5.14% | -0.02% | 1.05x | 1.2 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | GBP/USD | 1.27888 | 70.910 | 57.196 | +0.32% | +0.02% | 2.36x | 0.1 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XLM/USD | 0.117745 | 70.855 | 57.036 | +2.20% | -0.24% | 2.85x | 2.5 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | HYPE/USD | 68.74 | 68.280 | 60.540 | +0.90% | -0.56% | 2.06x | 1.5 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XRP/USD | 0.7921 | 68.184 | 70.488 | +2.30% | -0.50% | 1.02x | 1.3 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XBT/USD | 48221.9 | 66.878 | 73.118 | +2.59% | -0.40% | 0.58x | 0.0 | 2026-12-24T14:33:29.934263+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 90.757 | 752.68 | -0.02% | 1.14x |
| 2 | PUMP/USD | 83.272 | 0.002958 | -0.17% | 0.61x |
| 3 | VVV/USD | 77.588 | 33.645 | -0.04% | 0.77x |
| 4 | VIRTUAL/USD | 73.395 | 0.3308 | +0.15% | 1.73x |
| 5 | XBT/USD | 73.118 | 48221.9 | -0.40% | 0.58x |
| 6 | STRK/USD | 72.859 | 0.06128 | +1.02% | 1.51x |
| 7 | CC/USD | 70.618 | 0.08306 | -0.02% | 1.05x |
| 8 | XRP/USD | 70.488 | 0.7921 | -0.50% | 1.02x |
| 9 | XDG/USD | 61.492 | 0.0502 | -0.12% | 6.67x |
| 10 | HYPE/USD | 60.540 | 68.74 | -0.56% | 2.06x |
| 11 | GBP/USD | 57.196 | 1.27888 | +0.02% | 2.36x |
| 12 | XLM/USD | 57.036 | 0.117745 | -0.24% | 2.85x |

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

- Persisted scans: 5282; predictions: 51126; observations: 3189859.
- Matured sampled outcomes across 1/6/24/48h: 151226; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1115 (sampled only; not a success-rate estimate).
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

**Writer:** 51604125927 · **Generation:** 5282 · **Legacy run:** 51604125927
**Main quote time:** 2026-12-24T14:33:38.635886+00:00 · **Legacy report time:** 2026-12-24T14:34:04.600366+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 752.68 | 92.11 | -0.02% | 1.14x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 2 | STRK/USD ⭐ | 0.06128 | 83.06 | +1.02% | 1.51x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 3 | VIRTUAL/USD ⭐ | 0.3308 | 81.41 | +0.15% | 1.73x | STRONG 81/100 | HIGH 66/100 | Watch |
| 4 | PUMP/USD | 0.002958 | 78.50 | -0.17% | 0.61x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 5 | XDG/USD | 0.0502 | 75.90 | -0.12% | 6.67x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 6 | VVV/USD | 33.645 | 75.13 | -0.04% | 0.77x | WEAK 43/100 | HIGH 68/100 | Watch |
| 7 | CC/USD | 0.08306 | 71.03 | -0.02% | 1.05x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 8 | GBP/USD | 1.27888 | 70.91 | +0.02% | 2.36x | STRONG 80/100 | HIGH 55/100 | Watch |
| 9 | XLM/USD | 0.117745 | 70.86 | -0.24% | 2.85x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | HYPE/USD | 68.74 | 68.28 | -0.56% | 2.06x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 11 | XRP/USD | 0.7921 | 68.18 | -0.50% | 1.02x | WEAK 44/100 | HIGH 68/100 | Watch |
| 12 | XBT/USD | 48221.9 | 66.88 | -0.40% | 0.58x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06128 | 81.66 | +1.02% | 1.51x | 6104 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 2 | VIRTUAL/USD ⭐ | 0.3312 | 71.53 | +0.15% | 1.73x | 2100 | STRONG 71/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** STRK/USD, VIRTUAL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
