# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T23:25:07.220587+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48429351699
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7dfea9cf34e1c066c6137827b4b367436f113277 (atomic ledger/results publication)
**Ledger generation:** 3603 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 50331 | 97.941 | 99.944 | +6.42% | -0.07% | 0.84x | 0.0 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.07659 | 96.667 | 80.686 | +8.87% | +0.20% | 14.50x | 15.7 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1507.99 | 95.371 | 93.981 | +5.57% | +0.04% | 1.12x | 0.1 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 4 | HYPE/USD | 63.93 | 88.214 | 99.218 | +7.77% | -0.58% | 0.19x | 1.6 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | VVV/USD | 24.446 | 85.143 | 89.119 | +6.30% | +0.34% | 0.43x | 2.9 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 35.72 | 84.087 | 69.227 | +2.23% | -0.03% | 2.78x | 2.8 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 7 | XRP/USD | 0.81318 | 80.980 | 76.470 | +3.13% | -0.11% | 1.51x | 0.9 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | CAP/USD | 0.092898 | 80.212 | 82.465 | +11.41% | +0.48% | 0.54x | 3.1 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 62 | 76.799 | 81.405 | +3.89% | -0.16% | 0.62x | 1.6 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LINK/USD | 7.53611 | 71.216 | 78.966 | +3.72% | +0.10% | 0.18x | 4.1 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AAVE/USD | 92.41 | 70.906 | 77.561 | +4.41% | +0.08% | 0.30x | 6.5 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5963 | 68.906 | 60.916 | +0.97% | +0.05% | 1.77x | 1.7 | 2026-12-09T23:25:00.905275+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.944 | 50331 | -0.07% | 0.84x |
| 2 | HYPE/USD | 99.218 | 63.93 | -0.58% | 0.19x |
| 3 | ETH/USD | 93.981 | 1507.99 | +0.04% | 1.12x |
| 4 | VVV/USD | 89.119 | 24.446 | +0.34% | 0.43x |
| 5 | CAP/USD | 82.465 | 0.092898 | +0.48% | 0.54x |
| 6 | SOL/USD | 81.405 | 62 | -0.16% | 0.62x |
| 7 | TRUST/USD | 80.686 | 0.07659 | +0.20% | 14.50x |
| 8 | LINK/USD | 78.966 | 7.53611 | +0.10% | 0.18x |
| 9 | AAVE/USD | 77.561 | 92.41 | +0.08% | 0.30x |
| 10 | XRP/USD | 76.470 | 0.81318 | -0.11% | 1.51x |
| 11 | LTC/USD | 69.227 | 35.72 | -0.03% | 2.78x |
| 12 | SUI/USD | 60.916 | 0.5963 | +0.05% | 1.77x |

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

- Persisted scans: 3603; predictions: 33964; observations: 2183160.
- Matured sampled outcomes across 1/6/24/48h: 95318; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48429351699 · **Generation:** 3603 · **Legacy run:** 48429351699
**Main quote time:** 2026-12-09T23:25:07.220587+00:00 · **Legacy report time:** 2026-12-09T23:25:42.541144+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 50331 | 97.94 | -0.07% | 0.84x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 2 | TRUST/USD ⭐ | 0.07659 | 96.67 | +0.20% | 14.50x | STRONG 98/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1507.99 | 95.37 | +0.04% | 1.12x | STRONG 73/100 | HIGH 62/100 | Watch |
| 4 | HYPE/USD | 63.93 | 88.21 | -0.58% | 0.19x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 5 | VVV/USD | 24.446 | 85.14 | +0.34% | 0.43x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 35.72 | 84.09 | -0.03% | 2.78x | STRONG 72/100 | HIGH 61/100 | Watch |
| 7 | XRP/USD | 0.81318 | 80.98 | -0.11% | 1.51x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | CAP/USD | 0.092898 | 80.21 | +0.48% | 0.54x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 62 | 76.80 | -0.16% | 0.62x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 10 | LINK/USD | 7.53611 | 71.22 | +0.10% | 0.18x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | AAVE/USD | 92.41 | 70.91 | +0.08% | 0.30x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5963 | 68.91 | +0.05% | 1.77x | MODERATE 69/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07653 | 86.70 | +0.20% | 14.50x | 14558 | STRONG 93/100 | HIGH 61/100 | Watch |

**Same-run overlap:** TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
