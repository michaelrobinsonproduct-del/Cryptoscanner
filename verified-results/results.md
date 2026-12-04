# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T11:11:59.284193+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47321834857
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e552bdfec6cc14c928fe08326616ecd5cdadedf2 (atomic ledger/results publication)
**Ledger generation:** 2990 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10397 | 103.562 | 95.672 | +10.64% | +2.20% | 0.69x | 8.7 | 2026-12-04T11:11:53.058367+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | RIVER/USD | 0.9004 | 88.876 | 67.350 | +6.35% | +4.00% | 1.15x | 23.3 | 2026-12-04T11:11:53.058367+00:00 | Not calibrated | MODERATE 69/100 | EXTREME 89/100 | Do nothing | WATCH |
| 3 | PIEVERSE/USD | 2.8061 | 69.283 | 70.009 | +9.44% | +0.67% | 0.59x | 17.0 | 2026-12-04T11:11:53.058367+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | STABLE/USD | 0.02298 | 64.881 | 59.835 | +6.14% | -0.13% | 1.57x | 30.5 | 2026-12-04T11:11:53.058367+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | CAP/USD | 0.090733 | 45.729 | 35.110 | +0.77% | +0.06% | 2.03x | 5.4 | 2026-12-04T11:11:53.058367+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 6 | SPACE/USD | 0.006147 | 29.081 | 34.419 | +0.52% | +0.10% | 0.42x | 1.6 | 2026-12-04T11:11:53.058367+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | SPX/USD | 0.2669 | 18.839 | 26.555 | +0.34% | -0.26% | 0.36x | 18.7 | 2026-12-04T11:11:53.058367+00:00 | Not calibrated | WEAK 9/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.672 | 0.10397 | +2.20% | 0.69x |
| 2 | PIEVERSE/USD | 70.009 | 2.8061 | +0.67% | 0.59x |
| 3 | RIVER/USD | 67.350 | 0.9004 | +4.00% | 1.15x |
| 4 | STABLE/USD | 59.835 | 0.02298 | -0.13% | 1.57x |
| 5 | CAP/USD | 35.110 | 0.090733 | +0.06% | 2.03x |
| 6 | SPACE/USD | 34.419 | 0.006147 | +0.10% | 0.42x |
| 7 | SPX/USD | 26.555 | 0.2669 | -0.26% | 0.36x |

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

- Persisted scans: 2990; predictions: 27273; observations: 1813871.
- Matured sampled outcomes across 1/6/24/48h: 75070; gap abstentions: 29806. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47321834857 · **Generation:** 2990 · **Legacy run:** 47321834857
**Main quote time:** 2026-12-04T11:11:59.284193+00:00 · **Legacy report time:** 2026-12-04T11:12:48.642227+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10397 | 103.56 | +2.20% | 0.69x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 2 | RIVER/USD ⭐ | 0.9004 | 88.88 | +4.00% | 1.15x | STRONG 79/100 | EXTREME 89/100 | Do nothing |
| 3 | PIEVERSE/USD | 2.8061 | 69.28 | +0.67% | 0.59x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 4 | STABLE/USD | 0.02298 | 64.88 | -0.13% | 1.57x | WEAK 42/100 | VERY_HIGH 78/100 | Watch |
| 5 | CAP/USD ⭐ | 0.090733 | 45.73 | +0.06% | 2.03x | STRONG 78/100 | HIGH 60/100 | Watch |
| 6 | SPACE/USD | 0.006147 | 29.08 | +0.10% | 0.42x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 7 | SPX/USD | 0.2669 | 18.84 | -0.26% | 0.36x | WEAK 9/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 0.9004 | 78.58 | +4.00% | 1.15x | 2312 | STRONG 74/100 | EXTREME 89/100 | Do nothing |
| 2 | CAP/USD ⭐ | 0.090643 | 37.96 | +0.06% | 2.03x | 6962 | STRONG 74/100 | HIGH 60/100 | Watch |

**Same-run overlap:** RIVER/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
