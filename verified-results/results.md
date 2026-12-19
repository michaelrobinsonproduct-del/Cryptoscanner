# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T17:02:01.228943+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50513837383
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 523dda8f3f5ca1d2dc7794ad59ccd9415c62e66f (atomic ledger/results publication)
**Ledger generation:** 4699 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03864 | 102.821 | 90.625 | +7.69% | -0.21% | 2.32x | 2.6 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 378.6 | 101.641 | 91.379 | +5.76% | +0.10% | 1.98x | 7.9 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TAO/USD | 181.1498 | 98.094 | 97.081 | +10.31% | +0.40% | 0.90x | 5.8 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XRP/USD | 0.7971 | 93.893 | 79.527 | +3.51% | -0.13% | 8.90x | 0.1 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 60.22 | 87.240 | 84.868 | +4.39% | -0.05% | 1.26x | 1.7 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 47165.8 | 82.912 | 77.440 | +3.21% | -0.09% | 1.59x | 0.0 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 4.16e-06 | 81.290 | 88.185 | +5.08% | +0.19% | 0.21x | 2.4 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LTC/USD | 43.32 | 77.364 | 79.647 | +3.69% | +0.44% | 0.55x | 2.3 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2599 | 75.373 | 80.788 | +10.78% | -0.38% | 0.65x | 11.6 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0501639 | 75.211 | 79.925 | +4.75% | -0.35% | 0.70x | 0.6 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | PUMP/USD | 0.002889 | 73.124 | 79.573 | +5.32% | +0.42% | 0.15x | 6.9 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1562.01 | 72.687 | 76.879 | +3.13% | -0.14% | 0.65x | 0.1 | 2026-12-19T17:01:55.662929+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.081 | 181.1498 | +0.40% | 0.90x |
| 2 | XMR/USD | 91.379 | 378.6 | +0.10% | 1.98x |
| 3 | NIGHT/USD | 90.625 | 0.03864 | -0.21% | 2.32x |
| 4 | PEPE/USD | 88.185 | 4.16e-06 | +0.19% | 0.21x |
| 5 | SOL/USD | 84.868 | 60.22 | -0.05% | 1.26x |
| 6 | WLD/USD | 80.788 | 0.2599 | -0.38% | 0.65x |
| 7 | XDG/USD | 79.925 | 0.0501639 | -0.35% | 0.70x |
| 8 | LTC/USD | 79.647 | 43.32 | +0.44% | 0.55x |
| 9 | PUMP/USD | 79.573 | 0.002889 | +0.42% | 0.15x |
| 10 | XRP/USD | 79.527 | 0.7971 | -0.13% | 8.90x |
| 11 | XBT/USD | 77.440 | 47165.8 | -0.09% | 1.59x |
| 12 | ETH/USD | 76.879 | 1562.01 | -0.14% | 0.65x |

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

- Persisted scans: 4699; predictions: 46252; observations: 2839511.
- Matured sampled outcomes across 1/6/24/48h: 136462; gap abstentions: 44594. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50513837383 · **Generation:** 4699 · **Legacy run:** 50513837383
**Main quote time:** 2026-12-19T17:02:01.228943+00:00 · **Legacy report time:** 2026-12-19T17:02:34.806269+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03864 | 102.82 | -0.21% | 2.32x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD ⭐ | 378.6 | 101.64 | +0.10% | 1.98x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD | 181.1498 | 98.09 | +0.40% | 0.90x | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD | 0.7971 | 93.89 | -0.13% | 8.90x | STRONG 77/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 60.22 | 87.24 | -0.05% | 1.26x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 47165.8 | 82.91 | -0.09% | 1.59x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 4.16e-06 | 81.29 | +0.19% | 0.21x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 8 | LTC/USD | 43.32 | 77.36 | +0.44% | 0.55x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 9 | WLD/USD | 0.2599 | 75.37 | -0.38% | 0.65x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 10 | XDG/USD | 0.0501639 | 75.21 | -0.35% | 0.70x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 11 | PUMP/USD | 0.002889 | 73.12 | +0.42% | 0.15x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1562.01 | 72.69 | -0.14% | 0.65x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 378.2 | 93.62 | +0.10% | 1.98x | 10998 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
