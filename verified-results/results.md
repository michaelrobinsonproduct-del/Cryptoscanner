# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T09:43:31.215556+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49510014922
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6ee57e35eeeebf71451154e2d63fe08aae03019f (atomic ledger/results publication)
**Ledger generation:** 4228 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00789 | 93.826 | 79.322 | +8.53% | +2.07% | 1.42x | 12.7 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03609 | 77.059 | 83.682 | +4.88% | -0.28% | 0.48x | 2.8 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | CC/USD | 0.07245 | 71.462 | 59.366 | +3.57% | +0.92% | 1.75x | 6.9 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 147.1018 | 69.756 | 64.608 | +1.92% | -0.32% | 1.68x | 7.6 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09328 | 69.436 | 63.884 | +2.51% | +0.29% | 1.41x | 3.2 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XMR/USD | 357.03 | 55.924 | 57.782 | +1.08% | +0.09% | 0.77x | 9.5 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ZRO/USD | 0.634 | 55.647 | 55.050 | +4.28% | +0.32% | 0.90x | 15.8 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | ADA/USD | 0.119584 | 55.546 | 53.901 | +1.60% | +0.23% | 1.05x | 6.1 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SYN/USD | 0.0767 | 52.815 | 57.146 | +6.97% | -0.13% | 0.63x | 39.4 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | WEAK 16/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.1027 | 49.873 | 56.698 | +3.22% | -0.68% | 0.66x | 19.5 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | XAUT/USD | 3681.2 | 46.136 | 40.149 | +0.94% | +0.02% | 1.59x | 0.3 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |
| 12 | AAVE/USD | 87.35 | 45.265 | 52.334 | +0.91% | -0.07% | 0.33x | 1.1 | 2026-12-15T09:43:23.141233+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 83.682 | 0.03609 | -0.28% | 0.48x |
| 2 | MON/USD | 79.322 | 0.00789 | +2.07% | 1.42x |
| 3 | TAO/USD | 64.608 | 147.1018 | -0.32% | 1.68x |
| 4 | ALGO/USD | 63.884 | 0.09328 | +0.29% | 1.41x |
| 5 | CC/USD | 59.366 | 0.07245 | +0.92% | 1.75x |
| 6 | XMR/USD | 57.782 | 357.03 | +0.09% | 0.77x |
| 7 | SYN/USD | 57.146 | 0.0767 | -0.13% | 0.63x |
| 8 | ENA/USD | 56.698 | 0.1027 | -0.68% | 0.66x |
| 9 | ZRO/USD | 55.050 | 0.634 | +0.32% | 0.90x |
| 10 | ADA/USD | 53.901 | 0.119584 | +0.23% | 1.05x |
| 11 | AAVE/USD | 52.334 | 87.35 | -0.07% | 0.33x |
| 12 | XAUT/USD | 40.149 | 3681.2 | +0.02% | 1.59x |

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

- Persisted scans: 4228; predictions: 40648; observations: 2557601.
- Matured sampled outcomes across 1/6/24/48h: 121541; gap abstentions: 36702. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49510014922 · **Generation:** 4228 · **Legacy run:** 49510014922
**Main quote time:** 2026-12-15T09:43:31.215556+00:00 · **Legacy report time:** 2026-12-15T09:43:58.404475+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00789 | 93.83 | +2.07% | 1.42x | STRONG 97/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.03609 | 77.06 | -0.28% | 0.48x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 3 | CC/USD ⭐ | 0.07245 | 71.46 | +0.92% | 1.75x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD | 147.1018 | 69.76 | -0.32% | 1.68x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 5 | ALGO/USD ⭐ | 0.09328 | 69.44 | +0.29% | 1.41x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | XMR/USD | 357.03 | 55.92 | +0.09% | 0.77x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 7 | ZRO/USD | 0.634 | 55.65 | +0.32% | 0.90x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 8 | ADA/USD | 0.119584 | 55.55 | +0.23% | 1.05x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 9 | SYN/USD | 0.0767 | 52.82 | -0.13% | 0.63x | WEAK 16/100 | EXTREME 93/100 | Do nothing |
| 10 | ENA/USD | 0.1027 | 49.87 | -0.68% | 0.66x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | XAUT/USD | 3681.2 | 46.14 | +0.02% | 1.59x | MODERATE 58/100 | HIGH 60/100 | Watch |
| 12 | AAVE/USD | 87.35 | 45.26 | -0.07% | 0.33x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00789 | 84.27 | +2.07% | 1.42x | 7027 | STRONG 92/100 | HIGH 61/100 | Watch |
| 2 | CC/USD ⭐ | 0.07245 | 79.29 | +0.92% | 1.75x | 5719 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | ICNT/USD | 0.4511 | 76.34 | +0.33% | 10.57x | 6834 | STRONG 83/100 | HIGH 67/100 | Consider small entry |
| 4 | AKE/USD | 0.00048039 | 70.82 | +0.91% | 1.12x | 2262 | MODERATE 55/100 | EXTREME 86/100 | Do nothing |
| 5 | ALGO/USD ⭐ | 0.09322 | 68.82 | +0.29% | 1.41x | 8018 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** MON/USD, CC/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
