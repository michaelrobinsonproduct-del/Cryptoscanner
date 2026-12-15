# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T21:29:18.697227+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49651035734
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 93c6134d3571748d8dd8313e6660dbc28a588007 (atomic ledger/results publication)
**Ledger generation:** 4296 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09912 | 96.206 | 95.965 | +8.92% | +0.20% | 0.92x | 8.1 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 2 | VVV/USD | 23.073 | 84.374 | 92.484 | +7.22% | +0.03% | 0.17x | 3.9 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.362 | 81.534 | 73.766 | +2.89% | +0.36% | 1.60x | 3.0 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | HYPE/USD | 63.66 | 80.359 | 84.912 | +4.50% | +0.38% | 0.36x | 3.1 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | CC/USD | 0.07335 | 77.996 | 71.349 | +4.86% | +0.08% | 1.62x | 5.5 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.6087 | 72.608 | 70.665 | +10.62% | -0.14% | 1.26x | 21.8 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 7 | ETH/USD | 1404.41 | 72.001 | 65.513 | +1.51% | +0.09% | 1.60x | 0.1 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 8 | CRV/USD | 0.124 | 71.381 | 74.560 | +6.36% | +0.15% | 0.61x | 13.0 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | LINK/USD | 7.06358 | 69.817 | 69.902 | +2.52% | +0.13% | 0.93x | 5.5 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 10 | STRK/USD | 0.04419 | 66.671 | 65.572 | +4.39% | +0.76% | 0.73x | 18.1 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | DRV/USD | 0.30817 | 65.518 | 69.265 | +8.09% | +0.02% | 0.62x | 15.3 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75472 | 61.761 | 63.639 | +1.25% | +0.08% | 0.77x | 0.3 | 2026-12-15T21:29:10.283538+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.965 | 0.09912 | +0.20% | 0.92x |
| 2 | VVV/USD | 92.484 | 23.073 | +0.03% | 0.17x |
| 3 | HYPE/USD | 84.912 | 63.66 | +0.38% | 0.36x |
| 4 | CRV/USD | 74.560 | 0.124 | +0.15% | 0.61x |
| 5 | NEAR/USD | 73.766 | 2.362 | +0.36% | 1.60x |
| 6 | CC/USD | 71.349 | 0.07335 | +0.08% | 1.62x |
| 7 | PEARL/USD | 70.665 | 1.6087 | -0.14% | 1.26x |
| 8 | LINK/USD | 69.902 | 7.06358 | +0.13% | 0.93x |
| 9 | DRV/USD | 69.265 | 0.30817 | +0.02% | 0.62x |
| 10 | STRK/USD | 65.572 | 0.04419 | +0.76% | 0.73x |
| 11 | ETH/USD | 65.513 | 1404.41 | +0.09% | 1.60x |
| 12 | XRP/USD | 63.639 | 0.75472 | +0.08% | 0.77x |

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

- Persisted scans: 4296; predictions: 41464; observations: 2597846.
- Matured sampled outcomes across 1/6/24/48h: 122597; gap abstentions: 38421. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49651035734 · **Generation:** 4296 · **Legacy run:** 49651035734
**Main quote time:** 2026-12-15T21:29:18.697227+00:00 · **Legacy report time:** 2026-12-15T21:29:44.962455+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09912 | 96.21 | +0.20% | 0.92x | STRONG 78/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD | 23.073 | 84.37 | +0.03% | 0.17x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.362 | 81.53 | +0.36% | 1.60x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 63.66 | 80.36 | +0.38% | 0.36x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 5 | CC/USD ⭐ | 0.07335 | 78.00 | +0.08% | 1.62x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | PEARL/USD | 1.6087 | 72.61 | -0.14% | 1.26x | WEAK 36/100 | VERY_HIGH 78/100 | Watch |
| 7 | ETH/USD | 1404.41 | 72.00 | +0.09% | 1.60x | STRONG 71/100 | HIGH 55/100 | Watch |
| 8 | CRV/USD | 0.124 | 71.38 | +0.15% | 0.61x | MODERATE 51/100 | VERY_HIGH 81/100 | Watch |
| 9 | LINK/USD | 7.06358 | 69.82 | +0.13% | 0.93x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 10 | STRK/USD | 0.04419 | 66.67 | +0.76% | 0.73x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 11 | DRV/USD | 0.30817 | 65.52 | +0.02% | 0.62x | MODERATE 48/100 | VERY_HIGH 81/100 | Watch |
| 12 | XRP/USD | 0.75472 | 61.76 | +0.08% | 0.77x | MODERATE 51/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07335 | 82.84 | +0.08% | 1.62x | 7974 | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.3626 | 82.01 | +0.36% | 1.60x | 24722 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | LIGHTER/USD | 2.23 | 74.50 | +0.31% | 1.38x | 3107 | STRONG 77/100 | HIGH 66/100 | Watch |

**Same-run overlap:** NEAR/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
