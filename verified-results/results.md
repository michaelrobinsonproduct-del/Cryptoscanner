# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T09:04:22.202094+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51924101476
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1dbf0fd91a669e9c1a64682d4ac22bfecd8bfad9 (atomic ledger/results publication)
**Ledger generation:** 5459 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09117 | 63.169 | 55.095 | +2.77% | -0.15% | 1.88x | 7.7 | 2026-12-26T09:04:19.107920+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 2 | W/USD | 0.006517 | 52.590 | 42.404 | +2.55% | +0.60% | 1.72x | 12.3 | 2026-12-26T09:04:19.107920+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | DCR/USD | 7.65 | 46.267 | 29.629 | +0.59% | +0.33% | 3.78x | 10.5 | 2026-12-26T09:04:19.107920+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.71722 | 41.507 | 46.805 | +1.69% | -1.01% | 0.97x | 17.3 | 2026-12-26T09:04:19.107920+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.106611 | 41.348 | 46.382 | +1.75% | +0.13% | 0.43x | 10.2 | 2026-12-26T09:04:19.107920+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 55.095 | 0.09117 | -0.15% | 1.88x |
| 2 | DGAI/USD | 46.805 | 0.71722 | -1.01% | 0.97x |
| 3 | CAP/USD | 46.382 | 0.106611 | +0.13% | 0.43x |
| 4 | W/USD | 42.404 | 0.006517 | +0.60% | 1.72x |
| 5 | DCR/USD | 29.629 | 7.65 | +0.33% | 3.78x |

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

- Persisted scans: 5459; predictions: 52952; observations: 3296587.
- Matured sampled outcomes across 1/6/24/48h: 159126; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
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

**Writer:** 51924101476 · **Generation:** 5459 · **Legacy run:** 51924101476
**Main quote time:** 2026-12-26T09:04:22.202094+00:00 · **Legacy report time:** 2026-12-26T09:04:47.695747+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09117 | 63.17 | -0.15% | 1.88x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 2 | W/USD ⭐ | 0.006517 | 52.59 | +0.60% | 1.72x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 3 | DCR/USD ⭐ | 7.65 | 46.27 | +0.33% | 3.78x | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 4 | DGAI/USD | 0.71722 | 41.51 | -1.01% | 0.97x | WEAK 21/100 | VERY_HIGH 78/100 | Do nothing |
| 5 | CAP/USD | 0.106611 | 41.35 | +0.13% | 0.43x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | W/USD ⭐ | 0.006517 | 43.54 | +0.60% | 1.72x | 943 | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 2 | DCR/USD ⭐ | 7.65 | 33.69 | +0.33% | 3.78x | 2061 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** W/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
