# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T11:04:05.174156+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49780790060
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 69904848538c40ff70ceaff64c1b71ee1025c4c9 (atomic ledger/results publication)
**Ledger generation:** 4373 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 151.9369 | 86.643 | 86.556 | +5.21% | +1.07% | 0.47x | 9.9 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | HYPE/USD | 64.1 | 81.748 | 76.798 | +3.34% | +0.23% | 1.38x | 3.1 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.561e-06 | 73.895 | 57.767 | +3.01% | +0.23% | 3.20x | 14.0 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | TRUMP/USD | 0.8136 | 72.370 | 66.716 | +7.34% | -1.87% | 2.79x | 25.9 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | AVAX/USD | 5.629 | 71.722 | 55.833 | +2.53% | +0.18% | 4.84x | 5.3 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 6 | LTC/USD | 41.3 | 62.950 | 65.682 | +1.70% | +0.22% | 0.62x | 2.4 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | VVV/USD | 23.981 | 62.748 | 70.325 | +4.18% | +0.01% | 0.24x | 16.2 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XMR/USD | 354.28 | 59.263 | 64.819 | +1.42% | -0.03% | 0.46x | 0.3 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SOL/USD | 55.27 | 58.740 | 59.841 | +0.82% | +0.27% | 0.75x | 1.8 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | BABY/USD | 0.004525 | 55.954 | 57.809 | +5.11% | +0.85% | 0.39x | 17.7 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.5454 | 54.480 | 51.582 | +2.21% | +0.11% | 1.23x | 1.8 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TRX/USD | 0.281136 | 53.051 | 46.375 | +0.86% | +0.02% | 1.66x | 0.8 | 2026-12-16T11:03:58.481801+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 86.556 | 151.9369 | +1.07% | 0.47x |
| 2 | HYPE/USD | 76.798 | 64.1 | +0.23% | 1.38x |
| 3 | VVV/USD | 70.325 | 23.981 | +0.01% | 0.24x |
| 4 | TRUMP/USD | 66.716 | 0.8136 | -1.87% | 2.79x |
| 5 | LTC/USD | 65.682 | 41.3 | +0.22% | 0.62x |
| 6 | XMR/USD | 64.819 | 354.28 | -0.03% | 0.46x |
| 7 | SOL/USD | 59.841 | 55.27 | +0.27% | 0.75x |
| 8 | BABY/USD | 57.809 | 0.004525 | +0.85% | 0.39x |
| 9 | PEPE/USD | 57.767 | 3.561e-06 | +0.23% | 3.20x |
| 10 | AVAX/USD | 55.833 | 5.629 | +0.18% | 4.84x |
| 11 | DOT/USD | 51.582 | 0.5454 | +0.11% | 1.23x |
| 12 | TRX/USD | 46.375 | 0.281136 | +0.02% | 1.66x |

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

- Persisted scans: 4373; predictions: 42370; observations: 2643828.
- Matured sampled outcomes across 1/6/24/48h: 124457; gap abstentions: 39710. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49780790060 · **Generation:** 4373 · **Legacy run:** 49780790060
**Main quote time:** 2026-12-16T11:04:05.174156+00:00 · **Legacy report time:** 2026-12-16T11:04:29.898216+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 151.9369 | 86.64 | +1.07% | 0.47x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 2 | HYPE/USD ⭐ | 64.1 | 81.75 | +0.23% | 1.38x | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.561e-06 | 73.89 | +0.23% | 3.20x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 4 | TRUMP/USD | 0.8136 | 72.37 | -1.87% | 2.79x | MODERATE 56/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | AVAX/USD ⭐ | 5.629 | 71.72 | +0.18% | 4.84x | STRONG 91/100 | HIGH 55/100 | Watch |
| 6 | LTC/USD | 41.3 | 62.95 | +0.22% | 0.62x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | VVV/USD | 23.981 | 62.75 | +0.01% | 0.24x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 8 | XMR/USD | 354.28 | 59.26 | -0.03% | 0.46x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | SOL/USD | 55.27 | 58.74 | +0.27% | 0.75x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | BABY/USD | 0.004525 | 55.95 | +0.85% | 0.39x | MODERATE 53/100 | EXTREME 88/100 | Do nothing |
| 11 | DOT/USD | 0.5454 | 54.48 | +0.11% | 1.23x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 12 | TRX/USD | 0.281136 | 53.05 | +0.02% | 1.66x | MODERATE 62/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.1 | 91.14 | +0.23% | 1.38x | 17783 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.561e-06 | 75.02 | +0.23% | 3.20x | 4361 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD | 0.0991 | 74.09 | +0.71% | 4.45x | 4669 | STRONG 82/100 | HIGH 67/100 | Consider small entry |
| 4 | AVAX/USD ⭐ | 5.628 | 67.94 | +0.18% | 4.84x | 4077 | STRONG 89/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, PEPE/USD, AVAX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
