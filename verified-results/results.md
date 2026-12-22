# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T01:53:41.917453+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50948439727
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6249bc5988702bb76ecc24d414055d1167e6c312 (atomic ledger/results publication)
**Ledger generation:** 4954 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 41.9 | 69.830 | 56.273 | +0.58% | +0.31% | 2.20x | 2.4 | 2026-12-22T01:53:34.754493+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15144 | 68.122 | 66.873 | +2.55% | +0.72% | 0.76x | 11.9 | 2026-12-22T01:53:34.754493+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 3 | FET/USD | 0.08 | 57.606 | 37.581 | +1.27% | +1.00% | 5.34x | 12.5 | 2026-12-22T01:53:34.754493+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002599 | 24.897 | 29.239 | +0.35% | +0.35% | 0.39x | 11.5 | 2026-12-22T01:53:34.754493+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | ZBCN/USD | 0.001415 | 12.509 | 16.951 | +0.57% | +0.28% | 0.41x | 35.4 | 2026-12-22T01:53:34.754493+00:00 | Not calibrated | WEAK 21/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 66.873 | 0.15144 | +0.72% | 0.76x |
| 2 | LTC/USD | 56.273 | 41.9 | +0.31% | 2.20x |
| 3 | FET/USD | 37.581 | 0.08 | +1.00% | 5.34x |
| 4 | PUMP/USD | 29.239 | 0.002599 | +0.35% | 0.39x |
| 5 | ZBCN/USD | 16.951 | 0.001415 | +0.28% | 0.41x |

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

- Persisted scans: 4954; predictions: 48175; observations: 2993332.
- Matured sampled outcomes across 1/6/24/48h: 141748; gap abstentions: 48543. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50948439727 · **Generation:** 4954 · **Legacy run:** 50948439727
**Main quote time:** 2026-12-22T01:53:41.917453+00:00 · **Legacy report time:** 2026-12-22T01:54:15.068073+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.9 | 69.83 | +0.31% | 2.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ONDO/USD | 0.15144 | 68.12 | +0.72% | 0.76x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 3 | FET/USD ⭐ | 0.08 | 57.61 | +1.00% | 5.34x | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 4 | PUMP/USD | 0.002599 | 24.90 | +0.35% | 0.39x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 5 | ZBCN/USD | 0.001415 | 12.51 | +0.28% | 0.41x | WEAK 21/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 41.9 | 58.93 | +0.31% | 2.20x | 12423 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1488.29 | 55.50 | +0.63% | 1.53x | 42991 | STRONG 73/100 | HIGH 55/100 | Watch |
| 3 | FET/USD ⭐ | 0.08 | 51.18 | +1.00% | 5.34x | 4185 | STRONG 86/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** LTC/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
