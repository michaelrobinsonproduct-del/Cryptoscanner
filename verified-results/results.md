# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T10:16:29.857294+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52945479616
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c42aa8731178a527e95c80579a7d7626f7df79fa (atomic ledger/results publication)
**Ledger generation:** 6041 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1054.56 | 106.442 | 96.679 | +8.34% | +0.51% | 1.72x | 6.6 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.10365 | 96.602 | 97.104 | +6.49% | -0.23% | 1.07x | 5.8 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 3 | HYPE/USD | 70.02 | 96.287 | 95.014 | +5.82% | +0.24% | 1.01x | 1.4 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | STRONG 83/100 | HIGH 62/100 | Watch | WATCH |
| 4 | STRK/USD | 0.07942 | 91.155 | 89.910 | +7.92% | +1.30% | 0.47x | 20.2 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | ETH/USD | 1635.11 | 86.585 | 72.771 | +2.54% | +0.13% | 2.32x | 0.1 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04371 | 75.964 | 59.702 | +1.65% | +0.25% | 8.40x | 2.3 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | DASH/USD | 36.058 | 74.916 | 77.536 | +5.39% | +0.27% | 0.60x | 28.0 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.6412 | 74.566 | 77.073 | +3.61% | +0.49% | 0.50x | 6.4 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | GBP/USD | 1.27584 | 72.046 | 56.175 | +0.46% | +0.17% | 3.86x | 4.2 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XBT/USD | 50933.6 | 70.842 | 68.810 | +1.97% | +0.17% | 1.12x | 0.0 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 11 | VVV/USD | 36.672 | 69.392 | 53.683 | +0.45% | +0.14% | 3.30x | 9.0 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 12 | LTC/USD | 41.35 | 69.231 | 73.323 | +2.96% | -0.27% | 0.72x | 4.8 | 2026-12-31T10:16:20.597802+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 97.104 | 0.10365 | -0.23% | 1.07x |
| 2 | ZEC/USD | 96.679 | 1054.56 | +0.51% | 1.72x |
| 3 | HYPE/USD | 95.014 | 70.02 | +0.24% | 1.01x |
| 4 | STRK/USD | 89.910 | 0.07942 | +1.30% | 0.47x |
| 5 | DASH/USD | 77.536 | 36.058 | +0.27% | 0.60x |
| 6 | NEAR/USD | 77.073 | 2.6412 | +0.49% | 0.50x |
| 7 | LTC/USD | 73.323 | 41.35 | -0.27% | 0.72x |
| 8 | ETH/USD | 72.771 | 1635.11 | +0.13% | 2.32x |
| 9 | XBT/USD | 68.810 | 50933.6 | +0.17% | 1.12x |
| 10 | NIGHT/USD | 59.702 | 0.04371 | +0.25% | 8.40x |
| 11 | GBP/USD | 56.175 | 1.27584 | +0.17% | 3.86x |
| 12 | VVV/USD | 53.683 | 36.672 | +0.14% | 3.30x |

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

- Persisted scans: 6041; predictions: 58512; observations: 3648347.
- Matured sampled outcomes across 1/6/24/48h: 179764; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1240 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52945479616 · **Generation:** 6041 · **Legacy run:** 52945479616
**Main quote time:** 2026-12-31T10:16:29.857294+00:00 · **Legacy report time:** 2026-12-31T10:17:19.007280+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1054.56 | 106.44 | +0.51% | 1.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.10365 | 96.60 | -0.23% | 1.07x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 3 | HYPE/USD ⭐ | 70.02 | 96.29 | +0.24% | 1.01x | STRONG 93/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD | 0.07942 | 91.16 | +1.30% | 0.47x | MODERATE 66/100 | VERY_HIGH 82/100 | Watch |
| 5 | ETH/USD ⭐ | 1635.11 | 86.58 | +0.13% | 2.32x | STRONG 98/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD | 0.04371 | 75.96 | +0.25% | 8.40x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 7 | DASH/USD | 36.058 | 74.92 | +0.27% | 0.60x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 8 | NEAR/USD | 2.6412 | 74.57 | +0.49% | 0.50x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 9 | GBP/USD | 1.27584 | 72.05 | +0.17% | 3.86x | STRONG 81/100 | HIGH 55/100 | Watch |
| 10 | XBT/USD ⭐ | 50933.6 | 70.84 | +0.17% | 1.12x | STRONG 70/100 | HIGH 62/100 | Watch |
| 11 | VVV/USD | 36.672 | 69.39 | +0.14% | 3.30x | STRONG 80/100 | HIGH 55/100 | Watch |
| 12 | LTC/USD | 41.35 | 69.23 | -0.27% | 0.72x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.97 | 95.04 | +0.24% | 1.01x | 17132 | STRONG 93/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD ⭐ | 1053.43 | 94.34 | +0.51% | 1.72x | 48327 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1634.87 | 87.86 | +0.13% | 2.32x | 50643 | STRONG 99/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD ⭐ | 50888.6 | 75.55 | +0.17% | 1.12x | 170208 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, HYPE/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
