# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T23:13:10.802419+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46200215390
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** bba59ada3301f76f0f3debafdf298dd60ade6830 (atomic ledger/results publication)
**Ledger generation:** 2219 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 431.59 | 91.733 | 86.584 | +5.97% | +0.52% | 1.26x | 20.4 | 2026-11-28T23:13:05.896452+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05274 | 84.064 | 84.166 | +4.98% | +0.36% | 0.81x | 5.7 | 2026-11-28T23:13:05.896452+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SENT/USD | 0.025189 | 75.532 | 72.356 | +6.22% | +1.14% | 0.75x | 5.2 | 2026-11-28T23:13:05.896452+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | BCH/USD | 210.95 | 63.439 | 47.374 | +1.91% | +0.21% | 3.49x | 4.7 | 2026-11-28T23:13:05.896452+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 5 | VVV/USD | 25.979 | 56.235 | 40.022 | +0.89% | +0.24% | 7.34x | 9.6 | 2026-11-28T23:13:05.896452+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 86.584 | 431.59 | +0.52% | 1.26x |
| 2 | NIGHT/USD | 84.166 | 0.05274 | +0.36% | 0.81x |
| 3 | SENT/USD | 72.356 | 0.025189 | +1.14% | 0.75x |
| 4 | BCH/USD | 47.374 | 210.95 | +0.21% | 3.49x |
| 5 | VVV/USD | 40.022 | 25.979 | +0.24% | 7.34x |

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

- Persisted scans: 2219; predictions: 19558; observations: 1343820.
- Matured sampled outcomes across 1/6/24/48h: 48136; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46200215390 · **Generation:** 2219 · **Legacy run:** 46200215390
**Main quote time:** 2026-11-28T23:13:10.802419+00:00 · **Legacy report time:** 2026-11-28T23:14:00.035558+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 431.59 | 91.73 | +0.52% | 1.26x | STRONG 81/100 | HIGH 67/100 | Watch |
| 2 | NIGHT/USD | 0.05274 | 84.06 | +0.36% | 0.81x | STRONG 72/100 | HIGH 62/100 | Watch |
| 3 | SENT/USD | 0.025189 | 75.53 | +1.14% | 0.75x | MODERATE 68/100 | VERY_HIGH 82/100 | Watch |
| 4 | BCH/USD ⭐ | 210.95 | 63.44 | +0.21% | 3.49x | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 5 | VVV/USD ⭐ | 25.979 | 56.23 | +0.24% | 7.34x | STRONG 93/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 430.91 | 87.58 | +0.52% | 1.26x | 17054 | STRONG 79/100 | HIGH 67/100 | Watch |
| 2 | BCH/USD ⭐ | 211.11 | 61.76 | +0.21% | 3.49x | 2504 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 25.979 | 46.57 | +0.24% | 7.34x | 5553 | STRONG 88/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, BCH/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
