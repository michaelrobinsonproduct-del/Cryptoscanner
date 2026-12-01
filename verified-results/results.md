# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T01:41:25.942450+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46555082748
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 89c85aae8322ab70111775a533a6a677305249e8 (atomic ledger/results publication)
**Ledger generation:** 2521 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SYRUP/USD | 0.07215 | 65.845 | 42.316 | +3.01% | +1.71% | 20.65x | 20.8 | 2026-12-01T01:41:21.345577+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 2 | VVV/USD | 24.505 | 65.578 | 54.239 | +0.53% | +1.74% | 1.26x | 9.0 | 2026-12-01T01:41:21.345577+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.05203 | 49.083 | 49.914 | +0.33% | +0.35% | 0.74x | 1.9 | 2026-12-01T01:41:21.345577+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.0804 | 42.293 | 41.012 | +1.50% | +0.20% | 1.03x | 6.2 | 2026-12-01T01:41:21.345577+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.7478 | 30.472 | 31.759 | +0.28% | +0.16% | 0.79x | 10.7 | 2026-12-01T01:41:21.345577+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 6 | AKT/USD | 0.4868 | 26.284 | 26.477 | +0.31% | -0.02% | 0.99x | 14.4 | 2026-12-01T01:41:21.345577+00:00 | Not calibrated | WEAK 13/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 54.239 | 24.505 | +1.74% | 1.26x |
| 2 | NIGHT/USD | 49.914 | 0.05203 | +0.35% | 0.74x |
| 3 | SYRUP/USD | 42.316 | 0.07215 | +1.71% | 20.65x |
| 4 | ALGO/USD | 41.012 | 0.0804 | +0.20% | 1.03x |
| 5 | TRUMP/USD | 31.759 | 0.7478 | +0.16% | 0.79x |
| 6 | AKT/USD | 26.477 | 0.4868 | -0.02% | 0.99x |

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

- Persisted scans: 2521; predictions: 22458; observations: 1527757.
- Matured sampled outcomes across 1/6/24/48h: 59013; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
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

**Writer:** 46555082748 · **Generation:** 2521 · **Legacy run:** 46555082748
**Main quote time:** 2026-12-01T01:41:25.942450+00:00 · **Legacy report time:** 2026-12-01T01:42:20.464652+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.07215 | 65.84 | +1.71% | 20.65x | STRONG 88/100 | VERY_HIGH 79/100 | Watch |
| 2 | VVV/USD ⭐ | 24.505 | 65.58 | +1.74% | 1.26x | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD | 0.05203 | 49.08 | +0.35% | 0.74x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.0804 | 42.29 | +0.20% | 1.03x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 5 | TRUMP/USD | 0.7478 | 30.47 | +0.16% | 0.79x | WEAK 30/100 | VERY_HIGH 73/100 | Do nothing |
| 6 | AKT/USD | 0.4868 | 26.28 | -0.02% | 0.99x | WEAK 13/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.07215 | 71.68 | +1.71% | 20.65x | 2572 | STRONG 96/100 | VERY_HIGH 73/100 | Watch |
| 2 | ICNT/USD | 0.3275 | 69.73 | +0.21% | 1.43x | 2066 | MODERATE 65/100 | VERY_HIGH 82/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.0804 | 55.42 | +0.20% | 1.03x | 2840 | MODERATE 63/100 | HIGH 67/100 | Watch |
| 4 | VVV/USD ⭐ | 24.505 | 49.68 | +1.74% | 1.26x | 9049 | MODERATE 65/100 | HIGH 61/100 | Watch |

**Same-run overlap:** SYRUP/USD, VVV/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
