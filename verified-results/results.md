# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T17:09:19.293960+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48357062066
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5e5fa46057096e599881a4f8c1aa92be94dcf777 (atomic ledger/results publication)
**Ledger generation:** 3568 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 50793.3 | 100.200 | 99.990 | +7.40% | +0.06% | 0.99x | 0.0 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 2 | AAVE/USD | 92.65 | 98.851 | 78.392 | +4.68% | +1.09% | 11.98x | 3.2 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 63.59 | 97.372 | 99.214 | +7.20% | +0.25% | 0.69x | 1.6 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | VVV/USD | 24.1 | 94.573 | 72.691 | +4.80% | +2.99% | 1.69x | 9.6 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ETH/USD | 1509.05 | 88.127 | 94.501 | +5.65% | -0.22% | 0.47x | 0.1 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | LINK/USD | 7.50924 | 85.922 | 76.975 | +3.35% | -0.33% | 2.06x | 2.9 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 62.04 | 78.600 | 81.875 | +3.95% | -0.24% | 0.79x | 1.6 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LTC/USD | 36.29 | 77.434 | 77.626 | +3.86% | +0.17% | 0.90x | 8.3 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | DGAI/USD | 0.77902 | 72.995 | 75.192 | +5.61% | -0.42% | 0.99x | 18.9 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0495539 | 70.197 | 69.688 | +2.12% | -0.35% | 1.23x | 0.3 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6008 | 69.074 | 64.857 | +1.73% | -0.20% | 1.52x | 1.7 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 12 | TRUST/USD | 0.07509 | 68.277 | 80.799 | +6.74% | -2.79% | 1.14x | 21.3 | 2026-12-09T17:09:13.028452+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 84/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50793.3 | +0.06% | 0.99x |
| 2 | HYPE/USD | 99.214 | 63.59 | +0.25% | 0.69x |
| 3 | ETH/USD | 94.501 | 1509.05 | -0.22% | 0.47x |
| 4 | SOL/USD | 81.875 | 62.04 | -0.24% | 0.79x |
| 5 | TRUST/USD | 80.799 | 0.07509 | -2.79% | 1.14x |
| 6 | AAVE/USD | 78.392 | 92.65 | +1.09% | 11.98x |
| 7 | LTC/USD | 77.626 | 36.29 | +0.17% | 0.90x |
| 8 | LINK/USD | 76.975 | 7.50924 | -0.33% | 2.06x |
| 9 | DGAI/USD | 75.192 | 0.77902 | -0.42% | 0.99x |
| 10 | VVV/USD | 72.691 | 24.1 | +2.99% | 1.69x |
| 11 | XDG/USD | 69.688 | 0.0495539 | -0.35% | 1.23x |
| 12 | SUI/USD | 64.857 | 0.6008 | -0.20% | 1.52x |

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

- Persisted scans: 3568; predictions: 33544; observations: 2162231.
- Matured sampled outcomes across 1/6/24/48h: 94111; gap abstentions: 36337. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48357062066 · **Generation:** 3568 · **Legacy run:** 48357062066
**Main quote time:** 2026-12-09T17:09:19.293960+00:00 · **Legacy report time:** 2026-12-09T17:09:54.673398+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 50793.3 | 100.20 | +0.06% | 0.99x | STRONG 70/100 | HIGH 62/100 | Watch |
| 2 | AAVE/USD ⭐ | 92.65 | 98.85 | +1.09% | 11.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD | 63.59 | 97.37 | +0.25% | 0.69x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 4 | VVV/USD ⭐ | 24.1 | 94.57 | +2.99% | 1.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD | 1509.05 | 88.13 | -0.22% | 0.47x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | LINK/USD | 7.50924 | 85.92 | -0.33% | 2.06x | STRONG 73/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 62.04 | 78.60 | -0.24% | 0.79x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | LTC/USD | 36.29 | 77.43 | +0.17% | 0.90x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 9 | DGAI/USD | 0.77902 | 72.99 | -0.42% | 0.99x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 10 | XDG/USD | 0.0495539 | 70.20 | -0.35% | 1.23x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 11 | SUI/USD | 0.6008 | 69.07 | -0.20% | 1.52x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 12 | TRUST/USD | 0.07509 | 68.28 | -2.79% | 1.14x | WEAK 34/100 | VERY_HIGH 84/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AAVE/USD ⭐ | 92.6 | 100.00 | +1.09% | 11.98x | 6256 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.036 | 89.10 | +2.99% | 1.69x | 7228 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** AAVE/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
