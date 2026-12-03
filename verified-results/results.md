# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T11:48:25.499018+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47098842471
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 5700c38240e65ce8f3daf90ccf4ab0f7db6c05d0 (atomic ledger/results publication)
**Ledger generation:** 2855 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 6.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CT/USD | 0.1407 | 79.462 | 49.388 | +4.61% | +3.01% | 5.45x | 28.4 | 2026-12-03T11:48:23.125426+00:00 | Not calibrated | STRONG 85/100 | EXTREME 89/100 | Do nothing | WATCH |
| 2 | PAXG/USD | 3721.17 | 56.936 | 65.662 | +2.53% | -0.13% | 0.19x | 0.0 | 2026-12-03T11:48:23.125426+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | XAUT/USD | 3719.6 | 48.937 | 53.098 | +2.41% | -0.13% | 0.65x | 0.3 | 2026-12-03T11:48:23.125426+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 4 | XPL/USD | 0.04609 | 37.764 | 35.770 | +1.41% | +0.79% | 0.80x | 13.0 | 2026-12-03T11:48:23.125426+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | SHX/USD | 0.003247 | 22.937 | 31.010 | +1.47% | +0.03% | 0.18x | 21.5 | 2026-12-03T11:48:23.125426+00:00 | Not calibrated | WEAK 21/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PAXG/USD | 65.662 | 3721.17 | -0.13% | 0.19x |
| 2 | XAUT/USD | 53.098 | 3719.6 | -0.13% | 0.65x |
| 3 | CT/USD | 49.388 | 0.1407 | +3.01% | 5.45x |
| 4 | XPL/USD | 35.770 | 0.04609 | +0.79% | 0.80x |
| 5 | SHX/USD | 31.010 | 0.003247 | +0.03% | 0.18x |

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

- Persisted scans: 2855; predictions: 26038; observations: 1731639.
- Matured sampled outcomes across 1/6/24/48h: 72698; gap abstentions: 26993. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47098842471 · **Generation:** 2855 · **Legacy run:** 47098842471
**Main quote time:** 2026-12-03T11:48:25.499018+00:00 · **Legacy report time:** 2026-12-03T11:49:06.931433+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1407 | 79.46 | +3.01% | 5.45x | STRONG 95/100 | EXTREME 89/100 | Do nothing |
| 2 | PAXG/USD | 3721.17 | 56.94 | -0.13% | 0.19x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | XAUT/USD | 3719.6 | 48.94 | -0.13% | 0.65x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 4 | XPL/USD | 0.04609 | 37.76 | +0.79% | 0.80x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 5 | SHX/USD | 0.003247 | 22.94 | +0.03% | 0.18x | WEAK 21/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.141 | 84.45 | +3.01% | 5.45x | 2357 | STRONG 97/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
