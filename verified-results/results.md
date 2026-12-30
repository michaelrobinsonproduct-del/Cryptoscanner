# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T13:34:41.824297+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52760042508
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8c20acfc1452a7a3eac1653845fcb991a6b8093a (atomic ledger/results publication)
**Ledger generation:** 5945 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04301 | 101.096 | 91.575 | +5.39% | +0.51% | 1.70x | 2.3 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 953.29 | 99.930 | 97.587 | +10.23% | -0.17% | 1.32x | 4.8 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.09996 | 91.910 | 94.405 | +11.59% | +0.21% | 0.65x | 9.0 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.4394 | 89.743 | 96.515 | +7.01% | -0.86% | 0.75x | 7.0 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003539 | 87.277 | 90.904 | +8.00% | +0.00% | 0.64x | 8.5 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XPL/USD | 0.0255 | 85.986 | 70.199 | +7.78% | +0.16% | 5.94x | 11.8 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | STRONG 83/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5618 | 77.454 | 62.721 | +2.44% | -0.05% | 6.76x | 1.8 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 48572.5 | 76.456 | 62.999 | +1.14% | -0.07% | 2.38x | 0.0 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 9 | VVV/USD | 36.494 | 76.020 | 68.200 | +2.36% | +0.21% | 1.68x | 6.6 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ENA/USD | 0.1253 | 73.999 | 75.636 | +7.28% | +0.24% | 0.72x | 16.0 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.75378 | 73.421 | 58.818 | +0.55% | -0.08% | 3.37x | 0.1 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.11729 | 72.251 | 74.495 | +3.21% | +0.56% | 0.49x | 6.0 | 2026-12-30T13:34:33.654114+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.587 | 953.29 | -0.17% | 1.32x |
| 2 | NEAR/USD | 96.515 | 2.4394 | -0.86% | 0.75x |
| 3 | CC/USD | 94.405 | 0.09996 | +0.21% | 0.65x |
| 4 | NIGHT/USD | 91.575 | 0.04301 | +0.51% | 1.70x |
| 5 | PENGU/USD | 90.904 | 0.003539 | +0.00% | 0.64x |
| 6 | ENA/USD | 75.636 | 0.1253 | +0.24% | 0.72x |
| 7 | ALGO/USD | 74.495 | 0.11729 | +0.56% | 0.49x |
| 8 | XPL/USD | 70.199 | 0.0255 | +0.16% | 5.94x |
| 9 | VVV/USD | 68.200 | 36.494 | +0.21% | 1.68x |
| 10 | XBT/USD | 62.999 | 48572.5 | -0.07% | 2.38x |
| 11 | SUI/USD | 62.721 | 0.5618 | -0.05% | 6.76x |
| 12 | XRP/USD | 58.818 | 0.75378 | -0.08% | 3.37x |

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

- Persisted scans: 5945; predictions: 57370; observations: 3590262.
- Matured sampled outcomes across 1/6/24/48h: 174954; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52760042508 · **Generation:** 5945 · **Legacy run:** 52760042508
**Main quote time:** 2026-12-30T13:34:41.824297+00:00 · **Legacy report time:** 2026-12-30T13:35:21.503686+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04301 | 101.10 | +0.51% | 1.70x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 953.29 | 99.93 | -0.17% | 1.32x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.09996 | 91.91 | +0.21% | 0.65x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 4 | NEAR/USD | 2.4394 | 89.74 | -0.86% | 0.75x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 5 | PENGU/USD | 0.003539 | 87.28 | +0.00% | 0.64x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | XPL/USD | 0.0255 | 85.99 | +0.16% | 5.94x | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 7 | SUI/USD ⭐ | 0.5618 | 77.45 | -0.05% | 6.76x | STRONG 79/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 48572.5 | 76.46 | -0.07% | 2.38x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 9 | VVV/USD | 36.494 | 76.02 | +0.21% | 1.68x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 10 | ENA/USD | 0.1253 | 74.00 | +0.24% | 0.72x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.75378 | 73.42 | -0.08% | 3.37x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 12 | ALGO/USD | 0.11729 | 72.25 | +0.56% | 0.49x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.11165 | 84.23 | +0.83% | 3.54x | 2914 | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 2 | DOT/USD | 0.5395 | 83.07 | +0.11% | 1.52x | 8449 | STRONG 77/100 | HIGH 60/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5618 | 70.12 | +0.27% | 1.05x | 4135 | STRONG 80/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
