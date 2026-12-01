# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T21:03:09.615180+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46743878093
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** dee09e932f62e50249527c1872afdf3b68755b73 (atomic ledger/results publication)
**Ledger generation:** 2637 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.284 | 80.482 | 86.314 | +4.67% | -0.19% | 0.51x | 2.7 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002945 | 77.461 | 86.015 | +5.07% | -0.14% | 0.21x | 6.8 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | WLFI/USD | 0.01455 | 75.660 | 71.926 | +11.24% | -0.28% | 1.51x | 20.6 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | SOL/USD | 73.42 | 72.549 | 63.300 | +1.28% | -0.07% | 1.96x | 1.4 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6811 | 71.417 | 66.714 | +1.78% | +0.31% | 1.32x | 1.5 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HYPE/USD | 68.34 | 70.238 | 58.079 | +0.54% | -0.57% | 5.75x | 1.5 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.95894 | 69.111 | 67.463 | +1.81% | +0.11% | 1.11x | 0.4 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | CAP/USD | 0.095085 | 67.524 | 70.908 | +5.79% | -0.71% | 1.02x | 4.9 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1079 | 66.461 | 74.764 | +3.95% | +0.09% | 0.12x | 9.3 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 60410.3 | 65.357 | 65.248 | +1.47% | -0.14% | 1.08x | 0.0 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ETH/USD | 1682.34 | 59.543 | 62.907 | +1.13% | -0.04% | 0.69x | 0.1 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ADA/USD | 0.150503 | 59.300 | 64.468 | +2.26% | -0.12% | 0.54x | 1.7 | 2026-12-01T21:03:03.391498+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 86.314 | 3.284 | -0.19% | 0.51x |
| 2 | PUMP/USD | 86.015 | 0.002945 | -0.14% | 0.21x |
| 3 | ENA/USD | 74.764 | 0.1079 | +0.09% | 0.12x |
| 4 | WLFI/USD | 71.926 | 0.01455 | -0.28% | 1.51x |
| 5 | CAP/USD | 70.908 | 0.095085 | -0.71% | 1.02x |
| 6 | XRP/USD | 67.463 | 0.95894 | +0.11% | 1.11x |
| 7 | SUI/USD | 66.714 | 0.6811 | +0.31% | 1.32x |
| 8 | XBT/USD | 65.248 | 60410.3 | -0.14% | 1.08x |
| 9 | ADA/USD | 64.468 | 0.150503 | -0.12% | 0.54x |
| 10 | SOL/USD | 63.300 | 73.42 | -0.07% | 1.96x |
| 11 | ETH/USD | 62.907 | 1682.34 | -0.04% | 0.69x |
| 12 | HYPE/USD | 58.079 | 68.34 | -0.57% | 5.75x |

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

- Persisted scans: 2637; predictions: 23840; observations: 1598543.
- Matured sampled outcomes across 1/6/24/48h: 63857; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 245 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46743878093 · **Generation:** 2637 · **Legacy run:** 46743878093
**Main quote time:** 2026-12-01T21:03:09.615180+00:00 · **Legacy report time:** 2026-12-01T21:04:18.544684+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.284 | 80.48 | -0.19% | 0.51x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 2 | PUMP/USD | 0.002945 | 77.46 | -0.14% | 0.21x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 3 | WLFI/USD | 0.01455 | 75.66 | -0.28% | 1.51x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 4 | SOL/USD | 73.42 | 72.55 | -0.07% | 1.96x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD ⭐ | 0.6811 | 71.42 | +0.31% | 1.32x | STRONG 91/100 | HIGH 55/100 | Watch |
| 6 | HYPE/USD | 68.34 | 70.24 | -0.57% | 5.75x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD ⭐ | 0.95894 | 69.11 | +0.11% | 1.11x | STRONG 70/100 | HIGH 62/100 | Watch |
| 8 | CAP/USD | 0.095085 | 67.52 | -0.71% | 1.02x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 9 | ENA/USD | 0.1079 | 66.46 | +0.09% | 0.12x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 60410.3 | 65.36 | -0.14% | 1.08x | WEAK 43/100 | HIGH 68/100 | Watch |
| 11 | ETH/USD | 1682.34 | 59.54 | -0.04% | 0.69x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | ADA/USD | 0.150503 | 59.30 | -0.12% | 0.54x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BNB/USD | 569.11 | 80.75 | +0.48% | 3.74x | 3861 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.95865 | 73.92 | +0.11% | 1.11x | 23430 | STRONG 72/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6811 | 72.59 | +0.31% | 1.32x | 6237 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
