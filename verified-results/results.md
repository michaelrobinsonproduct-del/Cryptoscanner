# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T09:26:36.915268+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50265063936
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2d06d9d69277ed72f5e71ad6807b20417453e4cc (atomic ledger/results publication)
**Ledger generation:** 4576 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00852 | 84.656 | 84.926 | +6.90% | -0.23% | 1.09x | 23.5 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 2 | VVV/USD | 26.618 | 71.656 | 56.295 | +2.04% | +0.18% | 2.44x | 10.1 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ICNT/USD | 0.5037 | 68.662 | 65.715 | +11.41% | +2.07% | 0.26x | 23.9 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | HYPE/USD | 63.53 | 67.054 | 64.847 | +1.63% | +0.51% | 0.97x | 3.2 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 5 | DRV/USD | 0.34506 | 61.311 | 63.934 | +8.61% | +0.74% | 0.37x | 29.0 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | ALGO/USD | 0.10464 | 56.351 | 67.440 | +2.53% | -0.62% | 0.20x | 10.5 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | XDG/USD | 0.0457623 | 55.359 | 54.795 | +0.30% | -0.07% | 1.09x | 0.3 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LINK/USD | 7.53661 | 50.432 | 60.685 | +1.17% | -0.25% | 0.10x | 2.8 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.07421 | 49.150 | 48.516 | +1.39% | +0.16% | 0.98x | 1.3 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | MODERATE 45/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XMR/USD | 360.09 | 49.097 | 55.992 | +0.66% | -0.54% | 0.58x | 7.2 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | NEAR/USD | 2.2399 | 48.580 | 57.278 | +0.45% | -0.23% | 0.24x | 1.8 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.28068 | 40.497 | 46.754 | +0.89% | +0.11% | 0.32x | 0.9 | 2026-12-18T09:26:28.973808+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 84.926 | 0.00852 | -0.23% | 1.09x |
| 2 | ALGO/USD | 67.440 | 0.10464 | -0.62% | 0.20x |
| 3 | ICNT/USD | 65.715 | 0.5037 | +2.07% | 0.26x |
| 4 | HYPE/USD | 64.847 | 63.53 | +0.51% | 0.97x |
| 5 | DRV/USD | 63.934 | 0.34506 | +0.74% | 0.37x |
| 6 | LINK/USD | 60.685 | 7.53661 | -0.25% | 0.10x |
| 7 | NEAR/USD | 57.278 | 2.2399 | -0.23% | 0.24x |
| 8 | VVV/USD | 56.295 | 26.618 | +0.18% | 2.44x |
| 9 | XMR/USD | 55.992 | 360.09 | -0.54% | 0.58x |
| 10 | XDG/USD | 54.795 | 0.0457623 | -0.07% | 1.09x |
| 11 | CC/USD | 48.516 | 0.07421 | +0.16% | 0.98x |
| 12 | TRX/USD | 46.754 | 0.28068 | +0.11% | 0.32x |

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

- Persisted scans: 4576; predictions: 44781; observations: 2765523.
- Matured sampled outcomes across 1/6/24/48h: 133916; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50265063936 · **Generation:** 4576 · **Legacy run:** 50265063936
**Main quote time:** 2026-12-18T09:26:36.915268+00:00 · **Legacy report time:** 2026-12-18T09:27:05.479830+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00852 | 84.66 | -0.23% | 1.09x | WEAK 42/100 | VERY_HIGH 80/100 | Watch |
| 2 | VVV/USD ⭐ | 26.618 | 71.66 | +0.18% | 2.44x | STRONG 86/100 | HIGH 61/100 | Watch |
| 3 | ICNT/USD | 0.5037 | 68.66 | +2.07% | 0.26x | MODERATE 54/100 | EXTREME 87/100 | Do nothing |
| 4 | HYPE/USD | 63.53 | 67.05 | +0.51% | 0.97x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 5 | DRV/USD | 0.34506 | 61.31 | +0.74% | 0.37x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 6 | ALGO/USD | 0.10464 | 56.35 | -0.62% | 0.20x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | XDG/USD | 0.0457623 | 55.36 | -0.07% | 1.09x | WEAK 38/100 | HIGH 68/100 | Watch |
| 8 | LINK/USD | 7.53661 | 50.43 | -0.25% | 0.10x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | CC/USD | 0.07421 | 49.15 | +0.16% | 0.98x | MODERATE 45/100 | HIGH 62/100 | Watch |
| 10 | XMR/USD | 360.09 | 49.10 | -0.54% | 0.58x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | NEAR/USD | 2.2399 | 48.58 | -0.23% | 0.24x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.28068 | 40.50 | +0.11% | 0.32x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.0611 | 70.51 | +2.86% | 1.10x | 3307 | MODERATE 60/100 | VERY_HIGH 79/100 | Watch |
| 2 | VVV/USD ⭐ | 26.618 | 63.06 | +0.18% | 2.44x | 7591 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
