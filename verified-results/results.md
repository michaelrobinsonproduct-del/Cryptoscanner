# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T01:22:25.147940+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52424171954
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f009526543702a2cfe695a9d6530ded5eeedd55a (atomic ledger/results publication)
**Ledger generation:** 5735 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.314 | 71.863 | 61.706 | +1.63% | +1.03% | 1.50x | 9.4 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 177.6628 | 71.334 | 51.731 | +0.25% | +0.92% | 5.61x | 10.1 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.10866 | 70.708 | 52.657 | +1.92% | +0.61% | 8.81x | 6.4 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | UNI/USD | 4.6738 | 66.224 | 42.450 | +0.79% | +1.75% | 3.09x | 7.7 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003526 | 58.969 | 51.652 | +0.92% | +1.00% | 1.23x | 8.5 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1248 | 58.876 | 33.697 | +0.32% | +2.04% | 28.66x | 16.0 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 69.26 | 54.701 | 57.833 | +0.51% | +0.51% | 0.43x | 1.4 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | STRK/USD | 0.05545 | 54.225 | 44.281 | +1.74% | +1.33% | 1.33x | 18.0 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | RIVER/USD | 1.4378 | 51.240 | 37.328 | +2.09% | +0.53% | 2.13x | 19.5 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |
| 10 | DRV/USD | 0.32922 | 48.107 | 31.598 | +0.38% | +0.30% | 2.95x | 4.0 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 11 | CC/USD | 0.08909 | 47.925 | 44.197 | +0.67% | +0.11% | 1.32x | 6.7 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04569 | 40.698 | 42.825 | +0.55% | +0.97% | 0.30x | 4.4 | 2026-12-29T01:22:18.394713+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 61.706 | 37.314 | +1.03% | 1.50x |
| 2 | HYPE/USD | 57.833 | 69.26 | +0.51% | 0.43x |
| 3 | ALGO/USD | 52.657 | 0.10866 | +0.61% | 8.81x |
| 4 | TAO/USD | 51.731 | 177.6628 | +0.92% | 5.61x |
| 5 | PUMP/USD | 51.652 | 0.003526 | +1.00% | 1.23x |
| 6 | STRK/USD | 44.281 | 0.05545 | +1.33% | 1.33x |
| 7 | CC/USD | 44.197 | 0.08909 | +0.11% | 1.32x |
| 8 | HBAR/USD | 42.825 | 0.04569 | +0.97% | 0.30x |
| 9 | UNI/USD | 42.450 | 4.6738 | +1.75% | 3.09x |
| 10 | RIVER/USD | 37.328 | 1.4378 | +0.53% | 2.13x |
| 11 | ENA/USD | 33.697 | 0.1248 | +2.04% | 28.66x |
| 12 | DRV/USD | 31.598 | 0.32922 | +0.30% | 2.95x |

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

- Persisted scans: 5735; predictions: 54947; observations: 3463297.
- Matured sampled outcomes across 1/6/24/48h: 167712; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52424171954 · **Generation:** 5735 · **Legacy run:** 52424171954
**Main quote time:** 2026-12-29T01:22:25.147940+00:00 · **Legacy report time:** 2026-12-29T01:22:56.558316+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.314 | 71.86 | +1.03% | 1.50x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 177.6628 | 71.33 | +0.92% | 5.61x | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 3 | ALGO/USD ⭐ | 0.10866 | 70.71 | +0.61% | 8.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | UNI/USD ⭐ | 4.6738 | 66.22 | +1.75% | 3.09x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | PUMP/USD ⭐ | 0.003526 | 58.97 | +1.00% | 1.23x | STRONG 74/100 | HIGH 62/100 | Watch |
| 6 | ENA/USD | 0.1248 | 58.88 | +2.04% | 28.66x | STRONG 79/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD | 69.26 | 54.70 | +0.51% | 0.43x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | STRK/USD ⭐ | 0.05545 | 54.23 | +1.33% | 1.33x | STRONG 77/100 | HIGH 61/100 | Watch |
| 9 | RIVER/USD ⭐ | 1.4378 | 51.24 | +0.53% | 2.13x | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 10 | DRV/USD | 0.32922 | 48.11 | +0.30% | 2.95x | STRONG 79/100 | HIGH 67/100 | Watch |
| 11 | CC/USD ⭐ | 0.08909 | 47.92 | +0.11% | 1.32x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 12 | HBAR/USD | 0.04569 | 40.70 | +0.97% | 0.30x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 49026 | 62.63 | +0.42% | 3.06x | 139129 | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.10866 | 62.61 | +0.61% | 8.81x | 6144 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 37.295 | 61.01 | +1.03% | 1.50x | 13743 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1576.06 | 60.65 | +0.47% | 2.59x | 45538 | STRONG 85/100 | HIGH 55/100 | Watch |
| 5 | UNI/USD ⭐ | 4.679 | 56.91 | +1.75% | 3.09x | 4914 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | STRK/USD ⭐ | 0.05545 | 54.88 | +1.33% | 1.33x | 7685 | STRONG 77/100 | HIGH 61/100 | Watch |
| 7 | TAO/USD ⭐ | 177.6628 | 50.78 | +0.92% | 5.61x | 9162 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 8 | RIVER/USD ⭐ | 1.4329 | 50.51 | +0.53% | 2.13x | 3124 | STRONG 85/100 | HIGH 66/100 | Consider small entry |
| 9 | PUMP/USD ⭐ | 0.003512 | 43.75 | +1.00% | 1.23x | 7286 | MODERATE 67/100 | HIGH 62/100 | Watch |
| 10 | CC/USD ⭐ | 0.08909 | 40.87 | +0.11% | 1.32x | 10765 | MODERATE 65/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, TAO/USD, ALGO/USD, UNI/USD, PUMP/USD, STRK/USD, RIVER/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
