# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T12:36:34.150266+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51785222871
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cecbcfc87ceb275c3ebadecaca0a983e61fe2df9 (atomic ledger/results publication)
**Ledger generation:** 5377 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03907 | 81.006 | 85.010 | +7.60% | +0.10% | 0.55x | 2.6 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | SUI/USD | 0.5992 | 80.746 | 72.413 | +2.73% | +0.17% | 1.75x | 3.3 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XBT/USD | 50361.3 | 76.198 | 71.760 | +2.40% | +0.38% | 1.25x | 0.0 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.70003 | 73.888 | 77.571 | +6.35% | -0.26% | 0.76x | 20.3 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | ETH/USD | 1610.26 | 73.194 | 76.804 | +3.19% | +0.13% | 0.58x | 1.1 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XRP/USD | 0.83124 | 70.585 | 72.484 | +2.57% | +0.43% | 0.59x | 1.0 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ADA/USD | 0.132982 | 64.407 | 60.290 | +1.51% | +0.19% | 1.32x | 2.9 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ZEC/USD | 823.75 | 63.913 | 68.434 | +1.93% | +0.22% | 0.44x | 0.1 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 62.36 | 63.761 | 67.582 | +1.91% | +0.24% | 0.50x | 1.6 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0511345 | 63.672 | 67.094 | +1.91% | +0.32% | 0.50x | 2.6 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XMR/USD | 392.17 | 62.433 | 67.555 | +2.09% | -0.14% | 0.56x | 4.1 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | BNB/USD | 472.21 | 60.551 | 48.230 | +1.90% | +0.37% | 2.05x | 2.1 | 2026-12-25T12:36:25.874339+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 85.010 | 0.03907 | +0.10% | 0.55x |
| 2 | DGAI/USD | 77.571 | 0.70003 | -0.26% | 0.76x |
| 3 | ETH/USD | 76.804 | 1610.26 | +0.13% | 0.58x |
| 4 | XRP/USD | 72.484 | 0.83124 | +0.43% | 0.59x |
| 5 | SUI/USD | 72.413 | 0.5992 | +0.17% | 1.75x |
| 6 | XBT/USD | 71.760 | 50361.3 | +0.38% | 1.25x |
| 7 | ZEC/USD | 68.434 | 823.75 | +0.22% | 0.44x |
| 8 | SOL/USD | 67.582 | 62.36 | +0.24% | 0.50x |
| 9 | XMR/USD | 67.555 | 392.17 | -0.14% | 0.56x |
| 10 | XDG/USD | 67.094 | 0.0511345 | +0.32% | 0.50x |
| 11 | ADA/USD | 60.290 | 0.132982 | +0.19% | 1.32x |
| 12 | BNB/USD | 48.230 | 472.21 | +0.37% | 2.05x |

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

- Persisted scans: 5377; predictions: 52222; observations: 3247141.
- Matured sampled outcomes across 1/6/24/48h: 155420; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51785222871 · **Generation:** 5377 · **Legacy run:** 51785222871
**Main quote time:** 2026-12-25T12:36:34.150266+00:00 · **Legacy report time:** 2026-12-25T12:36:57.931574+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03907 | 81.01 | +0.10% | 0.55x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5992 | 80.75 | +0.17% | 1.75x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 50361.3 | 76.20 | +0.38% | 1.25x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | DGAI/USD | 0.70003 | 73.89 | -0.26% | 0.76x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | ETH/USD | 1610.26 | 73.19 | +0.13% | 0.58x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | XRP/USD | 0.83124 | 70.58 | +0.43% | 0.59x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | ADA/USD | 0.132982 | 64.41 | +0.19% | 1.32x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 8 | ZEC/USD | 823.75 | 63.91 | +0.22% | 0.44x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 62.36 | 63.76 | +0.24% | 0.50x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0511345 | 63.67 | +0.32% | 0.50x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 11 | XMR/USD | 392.17 | 62.43 | -0.14% | 0.56x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | BNB/USD | 472.21 | 60.55 | +0.37% | 2.05x | STRONG 85/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5992 | 84.87 | +0.17% | 1.75x | 8594 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 50369.1 | 83.05 | +0.38% | 1.25x | 189151 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | CRV/USD | 0.14084 | 79.79 | +0.87% | 1.46x | 4087 | STRONG 85/100 | HIGH 60/100 | Watch |

**Same-run overlap:** SUI/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
