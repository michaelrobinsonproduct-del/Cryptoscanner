# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T08:49:18.756948+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47069278820
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 050f406be572d2440c5ffb0625629defd6a3cdc2 (atomic ledger/results publication)
**Ledger generation:** 2837 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.1594 | 77.153 | 56.138 | +0.57% | +1.20% | 2.77x | 5.7 | 2026-12-03T08:49:15.831792+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | USELESS/USD | 0.09848 | 47.372 | 39.801 | +1.66% | +2.40% | 0.56x | 21.3 | 2026-12-03T08:49:15.831792+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7792 | 41.770 | 38.160 | +0.46% | -0.70% | 1.71x | 7.7 | 2026-12-03T08:49:15.831792+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4781 | 29.357 | 35.559 | +1.00% | -0.38% | 0.57x | 17.6 | 2026-12-03T08:49:15.831792+00:00 | Not calibrated | WEAK 15/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 56.138 | 3.1594 | +1.20% | 2.77x |
| 2 | USELESS/USD | 39.801 | 0.09848 | +2.40% | 0.56x |
| 3 | TRUMP/USD | 38.160 | 0.7792 | -0.70% | 1.71x |
| 4 | PEARL/USD | 35.559 | 1.4781 | -0.38% | 0.57x |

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

- Persisted scans: 2837; predictions: 25985; observations: 1720659.
- Matured sampled outcomes across 1/6/24/48h: 72623; gap abstentions: 26420. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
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

**Writer:** 47069278820 · **Generation:** 2837 · **Legacy run:** 47069278820
**Main quote time:** 2026-12-03T08:49:18.756948+00:00 · **Legacy report time:** 2026-12-03T08:50:15.967073+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.1594 | 77.15 | +1.20% | 2.77x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | USELESS/USD ⭐ | 0.09848 | 47.37 | +2.40% | 0.56x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 3 | TRUMP/USD | 0.7792 | 41.77 | -0.70% | 1.71x | WEAK 41/100 | HIGH 61/100 | Watch |
| 4 | PEARL/USD | 1.4781 | 29.36 | -0.38% | 0.57x | WEAK 15/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.09848 | 54.03 | +2.13% | 1.10x | 5333 | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
