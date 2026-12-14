# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T12:33:02.337408+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49286458778
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 370b4ce2468fd4fac3dfd3a80fd1e4314f9ff18e (atomic ledger/results publication)
**Ledger generation:** 4108 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.42 | 85.995 | 65.248 | +1.58% | +1.15% | 2.94x | 1.6 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MOG/USD | 6.161e-08 | 76.163 | 59.720 | +11.57% | +2.85% | 1.22x | 35.6 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | MON/USD | 0.00716 | 62.776 | 73.328 | +5.92% | -1.10% | 0.50x | 14.0 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | WEAK 31/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | TAO/USD | 151.5859 | 59.782 | 59.629 | +2.23% | +0.46% | 0.79x | 6.7 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CC/USD | 0.0719 | 56.305 | 48.085 | +2.52% | +0.10% | 1.77x | 5.6 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | MODERATE 63/100 | HIGH 60/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09557 | 50.833 | 55.528 | +2.82% | +0.93% | 0.07x | 9.4 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TIA/USD | 0.2429 | 50.721 | 52.912 | +3.23% | +0.12% | 0.72x | 4.1 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | ATOM/USD | 0.984 | 46.356 | 29.878 | +0.80% | +0.30% | 14.57x | 13.2 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | UNI/USD | 4.0155 | 42.031 | 46.592 | +1.51% | +0.65% | 0.22x | 5.7 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.278039 | 38.234 | 39.533 | +0.67% | -0.06% | 0.90x | 0.6 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | STRK/USD | 0.03877 | 35.734 | 38.216 | +0.94% | -0.08% | 0.79x | 12.9 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 12 | HBAR/USD | 0.04734 | 27.309 | 32.306 | +0.28% | +0.06% | 0.47x | 4.2 | 2026-12-14T12:32:53.766791+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 73.328 | 0.00716 | -1.10% | 0.50x |
| 2 | HYPE/USD | 65.248 | 62.42 | +1.15% | 2.94x |
| 3 | MOG/USD | 59.720 | 6.161e-08 | +2.85% | 1.22x |
| 4 | TAO/USD | 59.629 | 151.5859 | +0.46% | 0.79x |
| 5 | ALGO/USD | 55.528 | 0.09557 | +0.93% | 0.07x |
| 6 | TIA/USD | 52.912 | 0.2429 | +0.12% | 0.72x |
| 7 | CC/USD | 48.085 | 0.0719 | +0.10% | 1.77x |
| 8 | UNI/USD | 46.592 | 4.0155 | +0.65% | 0.22x |
| 9 | TRX/USD | 39.533 | 0.278039 | -0.06% | 0.90x |
| 10 | STRK/USD | 38.216 | 0.03877 | -0.08% | 0.79x |
| 11 | HBAR/USD | 32.306 | 0.04734 | +0.06% | 0.47x |
| 12 | ATOM/USD | 29.878 | 0.984 | +0.30% | 14.57x |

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

- Persisted scans: 4108; predictions: 39469; observations: 2485372.
- Matured sampled outcomes across 1/6/24/48h: 117118; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49286458778 · **Generation:** 4108 · **Legacy run:** 49286458778
**Main quote time:** 2026-12-14T12:33:02.337408+00:00 · **Legacy report time:** 2026-12-14T12:33:44.659033+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.42 | 86.00 | +1.15% | 2.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MOG/USD ⭐ | 6.161e-08 | 76.16 | +2.85% | 1.22x | MODERATE 68/100 | VERY_HIGH 79/100 | Watch |
| 3 | MON/USD | 0.00716 | 62.78 | -1.10% | 0.50x | WEAK 31/100 | EXTREME 86/100 | Do nothing |
| 4 | TAO/USD | 151.5859 | 59.78 | +0.46% | 0.79x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 5 | CC/USD ⭐ | 0.0719 | 56.30 | +0.10% | 1.77x | STRONG 73/100 | HIGH 60/100 | Watch |
| 6 | ALGO/USD | 0.09557 | 50.83 | +0.93% | 0.07x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 7 | TIA/USD | 0.2429 | 50.72 | +0.12% | 0.72x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |
| 8 | ATOM/USD | 0.984 | 46.36 | +0.30% | 14.57x | STRONG 73/100 | VERY_HIGH 73/100 | Watch |
| 9 | UNI/USD | 4.0155 | 42.03 | +0.65% | 0.22x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD | 0.278039 | 38.23 | -0.06% | 0.90x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | STRK/USD | 0.03877 | 35.73 | -0.08% | 0.79x | WEAK 18/100 | VERY_HIGH 74/100 | Do nothing |
| 12 | HBAR/USD | 0.04734 | 27.31 | +0.06% | 0.47x | WEAK 34/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MOG/USD ⭐ | 6.161e-08 | 79.41 | +2.85% | 1.22x | 2520 | STRONG 75/100 | VERY_HIGH 79/100 | Watch |
| 2 | TRUMP/USD | 0.8245 | 74.12 | +0.31% | 1.76x | 2419 | STRONG 77/100 | HIGH 66/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 62.2 | 71.40 | +1.15% | 2.94x | 9971 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.07186 | 60.78 | +0.10% | 1.77x | 2929 | STRONG 75/100 | HIGH 60/100 | Watch |

**Same-run overlap:** HYPE/USD, MOG/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
