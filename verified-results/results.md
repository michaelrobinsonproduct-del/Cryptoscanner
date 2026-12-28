# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T00:46:46.928392+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52196485059
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3bdd41a0d9595024515e339b104719573efda92a (atomic ledger/results publication)
**Ledger generation:** 5621 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ICNT/USD | 0.236 | 80.923 | 45.685 | +4.42% | +4.05% | 3.30x | 33.9 | 2026-12-28T00:46:44.025696+00:00 | Not calibrated | STRONG 85/100 | EXTREME 89/100 | Do nothing | WATCH |
| 2 | XDG/USD | 0.0481335 | 56.685 | 56.643 | +0.28% | +0.00% | 1.00x | 0.0 | 2026-12-28T00:46:44.025696+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XMR/USD | 401.26 | 53.366 | 51.631 | +0.41% | -0.16% | 1.25x | 12.5 | 2026-12-28T00:46:44.025696+00:00 | Not calibrated | WEAK 32/100 | HIGH 67/100 | Do nothing | WATCH |
| 4 | MON/USD | 0.00889 | 41.656 | 31.348 | +1.25% | +0.57% | 1.75x | 22.5 | 2026-12-28T00:46:44.025696+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | RIVER/USD | 1.3482 | 33.928 | 36.745 | +1.29% | +0.88% | 0.28x | 9.7 | 2026-12-28T00:46:44.025696+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 56.643 | 0.0481335 | +0.00% | 1.00x |
| 2 | XMR/USD | 51.631 | 401.26 | -0.16% | 1.25x |
| 3 | ICNT/USD | 45.685 | 0.236 | +4.05% | 3.30x |
| 4 | RIVER/USD | 36.745 | 1.3482 | +0.88% | 0.28x |
| 5 | MON/USD | 31.348 | 0.00889 | +0.57% | 1.75x |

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

- Persisted scans: 5621; predictions: 54259; observations: 3394379.
- Matured sampled outcomes across 1/6/24/48h: 164911; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52196485059 · **Generation:** 5621 · **Legacy run:** 52196485059
**Main quote time:** 2026-12-28T00:46:46.928392+00:00 · **Legacy report time:** 2026-12-28T00:47:20.374022+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD | 0.236 | 80.92 | +4.05% | 3.30x | STRONG 85/100 | EXTREME 89/100 | Do nothing |
| 2 | XDG/USD | 0.0481335 | 56.68 | +0.00% | 1.00x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 3 | XMR/USD | 401.26 | 53.37 | -0.16% | 1.25x | WEAK 32/100 | HIGH 67/100 | Do nothing |
| 4 | MON/USD ⭐ | 0.00889 | 41.66 | +0.57% | 1.75x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 5 | RIVER/USD | 1.3482 | 33.93 | +0.88% | 0.28x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00889 | 44.03 | +0.57% | 1.75x | 2980 | STRONG 72/100 | HIGH 66/100 | Watch |
| 2 | DGAI/USD | 0.71429 | 33.91 | +0.37% | 1.16x | 40345 | WEAK 42/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
