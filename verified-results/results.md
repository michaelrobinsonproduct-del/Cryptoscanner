# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T23:08:47.486329+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50406367282
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 171851f79827849b5097e4f0d7c3dbafbca88e48 (atomic ledger/results publication)
**Ledger generation:** 4626 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.45 | 94.743 | 97.616 | +6.30% | +0.03% | 0.70x | 3.0 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | VVV/USD | 28.327 | 91.242 | 98.588 | +8.59% | +0.12% | 0.21x | 2.8 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1517.07 | 87.250 | 94.779 | +5.69% | -0.50% | 0.50x | 0.1 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | UNI/USD | 4.3944 | 81.874 | 83.158 | +10.59% | -0.85% | 1.30x | 5.0 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5864 | 80.723 | 89.775 | +5.09% | -0.86% | 0.53x | 1.7 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002753 | 78.840 | 85.242 | +9.25% | -0.58% | 0.65x | 3.6 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.3363 | 77.823 | 86.507 | +4.78% | -0.41% | 0.34x | 3.9 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LINK/USD | 7.77827 | 77.067 | 84.788 | +4.42% | -0.68% | 0.57x | 2.3 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0477791 | 73.932 | 77.336 | +4.72% | -0.65% | 0.98x | 1.5 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 45675 | 69.892 | 69.066 | +2.01% | -0.45% | 1.31x | 0.0 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 11 | QNT/USD | 122.39 | 68.687 | 79.150 | +6.08% | -0.42% | 0.17x | 4.1 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SOL/USD | 57.6 | 64.442 | 73.746 | +2.80% | -0.57% | 0.35x | 1.7 | 2026-12-18T23:08:39.034152+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 98.588 | 28.327 | +0.12% | 0.21x |
| 2 | HYPE/USD | 97.616 | 66.45 | +0.03% | 0.70x |
| 3 | ETH/USD | 94.779 | 1517.07 | -0.50% | 0.50x |
| 4 | SUI/USD | 89.775 | 0.5864 | -0.86% | 0.53x |
| 5 | NEAR/USD | 86.507 | 2.3363 | -0.41% | 0.34x |
| 6 | PUMP/USD | 85.242 | 0.002753 | -0.58% | 0.65x |
| 7 | LINK/USD | 84.788 | 7.77827 | -0.68% | 0.57x |
| 8 | UNI/USD | 83.158 | 4.3944 | -0.85% | 1.30x |
| 9 | QNT/USD | 79.150 | 122.39 | -0.42% | 0.17x |
| 10 | XDG/USD | 77.336 | 0.0477791 | -0.65% | 0.98x |
| 11 | SOL/USD | 73.746 | 57.6 | -0.57% | 0.35x |
| 12 | XBT/USD | 69.066 | 45675 | -0.45% | 1.31x |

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

- Persisted scans: 4626; predictions: 45376; observations: 2795591.
- Matured sampled outcomes across 1/6/24/48h: 134914; gap abstentions: 42679. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50406367282 · **Generation:** 4626 · **Legacy run:** 50406367282
**Main quote time:** 2026-12-18T23:08:47.486329+00:00 · **Legacy report time:** 2026-12-18T23:09:20.465909+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 66.45 | 94.74 | +0.03% | 0.70x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 2 | VVV/USD | 28.327 | 91.24 | +0.12% | 0.21x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD | 1517.07 | 87.25 | -0.50% | 0.50x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 4 | UNI/USD | 4.3944 | 81.87 | -0.85% | 1.30x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5864 | 80.72 | -0.86% | 0.53x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 6 | PUMP/USD | 0.002753 | 78.84 | -0.58% | 0.65x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 7 | NEAR/USD | 2.3363 | 77.82 | -0.41% | 0.34x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 8 | LINK/USD | 7.77827 | 77.07 | -0.68% | 0.57x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0477791 | 73.93 | -0.65% | 0.98x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 45675 | 69.89 | -0.45% | 1.31x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 11 | QNT/USD | 122.39 | 68.69 | -0.42% | 0.17x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | SOL/USD | 57.6 | 64.44 | -0.57% | 0.35x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
