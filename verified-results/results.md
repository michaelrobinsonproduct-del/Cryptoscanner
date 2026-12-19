# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T05:27:22.651931+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50448196102
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a1565a5fbcf2122b5035e7981a1b125335c68383 (atomic ledger/results publication)
**Ledger generation:** 4651 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 172.3031 | 101.038 | 85.915 | +4.92% | +0.02% | 3.28x | 7.0 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.4461 | 88.446 | 80.138 | +3.91% | +0.66% | 1.50x | 4.5 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.6107 | 83.562 | 78.004 | +3.40% | +0.48% | 1.32x | 1.6 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79115 | 82.588 | 74.117 | +2.74% | +0.11% | 1.79x | 0.1 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1553.5 | 80.217 | 72.946 | +2.57% | -0.07% | 1.76x | 0.1 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0493402 | 79.980 | 67.516 | +3.03% | +0.15% | 2.17x | 0.9 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 7 | WLD/USD | 0.2608 | 78.782 | 76.888 | +11.17% | +0.96% | 0.71x | 11.5 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | LTC/USD | 42.92 | 76.894 | 72.934 | +2.73% | +0.44% | 1.17x | 2.3 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XBT/USD | 46907.6 | 74.017 | 73.485 | +2.64% | +0.15% | 0.98x | 0.0 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PEPE/USD | 4.103e-06 | 73.479 | 74.365 | +3.64% | +0.71% | 0.56x | 4.9 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 59.88 | 73.383 | 80.738 | +3.80% | +0.39% | 0.07x | 1.7 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.03748 | 72.358 | 77.191 | +4.46% | +0.46% | 0.29x | 5.3 | 2026-12-19T05:27:16.537770+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 85.915 | 172.3031 | +0.02% | 3.28x |
| 2 | SOL/USD | 80.738 | 59.88 | +0.39% | 0.07x |
| 3 | NEAR/USD | 80.138 | 2.4461 | +0.66% | 1.50x |
| 4 | SUI/USD | 78.004 | 0.6107 | +0.48% | 1.32x |
| 5 | NIGHT/USD | 77.191 | 0.03748 | +0.46% | 0.29x |
| 6 | WLD/USD | 76.888 | 0.2608 | +0.96% | 0.71x |
| 7 | PEPE/USD | 74.365 | 4.103e-06 | +0.71% | 0.56x |
| 8 | XRP/USD | 74.117 | 0.79115 | +0.11% | 1.79x |
| 9 | XBT/USD | 73.485 | 46907.6 | +0.15% | 0.98x |
| 10 | ETH/USD | 72.946 | 1553.5 | -0.07% | 1.76x |
| 11 | LTC/USD | 72.934 | 42.92 | +0.44% | 1.17x |
| 12 | XDG/USD | 67.516 | 0.0493402 | +0.15% | 2.17x |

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

- Persisted scans: 4651; predictions: 45676; observations: 2810641.
- Matured sampled outcomes across 1/6/24/48h: 135334; gap abstentions: 43497. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50448196102 · **Generation:** 4651 · **Legacy run:** 50448196102
**Main quote time:** 2026-12-19T05:27:22.651931+00:00 · **Legacy report time:** 2026-12-19T05:27:59.507974+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 172.3031 | 101.04 | +0.02% | 3.28x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.4461 | 88.45 | +0.66% | 1.50x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.6107 | 83.56 | +0.48% | 1.32x | STRONG 97/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.79115 | 82.59 | +0.11% | 1.79x | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1553.5 | 80.22 | -0.07% | 1.76x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0493402 | 79.98 | +0.15% | 2.17x | STRONG 95/100 | HIGH 55/100 | Watch |
| 7 | WLD/USD | 0.2608 | 78.78 | +0.96% | 0.71x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 8 | LTC/USD ⭐ | 42.92 | 76.89 | +0.44% | 1.17x | STRONG 83/100 | HIGH 62/100 | Watch |
| 9 | XBT/USD | 46907.6 | 74.02 | +0.15% | 0.98x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 10 | PEPE/USD | 4.103e-06 | 73.48 | +0.71% | 0.56x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 59.88 | 73.38 | +0.39% | 0.07x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 12 | NIGHT/USD | 0.03748 | 72.36 | +0.46% | 0.29x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.446 | 92.25 | +0.66% | 1.50x | 15118 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.6103 | 91.45 | +0.48% | 1.32x | 6858 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.79108 | 88.02 | +0.11% | 1.79x | 44441 | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0493161 | 86.60 | +0.15% | 2.17x | 8023 | STRONG 98/100 | HIGH 55/100 | Watch |
| 5 | INJ/USD | 5.064 | 85.93 | +0.12% | 3.22x | 4117 | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | LTC/USD ⭐ | 42.92 | 82.11 | +0.44% | 1.17x | 16374 | STRONG 86/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, SUI/USD, XRP/USD, XDG/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
