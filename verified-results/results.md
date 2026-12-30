# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T10:45:10.711469+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52732720961
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 745af3379cbcf07d063dbca81ca55e149ab723aa (atomic ledger/results publication)
**Ledger generation:** 5930 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 946.55 | 100.797 | 96.564 | +9.45% | +0.18% | 1.33x | 6.9 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.09823 | 96.219 | 98.432 | +9.66% | +0.36% | 0.60x | 1.0 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.0442 | 93.551 | 98.870 | +8.31% | +0.18% | 0.38x | 2.3 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.1213 | 89.663 | 95.460 | +6.74% | +0.50% | 0.17x | 9.1 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003564 | 89.591 | 95.704 | +8.76% | -0.28% | 0.53x | 2.8 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.3782 | 79.548 | 84.468 | +4.33% | +0.35% | 0.33x | 1.7 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DASH/USD | 31.439 | 76.999 | 83.791 | +7.66% | -0.34% | 0.49x | 11.5 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1251 | 74.765 | 74.601 | +7.11% | +0.56% | 0.73x | 16.0 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ETH/USD | 1575.07 | 72.722 | 71.923 | +2.53% | +0.09% | 1.04x | 1.6 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XBT/USD | 48700.5 | 66.915 | 64.865 | +1.41% | +0.17% | 1.12x | 0.0 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XPL/USD | 0.02508 | 65.683 | 70.849 | +6.00% | +0.16% | 0.40x | 4.0 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | VVV/USD | 36.56 | 62.685 | 67.172 | +2.54% | -0.23% | 0.67x | 11.2 | 2026-12-30T10:45:02.842916+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 98.870 | 0.0442 | +0.18% | 0.38x |
| 2 | CC/USD | 98.432 | 0.09823 | +0.36% | 0.60x |
| 3 | ZEC/USD | 96.564 | 946.55 | +0.18% | 1.33x |
| 4 | PENGU/USD | 95.704 | 0.003564 | -0.28% | 0.53x |
| 5 | ALGO/USD | 95.460 | 0.1213 | +0.50% | 0.17x |
| 6 | NEAR/USD | 84.468 | 2.3782 | +0.35% | 0.33x |
| 7 | DASH/USD | 83.791 | 31.439 | -0.34% | 0.49x |
| 8 | ENA/USD | 74.601 | 0.1251 | +0.56% | 0.73x |
| 9 | ETH/USD | 71.923 | 1575.07 | +0.09% | 1.04x |
| 10 | XPL/USD | 70.849 | 0.02508 | +0.16% | 0.40x |
| 11 | VVV/USD | 67.172 | 36.56 | -0.23% | 0.67x |
| 12 | XBT/USD | 64.865 | 48700.5 | +0.17% | 1.12x |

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

- Persisted scans: 5930; predictions: 57190; observations: 3581199.
- Matured sampled outcomes across 1/6/24/48h: 174348; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52732720961 · **Generation:** 5930 · **Legacy run:** 52732720961
**Main quote time:** 2026-12-30T10:45:10.711469+00:00 · **Legacy report time:** 2026-12-30T10:45:56.647285+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 946.55 | 100.80 | +0.18% | 1.33x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.09823 | 96.22 | +0.36% | 0.60x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | NIGHT/USD | 0.0442 | 93.55 | +0.18% | 0.38x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | ALGO/USD | 0.1213 | 89.66 | +0.50% | 0.17x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 5 | PENGU/USD | 0.003564 | 89.59 | -0.28% | 0.53x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 6 | NEAR/USD | 2.3782 | 79.55 | +0.35% | 0.33x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 7 | DASH/USD | 31.439 | 77.00 | -0.34% | 0.49x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 8 | ENA/USD | 0.1251 | 74.76 | +0.56% | 0.73x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 9 | ETH/USD ⭐ | 1575.07 | 72.72 | +0.09% | 1.04x | STRONG 71/100 | HIGH 62/100 | Watch |
| 10 | XBT/USD | 48700.5 | 66.92 | +0.17% | 1.12x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 11 | XPL/USD | 0.02508 | 65.68 | +0.16% | 0.40x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 12 | VVV/USD | 36.56 | 62.68 | -0.23% | 0.67x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 945.98 | 93.41 | +0.18% | 1.33x | 59888 | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1574.61 | 80.39 | +0.09% | 1.04x | 39005 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
