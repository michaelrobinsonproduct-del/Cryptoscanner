# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T19:30:06.985694+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52822930418
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 55734f02a31b19372372ba3ff2dafb48041f50d0 (atomic ledger/results publication)
**Ledger generation:** 5975 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.4673 | 112.000 | 94.320 | +8.24% | +0.54% | 4.90x | 11.4 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | UNI/USD | 4.7035 | 94.169 | 81.660 | +4.22% | -0.50% | 4.18x | 5.7 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.09584 | 91.619 | 99.478 | +6.99% | -0.33% | 0.38x | 1.0 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04213 | 91.105 | 75.271 | +3.23% | +0.17% | 4.30x | 4.7 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 940.74 | 87.493 | 98.033 | +8.78% | -0.46% | 0.17x | 3.9 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.11631 | 77.538 | 66.716 | +2.35% | -0.84% | 3.17x | 9.5 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.003423 | 75.165 | 72.618 | +4.46% | -0.23% | 1.37x | 8.8 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | AAVE/USD | 91.8 | 62.032 | 48.390 | +1.35% | -0.27% | 112.79x | 5.4 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1554.06 | 61.692 | 63.111 | +1.16% | -0.25% | 0.98x | 0.1 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 48249.3 | 56.797 | 58.288 | +0.47% | -0.07% | 0.88x | 0.0 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4268 | 42.543 | 46.757 | +1.86% | -0.26% | 0.71x | 4.2 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.811e-06 | 40.575 | 44.084 | +1.14% | -0.05% | 0.68x | 5.2 | 2026-12-30T19:29:57.657352+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.478 | 0.09584 | -0.33% | 0.38x |
| 2 | ZEC/USD | 98.033 | 940.74 | -0.46% | 0.17x |
| 3 | NEAR/USD | 94.320 | 2.4673 | +0.54% | 4.90x |
| 4 | UNI/USD | 81.660 | 4.7035 | -0.50% | 4.18x |
| 5 | NIGHT/USD | 75.271 | 0.04213 | +0.17% | 4.30x |
| 6 | PENGU/USD | 72.618 | 0.003423 | -0.23% | 1.37x |
| 7 | ALGO/USD | 66.716 | 0.11631 | -0.84% | 3.17x |
| 8 | ETH/USD | 63.111 | 1554.06 | -0.25% | 0.98x |
| 9 | XBT/USD | 58.288 | 48249.3 | -0.07% | 0.88x |
| 10 | AAVE/USD | 48.390 | 91.8 | -0.27% | 112.79x |
| 11 | PEARL/USD | 46.757 | 1.4268 | -0.26% | 0.71x |
| 12 | PEPE/USD | 44.084 | 3.811e-06 | -0.05% | 0.68x |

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

- Persisted scans: 5975; predictions: 57730; observations: 3608394.
- Matured sampled outcomes across 1/6/24/48h: 176306; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1174 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52822930418 · **Generation:** 5975 · **Legacy run:** 52822930418
**Main quote time:** 2026-12-30T19:30:06.985694+00:00 · **Legacy report time:** 2026-12-30T19:30:43.985061+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.4673 | 112.00 | +0.54% | 4.90x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | UNI/USD | 4.7035 | 94.17 | -0.50% | 4.18x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.09584 | 91.62 | -0.33% | 0.38x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 4 | NIGHT/USD | 0.04213 | 91.10 | +0.17% | 4.30x | STRONG 91/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 940.74 | 87.49 | -0.46% | 0.17x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | ALGO/USD | 0.11631 | 77.54 | -0.84% | 3.17x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 7 | PENGU/USD | 0.003423 | 75.16 | -0.23% | 1.37x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | AAVE/USD | 91.8 | 62.03 | -0.27% | 112.79x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1554.06 | 61.69 | -0.25% | 0.98x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 48249.3 | 56.80 | -0.07% | 0.88x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | PEARL/USD | 1.4268 | 42.54 | -0.26% | 0.71x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | PEPE/USD | 3.811e-06 | 40.57 | -0.05% | 0.68x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DASH/USD | 32.808 | 96.95 | +0.20% | 13.40x | 7050 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.4669 | 95.21 | +0.74% | 5.97x | 27163 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
