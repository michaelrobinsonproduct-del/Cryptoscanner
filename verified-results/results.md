# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T12:58:18.185447+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47110260867
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 815c490e6a5f464053463640d81e1867e4532ed6 (atomic ledger/results publication)
**Ledger generation:** 2862 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 5.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XAUT/USD | 3732.5 | 72.362 | 56.249 | +2.76% | +0.22% | 8.50x | 0.3 | 2026-12-03T12:58:16.338567+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PAXG/USD | 3736.13 | 69.678 | 75.312 | +2.94% | +0.26% | 0.31x | 0.6 | 2026-12-03T12:58:16.338567+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | CT/USD | 0.1413 | 53.833 | 56.315 | +5.06% | -1.34% | 1.42x | 21.2 | 2026-12-03T12:58:16.338567+00:00 | Not calibrated | WEAK 37/100 | EXTREME 89/100 | Do nothing | WATCH |
| 4 | XPL/USD | 0.0459 | 21.921 | 35.228 | +0.99% | -1.17% | 0.25x | 8.7 | 2026-12-03T12:58:16.338567+00:00 | Not calibrated | WEAK 16/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PAXG/USD | 75.312 | 3736.13 | +0.26% | 0.31x |
| 2 | CT/USD | 56.315 | 0.1413 | -1.34% | 1.42x |
| 3 | XAUT/USD | 56.249 | 3732.5 | +0.22% | 8.50x |
| 4 | XPL/USD | 35.228 | 0.0459 | -1.17% | 0.25x |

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

- Persisted scans: 2862; predictions: 26064; observations: 1735907.
- Matured sampled outcomes across 1/6/24/48h: 72717; gap abstentions: 27207. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 47110260867 · **Generation:** 2862 · **Legacy run:** 47110260867
**Main quote time:** 2026-12-03T12:58:18.185447+00:00 · **Legacy report time:** 2026-12-03T12:59:04.378307+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XAUT/USD ⭐ | 3732.5 | 72.36 | +0.22% | 8.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PAXG/USD | 3736.13 | 69.68 | +0.26% | 0.31x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 3 | CT/USD | 0.1413 | 53.83 | -1.34% | 1.42x | WEAK 37/100 | EXTREME 89/100 | Do nothing |
| 4 | XPL/USD | 0.0459 | 21.92 | -1.17% | 0.25x | WEAK 16/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XAUT/USD ⭐ | 3732.7 | 75.11 | +0.22% | 8.50x | 3305 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
