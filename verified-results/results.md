# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T02:01:37.889529+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52205543954
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cc118258ba6fb11c5f2601b7c0703c44ffd25e28 (atomic ledger/results publication)
**Ledger generation:** 5626 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.08906 | 52.639 | 37.714 | +0.44% | +0.45% | 2.27x | 1.1 | 2026-12-28T02:01:35.346458+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 2 | AKT/USD | 0.3463 | 46.067 | 32.222 | +0.49% | -0.23% | 175.41x | 8.7 | 2026-12-28T02:01:35.346458+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.735 | 38.309 | 29.569 | +0.42% | +0.16% | 1.79x | 9.5 | 2026-12-28T02:01:35.346458+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 4 | SKY/USD | 0.04427 | 35.034 | 32.705 | +0.50% | -0.07% | 1.27x | 4.5 | 2026-12-28T02:01:35.346458+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | RIVER/USD | 1.3655 | 31.150 | 30.519 | +2.59% | +0.45% | 0.84x | 40.5 | 2026-12-28T02:01:35.346458+00:00 | Not calibrated | WEAK 31/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 37.714 | 0.08906 | +0.45% | 2.27x |
| 2 | SKY/USD | 32.705 | 0.04427 | -0.07% | 1.27x |
| 3 | AKT/USD | 32.222 | 0.3463 | -0.23% | 175.41x |
| 4 | RIVER/USD | 30.519 | 1.3655 | +0.45% | 0.84x |
| 5 | TRUMP/USD | 29.569 | 0.735 | +0.16% | 1.79x |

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

- Persisted scans: 5626; predictions: 54289; observations: 3397399.
- Matured sampled outcomes across 1/6/24/48h: 165025; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52205543954 · **Generation:** 5626 · **Legacy run:** 52205543954
**Main quote time:** 2026-12-28T02:01:37.889529+00:00 · **Legacy report time:** 2026-12-28T02:02:13.400250+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08906 | 52.64 | +0.45% | 2.27x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 2 | AKT/USD | 0.3463 | 46.07 | -0.23% | 175.41x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.735 | 38.31 | +0.16% | 1.79x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 4 | SKY/USD | 0.04427 | 35.03 | -0.07% | 1.27x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |
| 5 | RIVER/USD | 1.3655 | 31.15 | +0.45% | 0.84x | WEAK 31/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08902 | 40.05 | +0.45% | 2.27x | 4572 | STRONG 85/100 | HIGH 60/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.735 | 24.88 | +0.16% | 1.79x | 1345 | MODERATE 57/100 | HIGH 67/100 | Watch |

**Same-run overlap:** CC/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
