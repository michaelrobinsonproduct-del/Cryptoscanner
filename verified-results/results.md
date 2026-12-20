# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T08:01:58.182694+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50598828643
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bd7d252ef985df14801b93bf64f2ae215fe180da (atomic ledger/results publication)
**Ledger generation:** 4763 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.521 | 78.668 | 67.023 | +3.31% | +0.55% | 1.89x | 8.1 | 2026-12-20T08:01:51.965317+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.10856 | 78.487 | 63.672 | +3.91% | -0.04% | 2.84x | 9.2 | 2026-12-20T08:01:51.965317+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | RIVER/USD | 1.2878 | 53.525 | 61.403 | +7.53% | +0.05% | 0.18x | 32.7 | 2026-12-20T08:01:51.965317+00:00 | Not calibrated | WEAK 37/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | EIGEN/USD | 0.0887 | 53.359 | 55.696 | +4.97% | +1.37% | 0.08x | 22.6 | 2026-12-20T08:01:51.965317+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | PONS/USD | 0.1572 | 48.682 | 43.567 | +2.21% | -0.69% | 1.86x | 6.4 | 2026-12-20T08:01:51.965317+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | PROS/USD | 0.6094 | 41.074 | 40.609 | +1.50% | +0.13% | 0.98x | 3.3 | 2026-12-20T08:01:51.965317+00:00 | Not calibrated | WEAK 41/100 | HIGH 67/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 3.6324 | 39.569 | 32.280 | +1.03% | -1.48% | 2.47x | 17.9 | 2026-12-20T08:01:51.965317+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 67.023 | 29.521 | +0.55% | 1.89x |
| 2 | ALGO/USD | 63.672 | 0.10856 | -0.04% | 2.84x |
| 3 | RIVER/USD | 61.403 | 1.2878 | +0.05% | 0.18x |
| 4 | EIGEN/USD | 55.696 | 0.0887 | +1.37% | 0.08x |
| 5 | PONS/USD | 43.567 | 0.1572 | -0.69% | 1.86x |
| 6 | PROS/USD | 40.609 | 0.6094 | +0.13% | 0.98x |
| 7 | PIEVERSE/USD | 32.280 | 3.6324 | -1.48% | 2.47x |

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

- Persisted scans: 4763; predictions: 46830; observations: 2878036.
- Matured sampled outcomes across 1/6/24/48h: 138346; gap abstentions: 45491. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50598828643 · **Generation:** 4763 · **Legacy run:** 50598828643
**Main quote time:** 2026-12-20T08:01:58.182694+00:00 · **Legacy report time:** 2026-12-20T08:02:33.934459+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 29.521 | 78.67 | +0.55% | 1.89x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.10856 | 78.49 | -0.04% | 2.84x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | RIVER/USD | 1.2878 | 53.53 | +0.05% | 0.18x | WEAK 37/100 | EXTREME 87/100 | Do nothing |
| 4 | EIGEN/USD | 0.0887 | 53.36 | +1.37% | 0.08x | MODERATE 47/100 | EXTREME 87/100 | Do nothing |
| 5 | PONS/USD | 0.1572 | 48.68 | -0.69% | 1.86x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 6 | PROS/USD | 0.6094 | 41.07 | +0.13% | 0.98x | WEAK 41/100 | HIGH 67/100 | Watch |
| 7 | PIEVERSE/USD | 3.6324 | 39.57 | -1.48% | 2.47x | MODERATE 45/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.05068 | 87.84 | +0.76% | 3.18x | 5236 | STRONG 84/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 29.521 | 77.68 | +0.55% | 1.89x | 7760 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
