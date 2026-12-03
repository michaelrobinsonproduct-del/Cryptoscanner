# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T19:01:11.450829+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47179086985
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** cc96e100de8611f418cbcc8775f641a68ddc7b96 (atomic ledger/results publication)
**Ledger generation:** 2898 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3907 | 107.393 | 97.492 | +7.93% | -0.32% | 2.15x | 5.0 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PAXG/USD | 3736.52 | 90.516 | 75.106 | +2.95% | +0.08% | 6.27x | 1.1 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.05016 | 89.016 | 88.740 | +5.20% | -0.02% | 1.04x | 2.0 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8249 | 79.200 | 82.371 | +6.36% | +0.38% | 0.49x | 6.1 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XAUT/USD | 3735.5 | 68.870 | 63.624 | +2.85% | +0.02% | 1.52x | 0.5 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 6 | CT/USD | 0.1396 | 67.763 | 47.694 | +3.79% | +1.01% | 3.73x | 21.5 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | INJ/USD | 6.162 | 63.473 | 68.585 | +2.29% | +0.16% | 0.41x | 4.9 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRIA/USD | 0.00256 | 57.568 | 56.111 | +6.40% | +0.87% | 0.71x | 39.1 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | WEAK 44/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | HYPE/USD | 64.77 | 53.685 | 59.782 | +0.90% | -0.63% | 0.70x | 3.1 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.05012 | 45.842 | 47.621 | +0.28% | +0.40% | 0.62x | 4.0 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | MORPHO/USD | 1.59953 | 44.807 | 52.299 | +3.60% | -0.11% | 0.31x | 18.2 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | WEAK 22/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | XPL/USD | 0.04644 | 41.150 | 46.812 | +2.18% | +0.32% | 0.27x | 4.3 | 2026-12-03T19:01:02.551527+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.492 | 3.3907 | -0.32% | 2.15x |
| 2 | NIGHT/USD | 88.740 | 0.05016 | -0.02% | 1.04x |
| 3 | TRUMP/USD | 82.371 | 0.8249 | +0.38% | 0.49x |
| 4 | PAXG/USD | 75.106 | 3736.52 | +0.08% | 6.27x |
| 5 | INJ/USD | 68.585 | 6.162 | +0.16% | 0.41x |
| 6 | XAUT/USD | 63.624 | 3735.5 | +0.02% | 1.52x |
| 7 | HYPE/USD | 59.782 | 64.77 | -0.63% | 0.70x |
| 8 | TRIA/USD | 56.111 | 0.00256 | +0.87% | 0.71x |
| 9 | MORPHO/USD | 52.299 | 1.59953 | -0.11% | 0.31x |
| 10 | CT/USD | 47.694 | 0.1396 | +1.01% | 3.73x |
| 11 | HBAR/USD | 47.621 | 0.05012 | +0.40% | 0.62x |
| 12 | XPL/USD | 46.812 | 0.04644 | +0.32% | 0.27x |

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

- Persisted scans: 2898; predictions: 26475; observations: 1757843.
- Matured sampled outcomes across 1/6/24/48h: 73167; gap abstentions: 28059. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 47179086985 · **Generation:** 2898 · **Legacy run:** 47179086985
**Main quote time:** 2026-12-03T19:01:11.450829+00:00 · **Legacy report time:** 2026-12-03T19:02:09.692677+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.3907 | 107.39 | -0.32% | 2.15x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | PAXG/USD ⭐ | 3736.52 | 90.52 | +0.08% | 6.27x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD | 0.05016 | 89.02 | -0.02% | 1.04x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 4 | TRUMP/USD | 0.8249 | 79.20 | +0.38% | 0.49x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 5 | XAUT/USD | 3735.5 | 68.87 | +0.02% | 1.52x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 6 | CT/USD ⭐ | 0.1396 | 67.76 | +1.01% | 3.73x | STRONG 89/100 | VERY_HIGH 72/100 | Watch |
| 7 | INJ/USD | 6.162 | 63.47 | +0.16% | 0.41x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRIA/USD | 0.00256 | 57.57 | +0.87% | 0.71x | WEAK 44/100 | EXTREME 94/100 | Do nothing |
| 9 | HYPE/USD | 64.77 | 53.69 | -0.63% | 0.70x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | HBAR/USD | 0.05012 | 45.84 | +0.40% | 0.62x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | MORPHO/USD | 1.59953 | 44.81 | -0.11% | 0.31x | WEAK 22/100 | EXTREME 87/100 | Do nothing |
| 12 | XPL/USD | 0.04644 | 41.15 | +0.32% | 0.27x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3735 | 91.85 | +0.08% | 6.27x | 6945 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CT/USD ⭐ | 0.1397 | 80.59 | +1.01% | 3.73x | 3107 | STRONG 95/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PAXG/USD, CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
