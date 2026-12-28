# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T07:40:50.601211+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52248973483
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 02183cb7fad48894df9b5921596996ad52f66896 (atomic ledger/results publication)
**Ledger generation:** 5649 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ICNT/USD | 0.2475 | 82.208 | 56.941 | +9.51% | +2.05% | 3.13x | 40.4 | 2026-12-28T07:40:47.161514+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10254 | 60.767 | 48.676 | +0.32% | -0.58% | 8.03x | 5.8 | 2026-12-28T07:40:47.161514+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.759e-06 | 55.139 | 39.873 | +0.29% | +0.05% | 3.33x | 2.7 | 2026-12-28T07:40:47.161514+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 32.445 | 51.822 | 48.844 | +0.80% | +0.41% | 1.10x | 8.9 | 2026-12-28T07:40:47.161514+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.72202 | 41.905 | 39.236 | +1.28% | +0.52% | 1.01x | 25.9 | 2026-12-28T07:40:47.161514+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | TRUST/USD | 0.08491 | 24.047 | 44.436 | +2.20% | -3.87% | 0.90x | 7.1 | 2026-12-28T07:40:47.161514+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ICNT/USD | 56.941 | 0.2475 | +2.05% | 3.13x |
| 2 | VVV/USD | 48.844 | 32.445 | +0.41% | 1.10x |
| 3 | ALGO/USD | 48.676 | 0.10254 | -0.58% | 8.03x |
| 4 | TRUST/USD | 44.436 | 0.08491 | -3.87% | 0.90x |
| 5 | PEPE/USD | 39.873 | 3.759e-06 | +0.05% | 3.33x |
| 6 | DGAI/USD | 39.236 | 0.72202 | +0.52% | 1.01x |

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

- Persisted scans: 5649; predictions: 54381; observations: 3411291.
- Matured sampled outcomes across 1/6/24/48h: 165588; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52248973483 · **Generation:** 5649 · **Legacy run:** 52248973483
**Main quote time:** 2026-12-28T07:40:50.601211+00:00 · **Legacy report time:** 2026-12-28T07:41:15.107372+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.2475 | 82.21 | +2.05% | 3.13x | STRONG 91/100 | VERY_HIGH 82/100 | Watch |
| 2 | ALGO/USD | 0.10254 | 60.77 | -0.58% | 8.03x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.759e-06 | 55.14 | +0.05% | 3.33x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD ⭐ | 32.445 | 51.82 | +0.41% | 1.10x | STRONG 71/100 | HIGH 62/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.72202 | 41.91 | +0.52% | 1.01x | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |
| 6 | TRUST/USD | 0.08491 | 24.05 | -3.87% | 0.90x | WEAK 17/100 | VERY_HIGH 77/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.2475 | 85.45 | +2.05% | 3.13x | 3789 | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 2 | DGAI/USD ⭐ | 0.72196 | 46.78 | +0.52% | 1.01x | 41927 | MODERATE 58/100 | VERY_HIGH 74/100 | Watch |
| 3 | VVV/USD ⭐ | 32.445 | 43.83 | +0.41% | 1.10x | 6820 | MODERATE 67/100 | HIGH 62/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.759e-06 | 43.53 | +0.05% | 3.33x | 3061 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ICNT/USD, PEPE/USD, VVV/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
