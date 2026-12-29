# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T02:02:08.661341+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52429480237
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1b35bed294cc789f290629a9e2501aded226625f (atomic ledger/results publication)
**Ledger generation:** 5739 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003537 | 70.350 | 54.220 | +1.23% | +0.23% | 3.76x | 8.5 | 2026-12-29T02:01:59.751757+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 37.176 | 57.910 | 57.313 | +1.25% | -0.51% | 1.31x | 12.9 | 2026-12-29T02:01:59.751757+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10894 | 50.039 | 54.354 | +2.19% | +0.12% | 0.51x | 7.4 | 2026-12-29T02:01:59.751757+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04567 | 46.162 | 42.059 | +0.51% | +0.15% | 1.33x | 4.4 | 2026-12-29T02:01:59.751757+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04103 | 41.172 | 45.001 | +0.47% | -0.07% | 0.65x | 2.4 | 2026-12-29T02:01:59.751757+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ENA/USD | 0.1248 | 40.987 | 34.955 | +0.32% | +0.40% | 1.40x | 16.0 | 2026-12-29T02:01:59.751757+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 7 | RIVER/USD | 1.4239 | 34.617 | 35.587 | +1.11% | -0.28% | 1.04x | 9.2 | 2026-12-29T02:01:59.751757+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.08882 | 34.560 | 40.096 | +0.36% | -0.72% | 0.81x | 10.2 | 2026-12-29T02:01:59.751757+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 57.313 | 37.176 | -0.51% | 1.31x |
| 2 | ALGO/USD | 54.354 | 0.10894 | +0.12% | 0.51x |
| 3 | PUMP/USD | 54.220 | 0.003537 | +0.23% | 3.76x |
| 4 | NIGHT/USD | 45.001 | 0.04103 | -0.07% | 0.65x |
| 5 | HBAR/USD | 42.059 | 0.04567 | +0.15% | 1.33x |
| 6 | CC/USD | 40.096 | 0.08882 | -0.72% | 0.81x |
| 7 | RIVER/USD | 35.587 | 1.4239 | -0.28% | 1.04x |
| 8 | ENA/USD | 34.955 | 0.1248 | +0.40% | 1.40x |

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

- Persisted scans: 5739; predictions: 54989; observations: 3465716.
- Matured sampled outcomes across 1/6/24/48h: 167767; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52429480237 · **Generation:** 5739 · **Legacy run:** 52429480237
**Main quote time:** 2026-12-29T02:02:08.661341+00:00 · **Legacy report time:** 2026-12-29T02:02:35.900581+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003537 | 70.35 | +0.23% | 3.76x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 37.176 | 57.91 | -0.51% | 1.31x | WEAK 44/100 | HIGH 67/100 | Watch |
| 3 | ALGO/USD | 0.10894 | 50.04 | +0.12% | 0.51x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 4 | HBAR/USD ⭐ | 0.04567 | 46.16 | +0.15% | 1.33x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 5 | NIGHT/USD | 0.04103 | 41.17 | -0.07% | 0.65x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ENA/USD | 0.1248 | 40.99 | +0.40% | 1.40x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 7 | RIVER/USD | 1.4239 | 34.62 | -0.28% | 1.04x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | CC/USD | 0.08882 | 34.56 | -0.72% | 0.81x | WEAK 17/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003537 | 57.36 | +0.23% | 3.76x | 7382 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | HBAR/USD ⭐ | 0.04567 | 42.52 | +0.15% | 1.33x | 5571 | MODERATE 66/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PUMP/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
