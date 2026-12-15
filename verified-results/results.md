# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T04:38:10.168621+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49464124858
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a864925594c51473dd1c72548607eb83b184a5a4 (atomic ledger/results publication)
**Ledger generation:** 4205 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00766 | 88.583 | 73.559 | +5.36% | +0.26% | 2.37x | 13.1 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | INJ/USD | 4.793 | 70.601 | 61.436 | +3.68% | +0.95% | 1.44x | 8.3 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09302 | 66.681 | 55.315 | +2.22% | +0.28% | 2.00x | 7.5 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03481 | 66.266 | 54.123 | +1.16% | -0.57% | 2.98x | 2.9 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XAUT/USD | 3678.1 | 54.038 | 38.847 | +0.85% | +0.04% | 4.84x | 0.3 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1008 | 52.818 | 46.971 | +1.31% | +0.20% | 1.48x | 9.9 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 7 | QNT/USD | 114.23 | 51.789 | 57.095 | +2.73% | +0.30% | 0.32x | 10.5 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ARB/USD | 0.0973 | 49.303 | 35.332 | +0.41% | -0.21% | 5.78x | 10.3 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 9 | SENT/USD | 0.022685 | 47.144 | 33.001 | +0.87% | -0.17% | 4.59x | 7.9 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | XMR/USD | 355.94 | 46.825 | 52.658 | +0.77% | +0.35% | 0.24x | 15.5 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | CC/USD | 0.0703 | 44.326 | 37.124 | +0.50% | -0.65% | 2.05x | 5.7 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 12 | ICNT/USD | 0.4495 | 40.058 | 43.770 | +3.05% | -0.02% | 0.64x | 29.0 | 2026-12-15T04:38:03.908611+00:00 | Not calibrated | WEAK 15/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 73.559 | 0.00766 | +0.26% | 2.37x |
| 2 | INJ/USD | 61.436 | 4.793 | +0.95% | 1.44x |
| 3 | QNT/USD | 57.095 | 114.23 | +0.30% | 0.32x |
| 4 | ALGO/USD | 55.315 | 0.09302 | +0.28% | 2.00x |
| 5 | NIGHT/USD | 54.123 | 0.03481 | -0.57% | 2.98x |
| 6 | XMR/USD | 52.658 | 355.94 | +0.35% | 0.24x |
| 7 | ENA/USD | 46.971 | 0.1008 | +0.20% | 1.48x |
| 8 | ICNT/USD | 43.770 | 0.4495 | -0.02% | 0.64x |
| 9 | XAUT/USD | 38.847 | 3678.1 | +0.04% | 4.84x |
| 10 | CC/USD | 37.124 | 0.0703 | -0.65% | 2.05x |
| 11 | ARB/USD | 35.332 | 0.0973 | -0.21% | 5.78x |
| 12 | SENT/USD | 33.001 | 0.022685 | -0.17% | 4.59x |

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

- Persisted scans: 4205; predictions: 40400; observations: 2543756.
- Matured sampled outcomes across 1/6/24/48h: 120611; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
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

**Writer:** 49464124858 · **Generation:** 4205 · **Legacy run:** 49464124858
**Main quote time:** 2026-12-15T04:38:10.168621+00:00 · **Legacy report time:** 2026-12-15T04:38:39.978969+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00766 | 88.58 | +0.26% | 2.37x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | INJ/USD ⭐ | 4.793 | 70.60 | +0.95% | 1.44x | STRONG 90/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.09302 | 66.68 | +0.28% | 2.00x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD | 0.03481 | 66.27 | -0.57% | 2.98x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | XAUT/USD | 3678.1 | 54.04 | +0.04% | 4.84x | STRONG 72/100 | HIGH 60/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1008 | 52.82 | +0.20% | 1.48x | STRONG 71/100 | HIGH 55/100 | Watch |
| 7 | QNT/USD | 114.23 | 51.79 | +0.30% | 0.32x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | ARB/USD | 0.0973 | 49.30 | -0.21% | 5.78x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 9 | SENT/USD | 0.022685 | 47.14 | -0.17% | 4.59x | MODERATE 54/100 | VERY_HIGH 73/100 | Watch |
| 10 | XMR/USD | 355.94 | 46.83 | +0.35% | 0.24x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 11 | CC/USD | 0.0703 | 44.33 | -0.65% | 2.05x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 12 | ICNT/USD | 0.4495 | 40.06 | -0.02% | 0.64x | WEAK 15/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00766 | 83.80 | +0.26% | 2.37x | 7597 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | INJ/USD ⭐ | 4.793 | 79.12 | +0.95% | 1.44x | 4367 | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.09296 | 60.79 | +0.28% | 2.00x | 6667 | STRONG 80/100 | HIGH 61/100 | Consider small entry |
| 4 | ENA/USD ⭐ | 0.1006 | 45.46 | +0.20% | 1.48x | 3260 | MODERATE 63/100 | HIGH 61/100 | Watch |

**Same-run overlap:** MON/USD, INJ/USD, ALGO/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
