# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T01:11:36.712494+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46551068750
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 84b46cf075629471a543880e098cc1fa513ac559 (atomic ledger/results publication)
**Ledger generation:** 2518 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XTEN/USD | 0.1402 | 99.343 | 86.251 | +5.49% | +2.42% | 1.10x | 7.1 | 2026-12-01T01:11:29.661061+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | SKY/USD | 0.05 | 51.885 | 34.977 | +0.34% | +0.38% | 33.29x | 8.0 | 2026-12-01T01:11:29.661061+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 3 | SYRUP/USD | 0.07176 | 33.710 | 38.114 | +2.46% | +0.86% | 0.13x | 20.9 | 2026-12-01T01:11:29.661061+00:00 | Not calibrated | WEAK 37/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | ENA/USD | 0.1041 | 23.238 | 27.713 | +0.29% | +0.19% | 0.46x | 19.2 | 2026-12-01T01:11:29.661061+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | AKE/USD | 0.00090523 | 15.106 | 33.376 | +1.66% | -3.39% | 0.87x | 23.0 | 2026-12-01T01:11:29.661061+00:00 | Not calibrated | WEAK 3/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XTEN/USD | 86.251 | 0.1402 | +2.42% | 1.10x |
| 2 | SYRUP/USD | 38.114 | 0.07176 | +0.86% | 0.13x |
| 3 | SKY/USD | 34.977 | 0.05 | +0.38% | 33.29x |
| 4 | AKE/USD | 33.376 | 0.00090523 | -3.39% | 0.87x |
| 5 | ENA/USD | 27.713 | 0.1041 | +0.19% | 0.46x |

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

- Persisted scans: 2518; predictions: 22448; observations: 1525927.
- Matured sampled outcomes across 1/6/24/48h: 58910; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46551068750 · **Generation:** 2518 · **Legacy run:** 46551068750
**Main quote time:** 2026-12-01T01:11:36.712494+00:00 · **Legacy report time:** 2026-12-01T01:12:35.331904+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD ⭐ | 0.1402 | 99.34 | +2.42% | 1.10x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | SKY/USD ⭐ | 0.05 | 51.88 | +0.38% | 33.29x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 3 | SYRUP/USD | 0.07176 | 33.71 | +0.86% | 0.13x | WEAK 37/100 | EXTREME 94/100 | Do nothing |
| 4 | ENA/USD | 0.1041 | 23.24 | +0.19% | 0.46x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | AKE/USD | 0.00090523 | 15.11 | -3.39% | 0.87x | WEAK 3/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD ⭐ | 0.1419 | 90.64 | +2.42% | 1.10x | 11788 | STRONG 80/100 | VERY_HIGH 74/100 | Watch |
| 2 | WLFI/USD | 0.01331 | 62.00 | +2.50% | 8.13x | 2735 | STRONG 71/100 | VERY_HIGH 82/100 | Watch |
| 3 | SKY/USD ⭐ | 0.05004 | 40.16 | +0.38% | 33.29x | 6712 | STRONG 85/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** XTEN/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
