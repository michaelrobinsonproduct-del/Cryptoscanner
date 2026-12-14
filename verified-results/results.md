# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T20:47:41.074128+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49388417512
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ae1a393ccada1db20834c0b57579dd2c7ae7ef40 (atomic ledger/results publication)
**Ledger generation:** 4157 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04084 | 92.797 | 73.728 | +6.33% | +0.81% | 4.86x | 24.4 | 2026-12-14T20:47:35.849825+00:00 | Not calibrated | STRONG 91/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | SAPIEN/USD | 0.03845 | 76.724 | 71.915 | +6.89% | +0.81% | 1.07x | 10.4 | 2026-12-14T20:47:35.849825+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | TRX/USD | 0.277862 | 45.170 | 41.145 | +0.60% | +0.02% | 1.39x | 0.9 | 2026-12-14T20:47:35.849825+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.07075 | 42.305 | 39.375 | +0.88% | +0.07% | 1.26x | 4.2 | 2026-12-14T20:47:35.849825+00:00 | Not calibrated | MODERATE 46/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 73.728 | 0.04084 | +0.81% | 4.86x |
| 2 | SAPIEN/USD | 71.915 | 0.03845 | +0.81% | 1.07x |
| 3 | TRX/USD | 41.145 | 0.277862 | +0.02% | 1.39x |
| 4 | CC/USD | 39.375 | 0.07075 | +0.07% | 1.26x |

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

- Persisted scans: 4157; predictions: 40010; observations: 2514860.
- Matured sampled outcomes across 1/6/24/48h: 119029; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49388417512 · **Generation:** 4157 · **Legacy run:** 49388417512
**Main quote time:** 2026-12-14T20:47:41.074128+00:00 · **Legacy report time:** 2026-12-14T20:48:06.770154+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04084 | 92.80 | +0.81% | 4.86x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | SAPIEN/USD ⭐ | 0.03845 | 76.72 | +0.81% | 1.07x | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 3 | TRX/USD | 0.277862 | 45.17 | +0.02% | 1.39x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 4 | CC/USD ⭐ | 0.07075 | 42.30 | +0.07% | 1.26x | MODERATE 56/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04075 | 87.43 | +0.81% | 4.86x | 5935 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SAPIEN/USD ⭐ | 0.03839 | 74.00 | +0.81% | 1.07x | 4920 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 3 | CC/USD ⭐ | 0.07075 | 43.56 | +0.07% | 1.26x | 3932 | MODERATE 57/100 | HIGH 60/100 | Watch |

**Same-run overlap:** STRK/USD, SAPIEN/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
