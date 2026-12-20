# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T04:01:18.871349+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50577996439
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eb962c1493efedd0a22d6fb338ac8d58502887d7 (atomic ledger/results publication)
**Ledger generation:** 4746 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.828 | 77.292 | 71.116 | +4.38% | +1.46% | 0.89x | 15.8 | 2026-12-20T04:01:14.238999+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04581 | 71.186 | 54.761 | +2.99% | +0.28% | 3.02x | 10.9 | 2026-12-20T04:01:14.238999+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ARB/USD | 0.115 | 53.816 | 55.448 | +4.26% | +1.06% | 0.31x | 17.4 | 2026-12-20T04:01:14.238999+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.5002 | 51.192 | 50.981 | +2.58% | +0.01% | 1.01x | 6.7 | 2026-12-20T04:01:14.238999+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 5 | GALA/USD | 0.001004 | 33.967 | 31.441 | +2.24% | -0.20% | 1.35x | 30.0 | 2026-12-20T04:01:14.238999+00:00 | Not calibrated | WEAK 27/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 71.116 | 29.828 | +1.46% | 0.89x |
| 2 | ARB/USD | 55.448 | 0.115 | +1.06% | 0.31x |
| 3 | STRK/USD | 54.761 | 0.04581 | +0.28% | 3.02x |
| 4 | PEARL/USD | 50.981 | 1.5002 | +0.01% | 1.01x |
| 5 | GALA/USD | 31.441 | 0.001004 | -0.20% | 1.35x |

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

- Persisted scans: 4746; predictions: 46715; observations: 2867803.
- Matured sampled outcomes across 1/6/24/48h: 137885; gap abstentions: 45302. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50577996439 · **Generation:** 4746 · **Legacy run:** 50577996439
**Main quote time:** 2026-12-20T04:01:18.871349+00:00 · **Legacy report time:** 2026-12-20T04:01:46.408945+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.828 | 77.29 | +1.46% | 0.89x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04581 | 71.19 | +0.28% | 3.02x | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 3 | ARB/USD | 0.115 | 53.82 | +1.06% | 0.31x | MODERATE 52/100 | VERY_HIGH 81/100 | Watch |
| 4 | PEARL/USD | 1.5002 | 51.19 | +0.01% | 1.01x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 5 | GALA/USD | 0.001004 | 33.97 | -0.20% | 1.35x | WEAK 27/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04602 | 78.01 | +0.28% | 3.02x | 4182 | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 2 | VET/USD | 0.00486 | 68.74 | +0.56% | 3.41x | 1266 | STRONG 79/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
