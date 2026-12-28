# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T10:32:12.633816+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52275331352
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d2920e8d1152b43435a86de765e0197005dbfe95 (atomic ledger/results publication)
**Ledger generation:** 5661 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STBL/USD | 0.01365 | 58.897 | 39.416 | +2.75% | +0.90% | 2.59x | 22.0 | 2026-12-28T10:32:09.942053+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.3755 | 58.447 | 50.349 | +3.34% | +0.96% | 1.33x | 10.9 | 2026-12-28T10:32:09.942053+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10518 | 57.505 | 67.546 | +2.91% | -0.34% | 0.17x | 9.5 | 2026-12-28T10:32:09.942053+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | SKY/USD | 0.04475 | 56.444 | 43.156 | +1.59% | +0.45% | 2.10x | 2.2 | 2026-12-28T10:32:09.942053+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 5 | XCN/USD | 0.002684 | 44.730 | 38.514 | +3.31% | -1.76% | 5.09x | 33.5 | 2026-12-28T10:32:09.942053+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 67.546 | 0.10518 | -0.34% | 0.17x |
| 2 | RIVER/USD | 50.349 | 1.3755 | +0.96% | 1.33x |
| 3 | SKY/USD | 43.156 | 0.04475 | +0.45% | 2.10x |
| 4 | STBL/USD | 39.416 | 0.01365 | +0.90% | 2.59x |
| 5 | XCN/USD | 38.514 | 0.002684 | -1.76% | 5.09x |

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

- Persisted scans: 5661; predictions: 54420; observations: 3418540.
- Matured sampled outcomes across 1/6/24/48h: 165885; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52275331352 · **Generation:** 5661 · **Legacy run:** 52275331352
**Main quote time:** 2026-12-28T10:32:12.633816+00:00 · **Legacy report time:** 2026-12-28T10:32:46.685157+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STBL/USD ⭐ | 0.01365 | 58.90 | +0.90% | 2.59x | STRONG 84/100 | VERY_HIGH 79/100 | Watch |
| 2 | RIVER/USD ⭐ | 1.3755 | 58.45 | +0.96% | 1.33x | STRONG 79/100 | HIGH 66/100 | Watch |
| 3 | ALGO/USD | 0.10518 | 57.51 | -0.34% | 0.17x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | SKY/USD ⭐ | 0.04475 | 56.44 | +0.45% | 2.10x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 5 | XCN/USD | 0.002684 | 44.73 | -1.76% | 5.09x | WEAK 42/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.3755 | 67.76 | +0.96% | 1.33x | 2912 | STRONG 89/100 | HIGH 60/100 | Watch |
| 2 | STBL/USD ⭐ | 0.01365 | 57.41 | +0.90% | 2.59x | 1763 | STRONG 84/100 | VERY_HIGH 79/100 | Watch |
| 3 | SKY/USD ⭐ | 0.04475 | 54.78 | +0.45% | 2.10x | 3279 | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 4 | PEPE/USD | 3.752e-06 | 34.53 | +0.05% | 1.38x | 3076 | MODERATE 52/100 | HIGH 55/100 | Watch |
| 5 | MON/USD | 0.00879 | 28.15 | +0.46% | 1.19x | 3277 | WEAK 44/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** STBL/USD, RIVER/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
