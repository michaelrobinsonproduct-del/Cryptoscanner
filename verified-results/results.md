# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T23:48:04.259858+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50928103100
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e9bbb91dd7191ed71cc7789c3ba00fb0825afdb1 (atomic ledger/results publication)
**Ledger generation:** 4941 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.07983 | 80.483 | 64.225 | +4.89% | +0.25% | 2.80x | 8.8 | 2026-12-21T23:47:59.727875+00:00 | Not calibrated | STRONG 95/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | AUD/USD | 0.64904 | 59.341 | 44.410 | +0.41% | -0.01% | 2.91x | 0.8 | 2026-12-21T23:47:59.727875+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENSO/USD | 0.3214 | 50.194 | 46.243 | +3.05% | -0.25% | 1.52x | 12.5 | 2026-12-21T23:47:59.727875+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | CAP/USD | 0.095212 | 40.030 | 41.727 | +3.78% | +0.54% | 0.56x | 31.6 | 2026-12-21T23:47:59.727875+00:00 | Not calibrated | WEAK 40/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | PIEVERSE/USD | 3.8558 | 38.217 | 44.909 | +2.34% | -0.03% | 0.35x | 9.3 | 2026-12-21T23:47:59.727875+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 6 | BILL/USD | 0.003523 | 28.078 | 30.185 | +1.50% | -0.40% | 0.99x | 22.7 | 2026-12-21T23:47:59.727875+00:00 | Not calibrated | WEAK 9/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 64.225 | 0.07983 | +0.25% | 2.80x |
| 2 | ENSO/USD | 46.243 | 0.3214 | -0.25% | 1.52x |
| 3 | PIEVERSE/USD | 44.909 | 3.8558 | -0.03% | 0.35x |
| 4 | AUD/USD | 44.410 | 0.64904 | -0.01% | 2.91x |
| 5 | CAP/USD | 41.727 | 0.095212 | +0.54% | 0.56x |
| 6 | BILL/USD | 30.185 | 0.003523 | -0.40% | 0.99x |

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

- Persisted scans: 4941; predictions: 48136; observations: 2985480.
- Matured sampled outcomes across 1/6/24/48h: 141588; gap abstentions: 48438. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50928103100 · **Generation:** 4941 · **Legacy run:** 50928103100
**Main quote time:** 2026-12-21T23:48:04.259858+00:00 · **Legacy report time:** 2026-12-21T23:48:52.047515+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07983 | 80.48 | +0.25% | 2.80x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | AUD/USD | 0.64904 | 59.34 | -0.01% | 2.91x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | ENSO/USD | 0.3214 | 50.19 | -0.25% | 1.52x | WEAK 40/100 | VERY_HIGH 79/100 | Watch |
| 4 | CAP/USD | 0.095212 | 40.03 | +0.54% | 0.56x | WEAK 40/100 | EXTREME 94/100 | Do nothing |
| 5 | PIEVERSE/USD | 3.8558 | 38.22 | -0.03% | 0.35x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 6 | BILL/USD | 0.003523 | 28.08 | -0.40% | 0.99x | WEAK 9/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07976 | 80.57 | +0.25% | 2.80x | 3720 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
