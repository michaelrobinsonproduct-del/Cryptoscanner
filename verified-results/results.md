# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T16:54:51.181650+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51386420175
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d32afc7145282817ee19a62e241cbf0ba9553ff8 (atomic ledger/results publication)
**Ledger generation:** 5175 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.969 | 71.837 | 59.051 | +1.38% | +0.94% | 1.81x | 5.7 | 2026-12-23T16:54:47.030479+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | WLD/USD | 0.2563 | 61.185 | 52.002 | +2.89% | +1.45% | 1.19x | 7.8 | 2026-12-23T16:54:47.030479+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 3 | MON/USD | 0.00839 | 57.524 | 64.962 | +5.01% | -0.71% | 0.61x | 23.9 | 2026-12-23T16:54:47.030479+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | ENA/USD | 0.1237 | 41.464 | 48.978 | +1.73% | +0.08% | 0.21x | 16.2 | 2026-12-23T16:54:47.030479+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | VIRTUAL/USD | 0.3036 | 40.494 | 45.426 | +2.67% | +0.47% | 0.27x | 9.9 | 2026-12-23T16:54:47.030479+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | KAS/USD | 0.02258 | 28.477 | 33.451 | +1.30% | +0.04% | 0.48x | 22.2 | 2026-12-23T16:54:47.030479+00:00 | Not calibrated | WEAK 24/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 64.962 | 0.00839 | -0.71% | 0.61x |
| 2 | VVV/USD | 59.051 | 29.969 | +0.94% | 1.81x |
| 3 | WLD/USD | 52.002 | 0.2563 | +1.45% | 1.19x |
| 4 | ENA/USD | 48.978 | 0.1237 | +0.08% | 0.21x |
| 5 | VIRTUAL/USD | 45.426 | 0.3036 | +0.47% | 0.27x |
| 6 | KAS/USD | 33.451 | 0.02258 | +0.04% | 0.48x |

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

- Persisted scans: 5175; predictions: 49991; observations: 3125427.
- Matured sampled outcomes across 1/6/24/48h: 147370; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1064 (sampled only; not a success-rate estimate).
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

**Writer:** 51386420175 · **Generation:** 5175 · **Legacy run:** 51386420175
**Main quote time:** 2026-12-23T16:54:51.181650+00:00 · **Legacy report time:** 2026-12-23T16:55:33.589917+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.969 | 71.84 | +0.94% | 1.81x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2563 | 61.19 | +1.45% | 1.19x | STRONG 76/100 | HIGH 67/100 | Watch |
| 3 | MON/USD | 0.00839 | 57.52 | -0.71% | 0.61x | WEAK 24/100 | EXTREME 88/100 | Do nothing |
| 4 | ENA/USD ⭐ | 0.1237 | 41.46 | +0.08% | 0.21x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 5 | VIRTUAL/USD | 0.3036 | 40.49 | +0.47% | 0.27x | MODERATE 50/100 | VERY_HIGH 82/100 | Watch |
| 6 | KAS/USD | 0.02258 | 28.48 | +0.04% | 0.48x | WEAK 24/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2571 | 72.65 | +0.23% | 3.27x | 4064 | STRONG 96/100 | HIGH 66/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 29.986 | 64.33 | +0.93% | 3.64x | 8850 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.124 | 59.11 | +0.81% | 1.47x | 5087 | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | ONDO/USD | 0.15713 | 42.35 | +0.85% | 8.61x | 11363 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, WLD/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
