# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T05:03:52.210313+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47039281944
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 0df0ce125436c6bb7dd0ad194b39ed8bc846d756 (atomic ledger/results publication)
**Ledger generation:** 2821 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.1022 | 70.422 | 57.399 | +5.50% | -0.40% | 4.58x | 38.2 | 2026-12-03T05:03:45.996711+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2061 | 63.684 | 67.680 | +2.06% | -0.16% | 0.68x | 3.4 | 2026-12-03T05:03:45.996711+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SPK/USD | 0.014011 | 61.469 | 51.654 | +4.61% | -1.04% | 3.96x | 22.9 | 2026-12-03T05:03:45.996711+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 89/100 | Do nothing | WATCH |
| 4 | NIGHT/USD | 0.04856 | 60.964 | 53.242 | +1.85% | +0.25% | 1.65x | 8.2 | 2026-12-03T05:03:45.996711+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SENT/USD | 0.026774 | 51.920 | 43.928 | +2.25% | +0.52% | 1.54x | 7.1 | 2026-12-03T05:03:45.996711+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7838 | 40.992 | 42.394 | +1.06% | -0.06% | 0.89x | 7.7 | 2026-12-03T05:03:45.996711+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | BILL/USD | 0.005765 | 40.644 | 38.424 | +1.34% | +0.92% | 0.76x | 17.4 | 2026-12-03T05:03:45.996711+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 8 | W/USD | 0.009006 | 40.570 | 39.125 | +1.49% | -0.21% | 1.25x | 5.6 | 2026-12-03T05:03:45.996711+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.38e-06 | 36.417 | 43.224 | +0.84% | -0.47% | 0.55x | 5.9 | 2026-12-03T05:03:45.996711+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | CAP/USD | 0.092677 | 33.427 | 35.618 | +0.71% | +0.09% | 0.73x | 5.9 | 2026-12-03T05:03:45.996711+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | WLD/USD | 0.241 | 23.461 | 33.082 | +0.67% | -0.49% | 0.29x | 8.3 | 2026-12-03T05:03:45.996711+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 67.680 | 3.2061 | -0.16% | 0.68x |
| 2 | USELESS/USD | 57.399 | 0.1022 | -0.40% | 4.58x |
| 3 | NIGHT/USD | 53.242 | 0.04856 | +0.25% | 1.65x |
| 4 | SPK/USD | 51.654 | 0.014011 | -1.04% | 3.96x |
| 5 | SENT/USD | 43.928 | 0.026774 | +0.52% | 1.54x |
| 6 | PEPE/USD | 43.224 | 3.38e-06 | -0.47% | 0.55x |
| 7 | TRUMP/USD | 42.394 | 0.7838 | -0.06% | 0.89x |
| 8 | W/USD | 39.125 | 0.009006 | -0.21% | 1.25x |
| 9 | BILL/USD | 38.424 | 0.005765 | +0.92% | 0.76x |
| 10 | CAP/USD | 35.618 | 0.092677 | +0.09% | 0.73x |
| 11 | WLD/USD | 33.082 | 0.241 | -0.49% | 0.29x |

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

- Persisted scans: 2821; predictions: 25892; observations: 1710899.
- Matured sampled outcomes across 1/6/24/48h: 72167; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 381 (sampled only; not a success-rate estimate).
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

**Writer:** 47039281944 · **Generation:** 2821 · **Legacy run:** 47039281944
**Main quote time:** 2026-12-03T05:03:52.210313+00:00 · **Legacy report time:** 2026-12-03T05:04:49.418990+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.1022 | 70.42 | -0.40% | 4.58x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 2 | NEAR/USD | 3.2061 | 63.68 | -0.16% | 0.68x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 3 | SPK/USD | 0.014011 | 61.47 | -1.04% | 3.96x | MODERATE 51/100 | EXTREME 89/100 | Do nothing |
| 4 | NIGHT/USD ⭐ | 0.04856 | 60.96 | +0.25% | 1.65x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 5 | SENT/USD ⭐ | 0.026774 | 51.92 | +0.52% | 1.54x | STRONG 81/100 | HIGH 60/100 | Consider small entry |
| 6 | TRUMP/USD | 0.7838 | 40.99 | -0.06% | 0.89x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 7 | BILL/USD | 0.005765 | 40.64 | +0.92% | 0.76x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 8 | W/USD | 0.009006 | 40.57 | -0.21% | 1.25x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | PEPE/USD | 3.38e-06 | 36.42 | -0.47% | 0.55x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | CAP/USD | 0.092677 | 33.43 | +0.09% | 0.73x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 11 | WLD/USD | 0.241 | 23.46 | -0.49% | 0.29x | WEAK 17/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04851 | 57.51 | +0.25% | 1.65x | 13735 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 2 | SENT/USD ⭐ | 0.02677 | 54.33 | +0.52% | 1.54x | 7455 | STRONG 82/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
