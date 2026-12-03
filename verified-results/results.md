# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T11:38:43.487255+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47097250481
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 99449d0770bab00558bd547409eea3c026311efc (atomic ledger/results publication)
**Ledger generation:** 2854 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 5.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CT/USD | 0.1402 | 56.369 | 39.552 | +4.24% | +0.36% | 6.50x | 42.9 | 2026-12-03T11:38:41.513367+00:00 | Not calibrated | MODERATE 68/100 | EXTREME 89/100 | Do nothing | WATCH |
| 2 | PAXG/USD | 3706.37 | 53.341 | 61.894 | +2.12% | -0.38% | 0.33x | 1.6 | 2026-12-03T11:38:41.513367+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | XAUT/USD | 3704.8 | 49.075 | 50.191 | +2.00% | -0.35% | 1.07x | 0.3 | 2026-12-03T11:38:41.513367+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | SHX/USD | 0.003237 | 13.462 | 21.077 | +1.16% | +0.40% | 0.04x | 37.0 | 2026-12-03T11:38:41.513367+00:00 | Not calibrated | WEAK 22/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PAXG/USD | 61.894 | 3706.37 | -0.38% | 0.33x |
| 2 | XAUT/USD | 50.191 | 3704.8 | -0.35% | 1.07x |
| 3 | CT/USD | 39.552 | 0.1402 | +0.36% | 6.50x |
| 4 | SHX/USD | 21.077 | 0.003237 | +0.40% | 0.04x |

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

- Persisted scans: 2854; predictions: 26033; observations: 1731029.
- Matured sampled outcomes across 1/6/24/48h: 72696; gap abstentions: 26981. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 47097250481 · **Generation:** 2854 · **Legacy run:** 47097250481
**Main quote time:** 2026-12-03T11:38:43.487255+00:00 · **Legacy report time:** 2026-12-03T11:39:36.975249+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1402 | 56.37 | +0.36% | 6.50x | STRONG 78/100 | EXTREME 89/100 | Do nothing |
| 2 | PAXG/USD | 3706.37 | 53.34 | -0.38% | 0.33x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | XAUT/USD | 3704.8 | 49.07 | -0.35% | 1.07x | WEAK 35/100 | VERY_HIGH 73/100 | Watch |
| 4 | SHX/USD | 0.003237 | 13.46 | +0.40% | 0.04x | WEAK 22/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD ⭐ | 0.1403 | 76.99 | +0.36% | 6.50x | 2292 | STRONG 88/100 | EXTREME 89/100 | Do nothing |
| 2 | XPL/USD | 0.04565 | 37.11 | +0.13% | 10.97x | 3375 | MODERATE 64/100 | HIGH 60/100 | Watch |

**Same-run overlap:** CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
