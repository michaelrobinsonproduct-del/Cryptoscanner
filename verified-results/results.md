# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T14:42:06.556305+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52317330319
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 393d69ef0d499cf0704e160966bd2bbe3d0a68a0 (atomic ledger/results publication)
**Ledger generation:** 5679 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.4186 | 65.367 | 71.341 | +6.58% | -0.13% | 0.47x | 12.7 | 2026-12-28T14:42:00.570077+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 2 | AKE/USD | 0.00037969 | 65.062 | 65.035 | +7.38% | +0.41% | 0.80x | 22.7 | 2026-12-28T14:42:00.570077+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 86/100 | Do nothing | WATCH |
| 3 | MON/USD | 0.00901 | 64.160 | 47.919 | +2.62% | +0.34% | 2.46x | 11.1 | 2026-12-28T14:42:00.570077+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Watch | WATCH |
| 4 | VVV/USD | 33.141 | 61.128 | 69.774 | +2.96% | -0.16% | 0.22x | 3.3 | 2026-12-28T14:42:00.570077+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10387 | 56.071 | 48.547 | +1.62% | -0.76% | 2.13x | 9.6 | 2026-12-28T14:42:00.570077+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CAP/USD | 0.103096 | 53.329 | 41.198 | +1.82% | +2.02% | 1.20x | 20.4 | 2026-12-28T14:42:00.570077+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.71584 | 33.878 | 33.813 | +0.41% | -0.09% | 1.05x | 24.4 | 2026-12-28T14:42:00.570077+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | USELESS/USD | 0.11456 | 31.558 | 38.334 | +1.11% | -0.54% | 0.59x | 20.1 | 2026-12-28T14:42:00.570077+00:00 | Not calibrated | WEAK 11/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RIVER/USD | 71.341 | 1.4186 | -0.13% | 0.47x |
| 2 | VVV/USD | 69.774 | 33.141 | -0.16% | 0.22x |
| 3 | AKE/USD | 65.035 | 0.00037969 | +0.41% | 0.80x |
| 4 | ALGO/USD | 48.547 | 0.10387 | -0.76% | 2.13x |
| 5 | MON/USD | 47.919 | 0.00901 | +0.34% | 2.46x |
| 6 | CAP/USD | 41.198 | 0.103096 | +2.02% | 1.20x |
| 7 | USELESS/USD | 38.334 | 0.11456 | -0.54% | 0.59x |
| 8 | DGAI/USD | 33.813 | 0.71584 | -0.09% | 1.05x |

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

- Persisted scans: 5679; predictions: 54498; observations: 3429430.
- Matured sampled outcomes across 1/6/24/48h: 166291; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52317330319 · **Generation:** 5679 · **Legacy run:** 52317330319
**Main quote time:** 2026-12-28T14:42:06.556305+00:00 · **Legacy report time:** 2026-12-28T14:42:36.801918+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.4186 | 65.37 | -0.13% | 0.47x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 2 | AKE/USD | 0.00037969 | 65.06 | +0.41% | 0.80x | MODERATE 53/100 | EXTREME 86/100 | Do nothing |
| 3 | MON/USD ⭐ | 0.00901 | 64.16 | +0.34% | 2.46x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 4 | VVV/USD | 33.141 | 61.13 | -0.16% | 0.22x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 5 | ALGO/USD | 0.10387 | 56.07 | -0.76% | 2.13x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 6 | CAP/USD ⭐ | 0.103096 | 53.33 | +2.02% | 1.20x | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 7 | DGAI/USD | 0.71584 | 33.88 | -0.09% | 1.05x | WEAK 17/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | USELESS/USD | 0.11456 | 31.56 | -0.54% | 0.59x | WEAK 11/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.103771 | 66.82 | +2.02% | 1.20x | 6722 | STRONG 78/100 | HIGH 62/100 | Watch |
| 2 | MON/USD ⭐ | 0.00901 | 63.35 | +0.34% | 2.46x | 3675 | STRONG 92/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** MON/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
