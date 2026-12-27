# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T12:12:07.786113+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52105762547
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d56559f802eb704b2780c3d387cea4b82c13edc4 (atomic ledger/results publication)
**Ledger generation:** 5570 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1598.27 | 78.788 | 63.907 | +1.28% | -0.02% | 8.22x | 0.1 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 49952.7 | 78.301 | 64.285 | +1.33% | -0.20% | 11.27x | 0.0 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SOL/USD | 60.52 | 75.440 | 61.183 | +1.00% | -0.15% | 4.30x | 1.7 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.80801 | 72.870 | 58.068 | +0.49% | -0.04% | 28.90x | 0.7 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10919 | 70.713 | 67.540 | +2.85% | -1.00% | 1.82x | 2.7 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XMR/USD | 390.71 | 68.747 | 55.062 | +0.41% | -0.26% | 3.75x | 5.6 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5763 | 62.164 | 48.549 | +1.07% | -0.28% | 2.96x | 1.7 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.03904 | 61.020 | 50.921 | +1.83% | +0.05% | 1.98x | 2.6 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TAO/USD | 186.3709 | 60.042 | 54.009 | +0.36% | -0.09% | 1.65x | 7.0 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XLM/USD | 0.115995 | 56.759 | 43.688 | +0.43% | -0.08% | 2.35x | 0.1 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LINK/USD | 7.88714 | 56.742 | 42.512 | +0.91% | -0.15% | 24.85x | 2.1 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | UNI/USD | 4.662 | 53.934 | 57.378 | +2.60% | +0.06% | 0.62x | 4.7 | 2026-12-27T12:12:01.044277+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 67.540 | 0.10919 | -1.00% | 1.82x |
| 2 | XBT/USD | 64.285 | 49952.7 | -0.20% | 11.27x |
| 3 | ETH/USD | 63.907 | 1598.27 | -0.02% | 8.22x |
| 4 | SOL/USD | 61.183 | 60.52 | -0.15% | 4.30x |
| 5 | XRP/USD | 58.068 | 0.80801 | -0.04% | 28.90x |
| 6 | UNI/USD | 57.378 | 4.662 | +0.06% | 0.62x |
| 7 | XMR/USD | 55.062 | 390.71 | -0.26% | 3.75x |
| 8 | TAO/USD | 54.009 | 186.3709 | -0.09% | 1.65x |
| 9 | NIGHT/USD | 50.921 | 0.03904 | +0.05% | 1.98x |
| 10 | SUI/USD | 48.549 | 0.5763 | -0.28% | 2.96x |
| 11 | XLM/USD | 43.688 | 0.115995 | -0.08% | 2.35x |
| 12 | LINK/USD | 42.512 | 7.88714 | -0.15% | 24.85x |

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

- Persisted scans: 5570; predictions: 53716; observations: 3363575.
- Matured sampled outcomes across 1/6/24/48h: 162792; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52105762547 · **Generation:** 5570 · **Legacy run:** 52105762547
**Main quote time:** 2026-12-27T12:12:07.786113+00:00 · **Legacy report time:** 2026-12-27T12:12:39.274243+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1598.27 | 78.79 | -0.02% | 8.22x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 49952.7 | 78.30 | -0.20% | 11.27x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | SOL/USD | 60.52 | 75.44 | -0.15% | 4.30x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.80801 | 72.87 | -0.04% | 28.90x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | ALGO/USD | 0.10919 | 70.71 | -1.00% | 1.82x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | XMR/USD | 390.71 | 68.75 | -0.26% | 3.75x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.5763 | 62.16 | -0.28% | 2.96x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | NIGHT/USD ⭐ | 0.03904 | 61.02 | +0.05% | 1.98x | STRONG 76/100 | HIGH 55/100 | Watch |
| 9 | TAO/USD | 186.3709 | 60.04 | -0.09% | 1.65x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 10 | XLM/USD | 0.115995 | 56.76 | -0.08% | 2.35x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | LINK/USD | 7.88714 | 56.74 | -0.15% | 24.85x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | UNI/USD | 4.662 | 53.93 | +0.06% | 0.62x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03898 | 56.51 | +0.05% | 1.98x | 24118 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
