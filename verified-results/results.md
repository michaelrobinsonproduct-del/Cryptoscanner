# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T11:54:35.859741+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47328662528
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 22210fa840f6ae255c13ede13aaf11661b164d5b (atomic ledger/results publication)
**Ledger generation:** 2994 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 593; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10303 | 104.671 | 96.115 | +9.64% | -0.27% | 1.99x | 7.8 | 2026-12-04T11:54:31.052523+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02379 | 85.040 | 64.536 | +9.88% | +1.10% | 2.82x | 25.2 | 2026-12-04T11:54:31.052523+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 2.7731 | 66.086 | 75.556 | +8.15% | -0.95% | 0.53x | 5.8 | 2026-12-04T11:54:31.052523+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | RIVER/USD | 0.8995 | 54.380 | 59.431 | +6.25% | -1.02% | 1.01x | 37.8 | 2026-12-04T11:54:31.052523+00:00 | Not calibrated | WEAK 22/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | BASED/USD | 0.04241 | 46.608 | 44.967 | +3.54% | -0.19% | 1.26x | 21.2 | 2026-12-04T11:54:31.052523+00:00 | Not calibrated | WEAK 23/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.09033 | 28.697 | 31.595 | +0.32% | +0.14% | 0.64x | 6.1 | 2026-12-04T11:54:31.052523+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.115 | 0.10303 | -0.27% | 1.99x |
| 2 | PIEVERSE/USD | 75.556 | 2.7731 | -0.95% | 0.53x |
| 3 | STABLE/USD | 64.536 | 0.02379 | +1.10% | 2.82x |
| 4 | RIVER/USD | 59.431 | 0.8995 | -1.02% | 1.01x |
| 5 | BASED/USD | 44.967 | 0.04241 | -0.19% | 1.26x |
| 6 | CAP/USD | 31.595 | 0.09033 | +0.14% | 0.64x |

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

- Persisted scans: 2994; predictions: 27301; observations: 1816275.
- Matured sampled outcomes across 1/6/24/48h: 75142; gap abstentions: 29838. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47328662528 · **Generation:** 2994 · **Legacy run:** 47328662528
**Main quote time:** 2026-12-04T11:54:35.859741+00:00 · **Legacy report time:** 2026-12-04T11:55:32.712919+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10303 | 104.67 | -0.27% | 1.99x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | STABLE/USD ⭐ | 0.02379 | 85.04 | +1.10% | 2.82x | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 3 | PIEVERSE/USD | 2.7731 | 66.09 | -0.95% | 0.53x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 4 | RIVER/USD | 0.8995 | 54.38 | -1.02% | 1.01x | WEAK 22/100 | EXTREME 89/100 | Do nothing |
| 5 | BASED/USD | 0.04241 | 46.61 | -0.19% | 1.26x | WEAK 23/100 | EXTREME 85/100 | Do nothing |
| 6 | CAP/USD | 0.09033 | 28.70 | +0.14% | 0.64x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10312 | 89.13 | +0.52% | 1.65x | 47345 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STABLE/USD ⭐ | 0.02388 | 81.97 | +0.89% | 3.87x | 3829 | STRONG 91/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ALGO/USD, STABLE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
