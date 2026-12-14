# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T12:21:54.819834+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49284673702
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 215a202782fa84acd95331c6df219ff3c5be5069 (atomic ledger/results publication)
**Ledger generation:** 4107 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00722 | 87.357 | 76.995 | +6.80% | +1.40% | 1.34x | 13.8 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | STRONG 84/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MOG/USD | 6.082e-08 | 81.528 | 65.286 | +10.14% | +1.32% | 1.97x | 24.4 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | HYPE/USD | 62.27 | 73.440 | 62.735 | +1.33% | +0.89% | 1.63x | 3.2 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TIA/USD | 0.2428 | 67.203 | 50.550 | +3.19% | +0.33% | 5.22x | 8.2 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 5 | CC/USD | 0.07184 | 64.358 | 48.871 | +2.44% | +0.10% | 3.16x | 2.8 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 6 | MORPHO/USD | 1.35806 | 59.849 | 50.532 | +3.63% | -0.48% | 2.17x | 12.0 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | TAO/USD | 150.7171 | 56.363 | 58.296 | +1.65% | -0.37% | 0.99x | 1.2 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | ALGO/USD | 0.09497 | 45.878 | 52.504 | +2.17% | +0.60% | 0.04x | 6.3 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | UNI/USD | 3.9963 | 37.616 | 44.019 | +1.02% | +0.13% | 0.30x | 4.0 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ATOM/USD | 0.9838 | 34.772 | 27.702 | +0.78% | +0.11% | 1.65x | 17.3 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | TRX/USD | 0.278138 | 33.067 | 40.074 | +0.70% | +0.01% | 0.30x | 0.0 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04741 | 29.099 | 33.347 | +0.42% | +0.06% | 0.54x | 4.2 | 2026-12-14T12:21:46.229435+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.995 | 0.00722 | +1.40% | 1.34x |
| 2 | MOG/USD | 65.286 | 6.082e-08 | +1.32% | 1.97x |
| 3 | HYPE/USD | 62.735 | 62.27 | +0.89% | 1.63x |
| 4 | TAO/USD | 58.296 | 150.7171 | -0.37% | 0.99x |
| 5 | ALGO/USD | 52.504 | 0.09497 | +0.60% | 0.04x |
| 6 | TIA/USD | 50.550 | 0.2428 | +0.33% | 5.22x |
| 7 | MORPHO/USD | 50.532 | 1.35806 | -0.48% | 2.17x |
| 8 | CC/USD | 48.871 | 0.07184 | +0.10% | 3.16x |
| 9 | UNI/USD | 44.019 | 3.9963 | +0.13% | 0.30x |
| 10 | TRX/USD | 40.074 | 0.278138 | +0.01% | 0.30x |
| 11 | HBAR/USD | 33.347 | 0.04741 | +0.06% | 0.54x |
| 12 | ATOM/USD | 27.702 | 0.9838 | +0.11% | 1.65x |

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

- Persisted scans: 4107; predictions: 39457; observations: 2484770.
- Matured sampled outcomes across 1/6/24/48h: 117070; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49284673702 · **Generation:** 4107 · **Legacy run:** 49284673702
**Main quote time:** 2026-12-14T12:21:54.819834+00:00 · **Legacy report time:** 2026-12-14T12:22:34.019216+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00722 | 87.36 | +1.40% | 1.34x | STRONG 94/100 | HIGH 61/100 | Watch |
| 2 | MOG/USD ⭐ | 6.082e-08 | 81.53 | +1.32% | 1.97x | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 3 | HYPE/USD ⭐ | 62.27 | 73.44 | +0.89% | 1.63x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | TIA/USD ⭐ | 0.2428 | 67.20 | +0.33% | 5.22x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 5 | CC/USD ⭐ | 0.07184 | 64.36 | +0.10% | 3.16x | STRONG 87/100 | HIGH 60/100 | Watch |
| 6 | MORPHO/USD | 1.35806 | 59.85 | -0.48% | 2.17x | MODERATE 55/100 | VERY_HIGH 79/100 | Watch |
| 7 | TAO/USD | 150.7171 | 56.36 | -0.37% | 0.99x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 8 | ALGO/USD | 0.09497 | 45.88 | +0.60% | 0.04x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 9 | UNI/USD | 3.9963 | 37.62 | +0.13% | 0.30x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 10 | ATOM/USD | 0.9838 | 34.77 | +0.11% | 1.65x | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |
| 11 | TRX/USD | 0.278138 | 33.07 | +0.01% | 0.30x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 12 | HBAR/USD | 0.04741 | 29.10 | +0.06% | 0.54x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00723 | 80.90 | +1.40% | 1.34x | 5189 | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | MOG/USD ⭐ | 6.116e-08 | 78.15 | +1.32% | 1.97x | 2499 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 3 | TRUMP/USD | 0.8235 | 73.94 | +1.25% | 1.22x | 2351 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 4 | TIA/USD ⭐ | 0.2428 | 72.46 | +0.33% | 5.22x | 2046 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | HYPE/USD ⭐ | 62.26 | 69.78 | +0.89% | 1.63x | 9842 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 6 | CC/USD ⭐ | 0.07184 | 65.33 | +0.10% | 3.16x | 2918 | STRONG 88/100 | HIGH 60/100 | Watch |

**Same-run overlap:** MON/USD, MOG/USD, HYPE/USD, TIA/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
