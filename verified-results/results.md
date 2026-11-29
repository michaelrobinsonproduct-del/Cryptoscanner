# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T12:28:57.778206+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46262109204
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** ccd0df4551874724753bb1b4c70125b95e4e34a7 (atomic ledger/results publication)
**Ledger generation:** 2300 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0538 | 83.044 | 64.573 | +2.16% | +0.69% | 4.57x | 11.2 | 2026-11-29T12:28:49.488876+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.429e-06 | 65.612 | 52.520 | +1.57% | -0.38% | 4.04x | 5.8 | 2026-11-29T12:28:49.488876+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.04 | 45.735 | 57.778 | +0.51% | -0.57% | 0.08x | 1.6 | 2026-11-29T12:28:49.488876+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | LINK/USD | 9.15733 | 43.493 | 52.785 | +1.30% | -0.22% | 0.18x | 1.7 | 2026-11-29T12:28:49.488876+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | LDO/USD | 0.243 | 28.870 | 21.967 | +1.67% | -1.62% | 14.91x | 41.3 | 2026-11-29T12:28:49.488876+00:00 | Not calibrated | WEAK 29/100 | EXTREME 99/100 | Do nothing | WATCH |
| 6 | SENT/USD | 0.025355 | 25.585 | 28.600 | +0.57% | +0.58% | 0.41x | 13.0 | 2026-11-29T12:28:49.488876+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 64.573 | 0.0538 | +0.69% | 4.57x |
| 2 | HYPE/USD | 57.778 | 63.04 | -0.57% | 0.08x |
| 3 | LINK/USD | 52.785 | 9.15733 | -0.22% | 0.18x |
| 4 | PEPE/USD | 52.520 | 3.429e-06 | -0.38% | 4.04x |
| 5 | SENT/USD | 28.600 | 0.025355 | +0.58% | 0.41x |
| 6 | LDO/USD | 21.967 | 0.243 | -1.62% | 14.91x |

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

- Persisted scans: 2300; predictions: 20035; observations: 1393114.
- Matured sampled outcomes across 1/6/24/48h: 50749; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46262109204 · **Generation:** 2300 · **Legacy run:** 46262109204
**Main quote time:** 2026-11-29T12:28:57.778206+00:00 · **Legacy report time:** 2026-11-29T12:29:58.153566+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0538 | 83.04 | +0.69% | 4.57x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PEPE/USD | 3.429e-06 | 65.61 | -0.38% | 4.04x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 63.04 | 45.73 | -0.57% | 0.08x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | LINK/USD | 9.15733 | 43.49 | -0.22% | 0.18x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | LDO/USD | 0.243 | 28.87 | -1.62% | 14.91x | WEAK 29/100 | EXTREME 99/100 | Do nothing |
| 6 | SENT/USD | 0.025355 | 25.59 | +0.58% | 0.41x | WEAK 38/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05372 | 82.51 | +0.69% | 4.57x | 22419 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
