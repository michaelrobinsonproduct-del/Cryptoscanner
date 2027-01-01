# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T11:02:14.363824+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53128406493
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e81095d91ef06e3f8e05e7cf793c3dccaad6a2b9 (atomic ledger/results publication)
**Ledger generation:** 6144 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6854 | 116.808 | 96.651 | +7.53% | +1.03% | 3.06x | 6.7 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.08143 | 104.624 | 87.156 | +5.56% | +0.49% | 6.88x | 13.5 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ADA/USD | 0.128719 | 94.237 | 75.159 | +3.31% | +0.82% | 3.23x | 6.0 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TIA/USD | 0.2631 | 93.941 | 74.930 | +8.49% | +0.80% | 3.05x | 3.8 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 5 | FARTCOIN/USD | 0.0651 | 92.400 | 79.213 | +9.15% | +0.31% | 2.16x | 13.8 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | STRONG 96/100 | HIGH 61/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 60.89 | 82.238 | 67.773 | +1.94% | +0.18% | 2.36x | 1.6 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.75045 | 82.210 | 66.000 | +1.58% | +0.24% | 3.70x | 0.1 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | NIGHT/USD | 0.04374 | 81.913 | 86.758 | +7.81% | +0.14% | 0.45x | 2.3 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5586 | 79.678 | 66.216 | +1.73% | +0.07% | 2.31x | 1.8 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1279 | 75.043 | 72.827 | +4.66% | -0.08% | 1.26x | 7.8 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 11 | DGAI/USD | 0.76129 | 69.506 | 69.940 | +4.37% | -0.16% | 1.04x | 10.9 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | HYPE/USD | 71.66 | 66.654 | 70.409 | +2.40% | +0.22% | 0.51x | 2.8 | 2027-01-01T11:02:05.025292+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.651 | 2.6854 | +1.03% | 3.06x |
| 2 | STRK/USD | 87.156 | 0.08143 | +0.49% | 6.88x |
| 3 | NIGHT/USD | 86.758 | 0.04374 | +0.14% | 0.45x |
| 4 | FARTCOIN/USD | 79.213 | 0.0651 | +0.31% | 2.16x |
| 5 | ADA/USD | 75.159 | 0.128719 | +0.82% | 3.23x |
| 6 | TIA/USD | 74.930 | 0.2631 | +0.80% | 3.05x |
| 7 | ENA/USD | 72.827 | 0.1279 | -0.08% | 1.26x |
| 8 | HYPE/USD | 70.409 | 71.66 | +0.22% | 0.51x |
| 9 | DGAI/USD | 69.940 | 0.76129 | -0.16% | 1.04x |
| 10 | SOL/USD | 67.773 | 60.89 | +0.18% | 2.36x |
| 11 | SUI/USD | 66.216 | 0.5586 | +0.07% | 2.31x |
| 12 | XRP/USD | 66.000 | 0.75045 | +0.24% | 3.70x |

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

- Persisted scans: 6144; predictions: 59619; observations: 3710705.
- Matured sampled outcomes across 1/6/24/48h: 185098; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1402 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53128406493 · **Generation:** 6144 · **Legacy run:** 53128406493
**Main quote time:** 2027-01-01T11:02:14.363824+00:00 · **Legacy report time:** 2027-01-01T11:03:05.188232+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6854 | 116.81 | +1.03% | 3.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.08143 | 104.62 | +0.49% | 6.88x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ADA/USD ⭐ | 0.128719 | 94.24 | +0.82% | 3.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TIA/USD ⭐ | 0.2631 | 93.94 | +0.80% | 3.05x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 5 | FARTCOIN/USD ⭐ | 0.0651 | 92.40 | +0.31% | 2.16x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 60.89 | 82.24 | +0.18% | 2.36x | STRONG 96/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD | 0.75045 | 82.21 | +0.24% | 3.70x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 8 | NIGHT/USD | 0.04374 | 81.91 | +0.14% | 0.45x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.5586 | 79.68 | +0.07% | 2.31x | STRONG 85/100 | HIGH 55/100 | Watch |
| 10 | ENA/USD | 0.1279 | 75.04 | -0.08% | 1.26x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 11 | DGAI/USD | 0.76129 | 69.51 | -0.16% | 1.04x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 12 | HYPE/USD | 71.66 | 66.65 | +0.22% | 0.51x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6876 | 100.00 | +1.03% | 3.06x | 21660 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.08104 | 94.48 | +0.49% | 6.88x | 11336 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ADA/USD ⭐ | 0.128618 | 89.18 | +0.82% | 3.23x | 13364 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | DOT/USD | 0.5406 | 87.51 | +0.45% | 4.76x | 8174 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | FARTCOIN/USD ⭐ | 0.0651 | 82.26 | +0.31% | 2.16x | 2996 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | TIA/USD ⭐ | 0.2628 | 81.51 | +0.80% | 3.05x | 3203 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 60.89 | 77.99 | +0.18% | 2.36x | 33176 | STRONG 94/100 | HIGH 55/100 | Watch |
| 8 | LINK/USD | 7.56202 | 73.06 | +0.19% | 1.36x | 16949 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, STRK/USD, ADA/USD, TIA/USD, FARTCOIN/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
