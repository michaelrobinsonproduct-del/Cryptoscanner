# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T10:49:38.319707+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47318748772
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** aa3b392d7175dda4ab7c988864d196d351da90b4 (atomic ledger/results publication)
**Ledger generation:** 2988 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PIEVERSE/USD | 2.8379 | 88.058 | 62.812 | +10.68% | +2.05% | 4.52x | 31.3 | 2026-12-04T10:49:32.136272+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10085 | 83.208 | 94.543 | +7.32% | -2.51% | 1.12x | 10.9 | 2026-12-04T10:49:32.136272+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 3 | SPACE/USD | 0.00621 | 62.386 | 41.657 | +1.55% | +1.98% | 2.08x | 1.6 | 2026-12-04T10:49:32.136272+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Watch | WATCH |
| 4 | STABLE/USD | 0.02296 | 61.901 | 63.517 | +6.05% | +0.83% | 0.42x | 21.8 | 2026-12-04T10:49:32.136272+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.090802 | 49.956 | 35.292 | +0.84% | +0.24% | 2.35x | 6.2 | 2026-12-04T10:49:32.136272+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 6 | WIF/USD | 0.1382 | 47.445 | 45.108 | +2.37% | +0.07% | 1.20x | 7.2 | 2026-12-04T10:49:32.136272+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 7 | DCR/USD | 9.841 | 37.204 | 33.541 | +0.40% | +0.05% | 1.34x | 1.0 | 2026-12-04T10:49:32.136272+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 8 | BILL/USD | 0.004455 | 30.753 | 37.858 | +1.23% | -1.72% | 1.15x | 9.0 | 2026-12-04T10:49:32.136272+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.543 | 0.10085 | -2.51% | 1.12x |
| 2 | STABLE/USD | 63.517 | 0.02296 | +0.83% | 0.42x |
| 3 | PIEVERSE/USD | 62.812 | 2.8379 | +2.05% | 4.52x |
| 4 | WIF/USD | 45.108 | 0.1382 | +0.07% | 1.20x |
| 5 | SPACE/USD | 41.657 | 0.00621 | +1.98% | 2.08x |
| 6 | BILL/USD | 37.858 | 0.004455 | -1.72% | 1.15x |
| 7 | CAP/USD | 35.292 | 0.090802 | +0.24% | 2.35x |
| 8 | DCR/USD | 33.541 | 9.841 | +0.05% | 1.34x |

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

- Persisted scans: 2988; predictions: 27259; observations: 1812653.
- Matured sampled outcomes across 1/6/24/48h: 75037; gap abstentions: 29789. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47318748772 · **Generation:** 2988 · **Legacy run:** 47318748772
**Main quote time:** 2026-12-04T10:49:38.319707+00:00 · **Legacy report time:** 2026-12-04T10:50:33.584688+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 2.8379 | 88.06 | +2.05% | 4.52x | STRONG 99/100 | VERY_HIGH 72/100 | Watch |
| 2 | ALGO/USD | 0.10085 | 83.21 | -2.51% | 1.12x | MODERATE 47/100 | VERY_HIGH 78/100 | Do nothing |
| 3 | SPACE/USD ⭐ | 0.00621 | 62.39 | +1.98% | 2.08x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 4 | STABLE/USD | 0.02296 | 61.90 | +0.83% | 0.42x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 5 | CAP/USD ⭐ | 0.090802 | 49.96 | +0.24% | 2.35x | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 6 | WIF/USD | 0.1382 | 47.45 | +0.07% | 1.20x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 7 | DCR/USD | 9.841 | 37.20 | +0.05% | 1.34x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 8 | BILL/USD | 0.004455 | 30.75 | -1.72% | 1.15x | WEAK 25/100 | VERY_HIGH 77/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 2.8369 | 73.85 | +2.08% | 1.18x | 2017 | MODERATE 67/100 | EXTREME 89/100 | Do nothing |
| 2 | SPACE/USD ⭐ | 0.006197 | 53.33 | +2.66% | 2.57x | 4256 | STRONG 82/100 | VERY_HIGH 79/100 | Watch |
| 3 | CAP/USD ⭐ | 0.090754 | 41.19 | +0.36% | 2.79x | 7081 | STRONG 86/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PIEVERSE/USD, SPACE/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
