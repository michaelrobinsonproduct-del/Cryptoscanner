# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T19:16:43.316615+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48855157944
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 31f1fe77ec0d5e6e0d8e4ae39a295c5260853773 (atomic ledger/results publication)
**Ledger generation:** 3823 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 40.1 | 92.411 | 97.506 | +11.30% | -0.52% | 0.75x | 5.0 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10144 | 80.649 | 85.438 | +5.05% | +0.41% | 0.32x | 9.9 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SENT/USD | 0.025592 | 77.662 | 73.159 | +10.26% | -0.02% | 1.46x | 5.9 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | XLM/USD | 0.122393 | 74.811 | 79.232 | +4.35% | +0.60% | 0.26x | 3.7 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | FIGHT/USD | 0.03327 | 70.650 | 70.319 | +6.16% | +1.01% | 0.53x | 15.0 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | AVAX/USD | 5.676 | 61.438 | 46.086 | +1.67% | +0.07% | 3.76x | 3.5 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SUI/USD | 0.58 | 59.891 | 65.304 | +1.72% | -0.05% | 0.48x | 3.5 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | AUD/USD | 0.65231 | 56.583 | 41.759 | +0.51% | -0.04% | 24.04x | 2.1 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LINK/USD | 7.2 | 54.541 | 54.808 | +0.37% | -0.08% | 1.01x | 5.6 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0471906 | 47.925 | 54.848 | +0.63% | +0.07% | 0.28x | 0.3 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 145.5934 | 45.866 | 54.088 | +0.64% | -0.09% | 0.22x | 7.0 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3701.9 | 45.081 | 42.052 | +1.23% | -0.08% | 1.34x | 0.3 | 2026-12-11T19:16:36.621546+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.506 | 40.1 | -0.52% | 0.75x |
| 2 | ALGO/USD | 85.438 | 0.10144 | +0.41% | 0.32x |
| 3 | XLM/USD | 79.232 | 0.122393 | +0.60% | 0.26x |
| 4 | SENT/USD | 73.159 | 0.025592 | -0.02% | 1.46x |
| 5 | FIGHT/USD | 70.319 | 0.03327 | +1.01% | 0.53x |
| 6 | SUI/USD | 65.304 | 0.58 | -0.05% | 0.48x |
| 7 | XDG/USD | 54.848 | 0.0471906 | +0.07% | 0.28x |
| 8 | LINK/USD | 54.808 | 7.2 | -0.08% | 1.01x |
| 9 | TAO/USD | 54.088 | 145.5934 | -0.09% | 0.22x |
| 10 | AVAX/USD | 46.086 | 5.676 | +0.07% | 3.76x |
| 11 | XAUT/USD | 42.052 | 3701.9 | -0.08% | 1.34x |
| 12 | AUD/USD | 41.759 | 0.65231 | -0.04% | 24.04x |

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

- Persisted scans: 3823; predictions: 36127; observations: 2313931.
- Matured sampled outcomes across 1/6/24/48h: 103698; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 725 (sampled only; not a success-rate estimate).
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

**Writer:** 48855157944 · **Generation:** 3823 · **Legacy run:** 48855157944
**Main quote time:** 2026-12-11T19:16:43.316615+00:00 · **Legacy report time:** 2026-12-11T19:17:34.263110+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 40.1 | 92.41 | -0.52% | 0.75x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 2 | ALGO/USD | 0.10144 | 80.65 | +0.41% | 0.32x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | SENT/USD | 0.025592 | 77.66 | -0.02% | 1.46x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 4 | XLM/USD | 0.122393 | 74.81 | +0.60% | 0.26x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 5 | FIGHT/USD | 0.03327 | 70.65 | +1.01% | 0.53x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 6 | AVAX/USD | 5.676 | 61.44 | +0.07% | 3.76x | STRONG 76/100 | HIGH 60/100 | Watch |
| 7 | SUI/USD | 0.58 | 59.89 | -0.05% | 0.48x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 8 | AUD/USD | 0.65231 | 56.58 | -0.04% | 24.04x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | LINK/USD | 7.2 | 54.54 | -0.08% | 1.01x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0471906 | 47.92 | +0.07% | 0.28x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 145.5934 | 45.87 | -0.09% | 0.22x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XAUT/USD | 3701.9 | 45.08 | -0.08% | 1.34x | WEAK 43/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD | 1.5098 | 65.79 | +0.48% | 1.85x | 7158 | STRONG 73/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
