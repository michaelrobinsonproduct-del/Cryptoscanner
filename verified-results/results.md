# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T17:10:01.039563+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47158168128
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5f983b6e150af1866b37006e9b158650132aff00 (atomic ledger/results publication)
**Ledger generation:** 2887 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.4087 | 86.371 | 96.919 | +8.51% | -0.88% | 0.38x | 6.2 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05056 | 84.897 | 93.585 | +6.04% | -1.36% | 0.81x | 4.0 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 3 | TRUMP/USD | 0.8421 | 81.546 | 83.468 | +8.57% | +0.54% | 0.54x | 4.7 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XAUT/USD | 3722.3 | 73.286 | 58.474 | +2.48% | -0.04% | 2.68x | 0.3 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SHX/USD | 0.003403 | 68.694 | 70.435 | +6.34% | -0.23% | 0.94x | 11.8 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | PAXG/USD | 3723.52 | 67.757 | 72.557 | +2.59% | -0.04% | 0.54x | 1.2 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | BAT/USD | 0.0735 | 61.872 | 49.785 | +3.77% | -0.58% | 5.98x | 17.7 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | INJ/USD | 6.192 | 56.594 | 69.319 | +2.79% | -0.90% | 0.18x | 6.4 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PEARL/USD | 1.511 | 55.252 | 60.999 | +3.25% | -0.89% | 0.87x | 16.6 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | HYPE/USD | 65.29 | 53.859 | 64.697 | +1.71% | -0.67% | 0.25x | 4.6 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | HBAR/USD | 0.0509 | 49.270 | 56.793 | +1.84% | -0.84% | 0.67x | 3.9 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | RIVER/USD | 0.8866 | 47.360 | 47.491 | +2.71% | +1.02% | 0.48x | 15.8 | 2026-12-03T17:09:52.172202+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 96.919 | 3.4087 | -0.88% | 0.38x |
| 2 | NIGHT/USD | 93.585 | 0.05056 | -1.36% | 0.81x |
| 3 | TRUMP/USD | 83.468 | 0.8421 | +0.54% | 0.54x |
| 4 | PAXG/USD | 72.557 | 3723.52 | -0.04% | 0.54x |
| 5 | SHX/USD | 70.435 | 0.003403 | -0.23% | 0.94x |
| 6 | INJ/USD | 69.319 | 6.192 | -0.90% | 0.18x |
| 7 | HYPE/USD | 64.697 | 65.29 | -0.67% | 0.25x |
| 8 | PEARL/USD | 60.999 | 1.511 | -0.89% | 0.87x |
| 9 | XAUT/USD | 58.474 | 3722.3 | -0.04% | 2.68x |
| 10 | HBAR/USD | 56.793 | 0.0509 | -0.84% | 0.67x |
| 11 | BAT/USD | 49.785 | 0.0735 | -0.58% | 5.98x |
| 12 | RIVER/USD | 47.491 | 0.8866 | +1.02% | 0.48x |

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

- Persisted scans: 2887; predictions: 26347; observations: 1751144.
- Matured sampled outcomes across 1/6/24/48h: 73001; gap abstentions: 27795. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47158168128 · **Generation:** 2887 · **Legacy run:** 47158168128
**Main quote time:** 2026-12-03T17:10:01.039563+00:00 · **Legacy report time:** 2026-12-03T17:10:59.307494+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.4087 | 86.37 | -0.88% | 0.38x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 2 | NIGHT/USD | 0.05056 | 84.90 | -1.36% | 0.81x | MODERATE 47/100 | VERY_HIGH 72/100 | Do nothing |
| 3 | TRUMP/USD | 0.8421 | 81.55 | +0.54% | 0.54x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 4 | XAUT/USD | 3722.3 | 73.29 | -0.04% | 2.68x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | SHX/USD | 0.003403 | 68.69 | -0.23% | 0.94x | WEAK 34/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | PAXG/USD | 3723.52 | 67.76 | -0.04% | 0.54x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | BAT/USD | 0.0735 | 61.87 | -0.58% | 5.98x | MODERATE 56/100 | VERY_HIGH 72/100 | Watch |
| 8 | INJ/USD | 6.192 | 56.59 | -0.90% | 0.18x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PEARL/USD | 1.511 | 55.25 | -0.89% | 0.87x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | HYPE/USD | 65.29 | 53.86 | -0.67% | 0.25x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | HBAR/USD | 0.0509 | 49.27 | -0.84% | 0.67x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | RIVER/USD | 0.8866 | 47.36 | +1.02% | 0.48x | MODERATE 49/100 | VERY_HIGH 81/100 | Watch |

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
