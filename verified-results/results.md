# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T13:16:45.989351+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52301723403
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7666b0567b713c9f302530bd0d38bda9e9c19be9 (atomic ledger/results publication)
**Ledger generation:** 5672 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.4442 | 81.391 | 64.897 | +8.50% | +3.19% | 1.05x | 25.6 | 2026-12-28T13:16:43.123386+00:00 | Not calibrated | MODERATE 66/100 | EXTREME 89/100 | Do nothing | WATCH |
| 2 | AKE/USD | 0.00038646 | 63.952 | 58.277 | +9.29% | +2.23% | 0.45x | 35.9 | 2026-12-28T13:16:43.123386+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | VVV/USD | 32.461 | 46.903 | 50.270 | +0.85% | -0.05% | 0.69x | 8.0 | 2026-12-28T13:16:43.123386+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | ALGO/USD | 0.1032 | 36.125 | 45.519 | +0.97% | -0.35% | 0.23x | 8.7 | 2026-12-28T13:16:43.123386+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RIVER/USD | 64.897 | 1.4442 | +3.19% | 1.05x |
| 2 | AKE/USD | 58.277 | 0.00038646 | +2.23% | 0.45x |
| 3 | VVV/USD | 50.270 | 32.461 | -0.05% | 0.69x |
| 4 | ALGO/USD | 45.519 | 0.1032 | -0.35% | 0.23x |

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

- Persisted scans: 5672; predictions: 54453; observations: 3425195.
- Matured sampled outcomes across 1/6/24/48h: 166156; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52301723403 · **Generation:** 5672 · **Legacy run:** 52301723403
**Main quote time:** 2026-12-28T13:16:45.989351+00:00 · **Legacy report time:** 2026-12-28T13:17:14.038089+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.4442 | 81.39 | +3.19% | 1.05x | STRONG 76/100 | EXTREME 89/100 | Do nothing |
| 2 | AKE/USD | 0.00038646 | 63.95 | +2.23% | 0.45x | MODERATE 47/100 | EXTREME 94/100 | Do nothing |
| 3 | VVV/USD | 32.461 | 46.90 | -0.05% | 0.69x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | ALGO/USD | 0.1032 | 36.12 | -0.35% | 0.23x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.4442 | 79.82 | +3.19% | 1.05x | 3155 | STRONG 75/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** RIVER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
