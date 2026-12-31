# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T22:20:37.661018+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53046849455
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1c852200c8cbcb87cf131703f1b37f1f461554c3 (atomic ledger/results publication)
**Ledger generation:** 6091 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1037.6 | 94.873 | 97.253 | +6.60% | +1.09% | 0.22x | 5.5 | 2026-12-31T22:20:29.614406+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | HYPE/USD | 71.2 | 94.231 | 99.298 | +7.60% | +0.49% | 0.25x | 1.4 | 2026-12-31T22:20:29.614406+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | CC/USD | 0.10227 | 92.647 | 89.061 | +5.08% | +0.10% | 1.31x | 2.9 | 2026-12-31T22:20:29.614406+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | STRK/USD | 0.07715 | 91.043 | 86.272 | +4.84% | +0.38% | 1.29x | 5.2 | 2026-12-31T22:20:29.614406+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003719 | 82.432 | 90.597 | +6.81% | -0.08% | 0.22x | 13.4 | 2026-12-31T22:20:29.614406+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | ACU/USD | 0.11 | 76.669 | 56.619 | +4.66% | +1.01% | 4.06x | 18.2 | 2026-12-31T22:20:29.614406+00:00 | Not calibrated | STRONG 88/100 | HIGH 66/100 | Consider small entry | WATCH |
| 7 | DGAI/USD | 0.7469 | 71.531 | 65.308 | +4.21% | +1.20% | 1.02x | 18.4 | 2026-12-31T22:20:29.614406+00:00 | Not calibrated | MODERATE 66/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ZAMA/USD | 0.03825 | 69.975 | 74.021 | +5.75% | -0.03% | 0.61x | 2.6 | 2026-12-31T22:20:29.614406+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | ETH/USD | 1607.15 | 69.641 | 60.496 | +0.79% | +0.59% | 1.62x | 0.1 | 2026-12-31T22:20:29.614406+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PAXG/USD | 3553.81 | 47.353 | 50.464 | +1.33% | -0.02% | 0.70x | 0.0 | 2026-12-31T22:20:29.614406+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | PENGU/USD | 0.003569 | 31.387 | 35.142 | +0.48% | +0.03% | 0.61x | 11.2 | 2026-12-31T22:20:29.614406+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.298 | 71.2 | +0.49% | 0.25x |
| 2 | ZEC/USD | 97.253 | 1037.6 | +1.09% | 0.22x |
| 3 | PUMP/USD | 90.597 | 0.003719 | -0.08% | 0.22x |
| 4 | CC/USD | 89.061 | 0.10227 | +0.10% | 1.31x |
| 5 | STRK/USD | 86.272 | 0.07715 | +0.38% | 1.29x |
| 6 | ZAMA/USD | 74.021 | 0.03825 | -0.03% | 0.61x |
| 7 | DGAI/USD | 65.308 | 0.7469 | +1.20% | 1.02x |
| 8 | ETH/USD | 60.496 | 1607.15 | +0.59% | 1.62x |
| 9 | ACU/USD | 56.619 | 0.11 | +1.01% | 4.06x |
| 10 | PAXG/USD | 50.464 | 3553.81 | -0.02% | 0.70x |
| 11 | PENGU/USD | 35.142 | 0.003569 | +0.03% | 0.61x |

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

- Persisted scans: 6091; predictions: 59059; observations: 3678601.
- Matured sampled outcomes across 1/6/24/48h: 182501; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1326 (sampled only; not a success-rate estimate).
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

**Writer:** 53046849455 · **Generation:** 6091 · **Legacy run:** 53046849455
**Main quote time:** 2026-12-31T22:20:37.661018+00:00 · **Legacy report time:** 2026-12-31T22:21:10.427988+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 1037.6 | 94.87 | +1.09% | 0.22x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | HYPE/USD | 71.2 | 94.23 | +0.49% | 0.25x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | CC/USD ⭐ | 0.10227 | 92.65 | +0.10% | 1.31x | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | STRK/USD ⭐ | 0.07715 | 91.04 | +0.38% | 1.29x | STRONG 91/100 | HIGH 55/100 | Watch |
| 5 | PUMP/USD | 0.003719 | 82.43 | -0.08% | 0.22x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 6 | ACU/USD ⭐ | 0.11 | 76.67 | +1.01% | 4.06x | STRONG 98/100 | HIGH 66/100 | Consider small entry |
| 7 | DGAI/USD ⭐ | 0.7469 | 71.53 | +1.20% | 1.02x | STRONG 76/100 | HIGH 68/100 | Watch |
| 8 | ZAMA/USD | 0.03825 | 69.97 | -0.03% | 0.61x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 9 | ETH/USD ⭐ | 1607.15 | 69.64 | +0.59% | 1.62x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 10 | PAXG/USD | 3553.81 | 47.35 | -0.02% | 0.70x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | PENGU/USD | 0.003569 | 31.39 | +0.03% | 0.61x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10223 | 99.58 | +0.10% | 1.31x | 22075 | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD ⭐ | 0.07718 | 87.29 | +0.38% | 1.29x | 17778 | STRONG 84/100 | HIGH 61/100 | Watch |
| 3 | ACU/USD ⭐ | 0.11 | 82.87 | +1.01% | 4.06x | 9239 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | DGAI/USD ⭐ | 0.74691 | 82.70 | +1.20% | 1.02x | 41646 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 5 | ETH/USD ⭐ | 1606.81 | 65.34 | +0.59% | 1.62x | 54672 | STRONG 88/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD, STRK/USD, ACU/USD, DGAI/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
