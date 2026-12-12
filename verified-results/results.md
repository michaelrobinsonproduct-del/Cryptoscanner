# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T02:36:51.391730+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48919485338
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7dff3f6d18a4fd9432ff09390bd53a475f4387cc (atomic ledger/results publication)
**Ledger generation:** 3857 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.7773 | 73.194 | 57.453 | +0.41% | +0.15% | 3.77x | 0.9 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 722.78 | 67.133 | 59.526 | +0.81% | +0.47% | 1.53x | 2.4 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SYRUP/USD | 0.06979 | 66.241 | 51.956 | +3.98% | -0.14% | 5.22x | 14.3 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1322 | 63.063 | 72.532 | +10.63% | -0.98% | 0.54x | 7.6 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | WEAK 37/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | XBT/USD | 47404.5 | 63.043 | 62.026 | +1.01% | +0.12% | 1.04x | 0.0 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | TRX/USD | 0.268728 | 61.038 | 45.831 | +0.40% | +0.04% | 9.24x | 0.5 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0475026 | 56.920 | 51.614 | +0.47% | +0.23% | 1.41x | 0.0 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ENA/USD | 0.0986 | 55.759 | 48.235 | +2.39% | +0.82% | 1.34x | 20.3 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 9 | SOL/USD | 57.5 | 53.807 | 56.697 | +0.37% | +0.12% | 0.65x | 1.7 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1456.39 | 53.350 | 58.633 | +0.52% | +0.19% | 0.38x | 0.1 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 446.92 | 41.016 | 37.715 | +0.31% | +0.02% | 1.32x | 1.6 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | MODERATE 56/100 | HIGH 60/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04688 | 36.249 | 37.004 | +0.54% | +0.43% | 0.71x | 4.3 | 2026-12-12T02:36:43.634772+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 72.532 | 0.1322 | -0.98% | 0.54x |
| 2 | XBT/USD | 62.026 | 47404.5 | +0.12% | 1.04x |
| 3 | ZEC/USD | 59.526 | 722.78 | +0.47% | 1.53x |
| 4 | ETH/USD | 58.633 | 1456.39 | +0.19% | 0.38x |
| 5 | XRP/USD | 57.453 | 0.7773 | +0.15% | 3.77x |
| 6 | SOL/USD | 56.697 | 57.5 | +0.12% | 0.65x |
| 7 | SYRUP/USD | 51.956 | 0.06979 | -0.14% | 5.22x |
| 8 | XDG/USD | 51.614 | 0.0475026 | +0.23% | 1.41x |
| 9 | ENA/USD | 48.235 | 0.0986 | +0.82% | 1.34x |
| 10 | TRX/USD | 45.831 | 0.268728 | +0.04% | 9.24x |
| 11 | BNB/USD | 37.715 | 446.92 | +0.02% | 1.32x |
| 12 | HBAR/USD | 37.004 | 0.04688 | +0.43% | 0.71x |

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

- Persisted scans: 3857; predictions: 36521; observations: 2334342.
- Matured sampled outcomes across 1/6/24/48h: 105221; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 766 (sampled only; not a success-rate estimate).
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

**Writer:** 48919485338 · **Generation:** 3857 · **Legacy run:** 48919485338
**Main quote time:** 2026-12-12T02:36:51.391730+00:00 · **Legacy report time:** 2026-12-12T02:37:44.337626+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.7773 | 73.19 | +0.15% | 3.77x | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 722.78 | 67.13 | +0.47% | 1.53x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | SYRUP/USD | 0.06979 | 66.24 | -0.14% | 5.22x | MODERATE 58/100 | VERY_HIGH 79/100 | Watch |
| 4 | PONS/USD | 0.1322 | 63.06 | -0.98% | 0.54x | WEAK 37/100 | EXTREME 88/100 | Do nothing |
| 5 | XBT/USD ⭐ | 47404.5 | 63.04 | +0.12% | 1.04x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 6 | TRX/USD | 0.268728 | 61.04 | +0.04% | 9.24x | STRONG 76/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0475026 | 56.92 | +0.23% | 1.41x | STRONG 83/100 | HIGH 55/100 | Watch |
| 8 | ENA/USD ⭐ | 0.0986 | 55.76 | +0.82% | 1.34x | STRONG 73/100 | HIGH 67/100 | Watch |
| 9 | SOL/USD | 57.5 | 53.81 | +0.12% | 0.65x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1456.39 | 53.35 | +0.19% | 0.38x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 446.92 | 41.02 | +0.02% | 1.32x | MODERATE 56/100 | HIGH 60/100 | Watch |
| 12 | HBAR/USD | 0.04688 | 36.25 | +0.43% | 0.71x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47372.4 | 63.73 | +0.12% | 1.04x | 163543 | MODERATE 67/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.77687 | 63.21 | +0.15% | 3.77x | 26048 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD ⭐ | 0.0986 | 61.48 | +0.82% | 1.34x | 2845 | STRONG 81/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD ⭐ | 722.09 | 59.15 | +0.47% | 1.53x | 26640 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD | 0.5785 | 58.23 | +0.24% | 2.56x | 4884 | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0475146 | 56.19 | +0.23% | 1.41x | 5604 | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | PEARL/USD | 1.6378 | 49.81 | +0.37% | 1.50x | 8840 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XRP/USD, ZEC/USD, XBT/USD, XDG/USD, ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
