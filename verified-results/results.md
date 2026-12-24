# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T18:00:16.687140+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51638641076
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 27b8f1d1a9a13f57022823dbe45d846bb50145e5 (atomic ledger/results publication)
**Ledger generation:** 5297 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 783.53 | 103.102 | 95.213 | +10.09% | -1.42% | 10.12x | 9.6 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | XRP/USD | 0.81576 | 98.667 | 92.142 | +5.36% | +0.43% | 1.44x | 0.7 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1316 | 96.177 | 82.315 | +4.44% | -0.23% | 20.65x | 7.6 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 49553.9 | 94.293 | 92.954 | +5.42% | -0.31% | 1.29x | 0.0 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003051 | 91.024 | 87.701 | +9.28% | +0.16% | 1.25x | 9.8 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1571.78 | 89.396 | 76.654 | +3.10% | -0.45% | 2.97x | 0.1 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 61.08 | 83.534 | 76.899 | +3.25% | -0.26% | 1.79x | 1.6 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.475 | 78.426 | 74.276 | +7.28% | +0.12% | 1.35x | 12.1 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 9 | HYPE/USD | 69.12 | 77.354 | 63.725 | +1.45% | -0.27% | 6.17x | 2.9 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 10 | VVV/USD | 33.451 | 75.640 | 73.821 | +3.24% | -0.16% | 1.26x | 7.8 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 11 | MON/USD | 0.00887 | 70.289 | 71.570 | +6.10% | -0.11% | 0.93x | 11.3 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | CC/USD | 0.08308 | 70.234 | 70.376 | +5.16% | +0.08% | 0.94x | 1.2 | 2026-12-24T18:00:10.575878+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 95.213 | 783.53 | -1.42% | 10.12x |
| 2 | XBT/USD | 92.954 | 49553.9 | -0.31% | 1.29x |
| 3 | XRP/USD | 92.142 | 0.81576 | +0.43% | 1.44x |
| 4 | PUMP/USD | 87.701 | 0.003051 | +0.16% | 1.25x |
| 5 | ENA/USD | 82.315 | 0.1316 | -0.23% | 20.65x |
| 6 | SOL/USD | 76.899 | 61.08 | -0.26% | 1.79x |
| 7 | ETH/USD | 76.654 | 1571.78 | -0.45% | 2.97x |
| 8 | LIGHTER/USD | 74.276 | 2.475 | +0.12% | 1.35x |
| 9 | VVV/USD | 73.821 | 33.451 | -0.16% | 1.26x |
| 10 | MON/USD | 71.570 | 0.00887 | -0.11% | 0.93x |
| 11 | CC/USD | 70.376 | 0.08308 | +0.08% | 0.94x |
| 12 | HYPE/USD | 63.725 | 69.12 | -0.27% | 6.17x |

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

- Persisted scans: 5297; predictions: 51306; observations: 3198903.
- Matured sampled outcomes across 1/6/24/48h: 151938; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1122 (sampled only; not a success-rate estimate).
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

**Writer:** 51638641076 · **Generation:** 5297 · **Legacy run:** 51638641076
**Main quote time:** 2026-12-24T18:00:16.687140+00:00 · **Legacy report time:** 2026-12-24T18:00:40.017167+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 783.53 | 103.10 | -1.42% | 10.12x | STRONG 80/100 | HIGH 65/100 | Do nothing |
| 2 | XRP/USD ⭐ | 0.81576 | 98.67 | +0.43% | 1.44x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ENA/USD | 0.1316 | 96.18 | -0.23% | 20.65x | STRONG 78/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 49553.9 | 94.29 | -0.31% | 1.29x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | PUMP/USD ⭐ | 0.003051 | 91.02 | +0.16% | 1.25x | STRONG 81/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1571.78 | 89.40 | -0.45% | 2.97x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 61.08 | 83.53 | -0.26% | 1.79x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | LIGHTER/USD | 2.475 | 78.43 | +0.12% | 1.35x | MODERATE 69/100 | HIGH 66/100 | Watch |
| 9 | HYPE/USD | 69.12 | 77.35 | -0.27% | 6.17x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 10 | VVV/USD | 33.451 | 75.64 | -0.16% | 1.26x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 11 | MON/USD | 0.00887 | 70.29 | -0.11% | 0.93x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 12 | CC/USD | 0.08308 | 70.23 | +0.08% | 0.94x | MODERATE 55/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.81575 | 100.00 | +0.43% | 1.44x | 45891 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD | 389.78 | 84.13 | +1.54% | 1.40x | 11927 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.003052 | 82.07 | +0.16% | 1.25x | 8251 | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | ALGO/USD | 0.1127 | 77.72 | +0.17% | 1.05x | 6026 | MODERATE 59/100 | HIGH 68/100 | Watch |

**Same-run overlap:** XRP/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
