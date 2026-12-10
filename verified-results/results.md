# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T15:42:38.813884+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48582055481
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** edd57f8ad189a765afd4750f070a4e8fe32a0720 (atomic ledger/results publication)
**Ledger generation:** 3694 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 587; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.809 | 78.407 | 78.382 | +3.84% | +0.36% | 0.82x | 7.0 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 2 | CAP/USD | 0.099186 | 75.892 | 88.277 | +6.50% | -1.13% | 0.32x | 5.2 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 3 | BLESS/USD | 0.017834 | 75.747 | 68.612 | +8.56% | +1.23% | 1.10x | 38.8 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | FET/USD | 0.0906 | 66.013 | 62.465 | +4.26% | +0.00% | 1.35x | 22.1 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ANTS/USD | 0.3219 | 53.172 | 60.649 | +5.58% | -0.74% | 0.62x | 18.7 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | WEAK 27/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | AAVE/USD | 93.41 | 49.486 | 48.671 | +0.81% | +0.21% | 0.97x | 8.6 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 7 | APE/USD | 0.05414 | 48.219 | 62.884 | +11.31% | -2.66% | 0.86x | 27.8 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | WEAK 19/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.4552 | 45.873 | 28.904 | +1.15% | +0.39% | 9.30x | 23.4 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.034 | 44.531 | 42.996 | +2.83% | +1.09% | 0.61x | 19.7 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | WIF/USD | 0.1193 | 42.079 | 44.577 | +3.11% | +0.08% | 0.71x | 16.8 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | MORPHO/USD | 1.29778 | 37.732 | 37.485 | +1.18% | +0.83% | 0.61x | 4.9 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | ICP/USD | 1.6 | 31.654 | 35.406 | +0.95% | +0.57% | 0.34x | 12.5 | 2026-12-10T15:42:31.309985+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 88.277 | 0.099186 | -1.13% | 0.32x |
| 2 | VVV/USD | 78.382 | 25.809 | +0.36% | 0.82x |
| 3 | BLESS/USD | 68.612 | 0.017834 | +1.23% | 1.10x |
| 4 | APE/USD | 62.884 | 0.05414 | -2.66% | 0.86x |
| 5 | FET/USD | 62.465 | 0.0906 | +0.00% | 1.35x |
| 6 | ANTS/USD | 60.649 | 0.3219 | -0.74% | 0.62x |
| 7 | AAVE/USD | 48.671 | 93.41 | +0.21% | 0.97x |
| 8 | WIF/USD | 44.577 | 0.1193 | +0.08% | 0.71x |
| 9 | LIGHTER/USD | 42.996 | 2.034 | +1.09% | 0.61x |
| 10 | MORPHO/USD | 37.485 | 1.29778 | +0.83% | 0.61x |
| 11 | ICP/USD | 35.406 | 1.6 | +0.57% | 0.34x |
| 12 | PEARL/USD | 28.904 | 1.4552 | +0.39% | 9.30x |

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

- Persisted scans: 3694; predictions: 34714; observations: 2237163.
- Matured sampled outcomes across 1/6/24/48h: 97890; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48582055481 · **Generation:** 3694 · **Legacy run:** 48582055481
**Main quote time:** 2026-12-10T15:42:38.813884+00:00 · **Legacy report time:** 2026-12-10T15:43:28.093999+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.809 | 78.41 | +0.36% | 0.82x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 2 | CAP/USD | 0.099186 | 75.89 | -1.13% | 0.32x | WEAK 43/100 | VERY_HIGH 80/100 | Watch |
| 3 | BLESS/USD | 0.017834 | 75.75 | +1.23% | 1.10x | MODERATE 58/100 | VERY_HIGH 74/100 | Watch |
| 4 | FET/USD | 0.0906 | 66.01 | +0.00% | 1.35x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 5 | ANTS/USD | 0.3219 | 53.17 | -0.74% | 0.62x | WEAK 27/100 | EXTREME 94/100 | Do nothing |
| 6 | AAVE/USD | 93.41 | 49.49 | +0.21% | 0.97x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 7 | APE/USD | 0.05414 | 48.22 | -2.66% | 0.86x | WEAK 19/100 | EXTREME 89/100 | Do nothing |
| 8 | PEARL/USD ⭐ | 1.4552 | 45.87 | +0.39% | 9.30x | STRONG 78/100 | VERY_HIGH 72/100 | Watch |
| 9 | LIGHTER/USD | 2.034 | 44.53 | +1.09% | 0.61x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 10 | WIF/USD | 0.1193 | 42.08 | +0.08% | 0.71x | WEAK 36/100 | EXTREME 88/100 | Do nothing |
| 11 | MORPHO/USD | 1.29778 | 37.73 | +0.83% | 0.61x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 12 | ICP/USD | 1.6 | 31.65 | +0.57% | 0.34x | WEAK 41/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4557 | 46.97 | +0.39% | 9.30x | 3981 | STRONG 78/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
