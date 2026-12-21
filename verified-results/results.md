# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T15:39:40.156989+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50834450840
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 90ea10f0197761c49f2508cf885854e4cc661ef6 (atomic ledger/results publication)
**Ledger generation:** 4895 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 7.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.006039 | 54.105 | 44.179 | +2.34% | -0.21% | 2.10x | 6.6 | 2026-12-21T15:39:37.348365+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | ENSO/USD | 0.3223 | 47.425 | 52.843 | +3.33% | -0.09% | 0.50x | 3.1 | 2026-12-21T15:39:37.348365+00:00 | Not calibrated | WEAK 29/100 | EXTREME 88/100 | Do nothing | WATCH |
| 3 | FUN/USD | 0.00825 | 39.749 | 38.606 | +2.87% | +0.86% | 0.69x | 24.4 | 2026-12-21T15:39:37.348365+00:00 | Not calibrated | WEAK 40/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | AUD/USD | 0.64847 | 30.960 | 39.710 | +0.32% | +0.01% | 0.12x | 1.5 | 2026-12-21T15:39:37.348365+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PROS/USD | 0.6756 | 27.099 | 25.158 | +1.23% | +0.51% | 0.94x | 31.1 | 2026-12-21T15:39:37.348365+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.00039867 | 11.915 | 20.105 | +0.68% | -1.01% | 0.69x | 31.7 | 2026-12-21T15:39:37.348365+00:00 | Not calibrated | WEAK 1/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENSO/USD | 52.843 | 0.3223 | -0.09% | 0.50x |
| 2 | DRIFT/USD | 44.179 | 0.006039 | -0.21% | 2.10x |
| 3 | AUD/USD | 39.710 | 0.64847 | +0.01% | 0.12x |
| 4 | FUN/USD | 38.606 | 0.00825 | +0.86% | 0.69x |
| 5 | PROS/USD | 25.158 | 0.6756 | +0.51% | 0.94x |
| 6 | AKE/USD | 20.105 | 0.00039867 | -1.01% | 0.69x |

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

- Persisted scans: 4895; predictions: 47891; observations: 2957700.
- Matured sampled outcomes across 1/6/24/48h: 141126; gap abstentions: 47684. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50834450840 · **Generation:** 4895 · **Legacy run:** 50834450840
**Main quote time:** 2026-12-21T15:39:40.156989+00:00 · **Legacy report time:** 2026-12-21T15:40:12.466823+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006039 | 54.11 | -0.21% | 2.10x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 2 | ENSO/USD | 0.3223 | 47.43 | -0.09% | 0.50x | WEAK 29/100 | EXTREME 88/100 | Do nothing |
| 3 | FUN/USD | 0.00825 | 39.75 | +0.86% | 0.69x | WEAK 40/100 | EXTREME 94/100 | Do nothing |
| 4 | AUD/USD | 0.64847 | 30.96 | +0.01% | 0.12x | WEAK 35/100 | VERY_HIGH 70/100 | Watch |
| 5 | PROS/USD ⭐ | 0.6756 | 27.10 | +0.51% | 0.94x | WEAK 44/100 | VERY_HIGH 79/100 | Watch |
| 6 | AKE/USD | 0.00039867 | 11.91 | -1.01% | 0.69x | WEAK 1/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD ⭐ | 0.006039 | 60.73 | +0.22% | 2.90x | 3480 | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 2 | PROS/USD ⭐ | 0.6746 | 38.38 | +0.15% | 1.43x | 5602 | MODERATE 54/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** DRIFT/USD, PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
