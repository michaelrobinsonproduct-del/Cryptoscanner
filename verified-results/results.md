# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T09:13:31.342701+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50262604790
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a9cffd8fa769465c995a1779aebdf079559b36a3 (atomic ledger/results publication)
**Ledger generation:** 4575 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10544 | 89.011 | 74.866 | +3.31% | -0.17% | 3.39x | 6.6 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MON/USD | 0.00851 | 88.598 | 90.699 | +6.78% | -0.58% | 1.08x | 11.8 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | LINK/USD | 7.54617 | 77.315 | 62.419 | +1.30% | -0.02% | 3.59x | 2.9 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.771e-06 | 62.929 | 48.859 | +0.56% | -0.11% | 2.46x | 5.3 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.26 | 61.815 | 62.608 | +1.20% | -0.11% | 0.98x | 1.6 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 6 | VVV/USD | 26.572 | 56.035 | 55.901 | +1.86% | +0.34% | 0.84x | 8.3 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ICNT/USD | 0.4984 | 54.727 | 72.603 | +10.24% | -2.67% | 0.55x | 10.0 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | WEAK 27/100 | EXTREME 91/100 | Do nothing | WATCH |
| 8 | NEAR/USD | 2.2383 | 54.468 | 56.775 | +0.38% | -0.24% | 0.89x | 1.8 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | CC/USD | 0.07436 | 52.771 | 49.962 | +1.60% | +0.01% | 1.27x | 1.3 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | MODERATE 51/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XMR/USD | 359.7 | 47.990 | 52.300 | +0.55% | -0.63% | 0.88x | 13.1 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0457902 | 46.532 | 55.169 | +0.36% | -0.22% | 0.25x | 0.6 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.28054 | 44.389 | 46.449 | +0.84% | +0.04% | 0.77x | 0.8 | 2026-12-18T09:13:24.428986+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 90.699 | 0.00851 | -0.58% | 1.08x |
| 2 | ALGO/USD | 74.866 | 0.10544 | -0.17% | 3.39x |
| 3 | ICNT/USD | 72.603 | 0.4984 | -2.67% | 0.55x |
| 4 | HYPE/USD | 62.608 | 63.26 | -0.11% | 0.98x |
| 5 | LINK/USD | 62.419 | 7.54617 | -0.02% | 3.59x |
| 6 | NEAR/USD | 56.775 | 2.2383 | -0.24% | 0.89x |
| 7 | VVV/USD | 55.901 | 26.572 | +0.34% | 0.84x |
| 8 | XDG/USD | 55.169 | 0.0457902 | -0.22% | 0.25x |
| 9 | XMR/USD | 52.300 | 359.7 | -0.63% | 0.88x |
| 10 | CC/USD | 49.962 | 0.07436 | +0.01% | 1.27x |
| 11 | PEPE/USD | 48.859 | 3.771e-06 | -0.11% | 2.46x |
| 12 | TRX/USD | 46.449 | 0.28054 | +0.04% | 0.77x |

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

- Persisted scans: 4575; predictions: 44769; observations: 2764924.
- Matured sampled outcomes across 1/6/24/48h: 133856; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50262604790 · **Generation:** 4575 · **Legacy run:** 50262604790
**Main quote time:** 2026-12-18T09:13:31.342701+00:00 · **Legacy report time:** 2026-12-18T09:14:09.668712+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10544 | 89.01 | -0.17% | 3.39x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | MON/USD | 0.00851 | 88.60 | -0.58% | 1.08x | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 3 | LINK/USD | 7.54617 | 77.31 | -0.02% | 3.59x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD | 3.771e-06 | 62.93 | -0.11% | 2.46x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 63.26 | 61.81 | -0.11% | 0.98x | WEAK 36/100 | HIGH 68/100 | Watch |
| 6 | VVV/USD | 26.572 | 56.04 | +0.34% | 0.84x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 7 | ICNT/USD | 0.4984 | 54.73 | -2.67% | 0.55x | WEAK 27/100 | EXTREME 91/100 | Do nothing |
| 8 | NEAR/USD | 2.2383 | 54.47 | -0.24% | 0.89x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 9 | CC/USD | 0.07436 | 52.77 | +0.01% | 1.27x | MODERATE 51/100 | HIGH 55/100 | Watch |
| 10 | XMR/USD | 359.7 | 47.99 | -0.63% | 0.88x | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | XDG/USD | 0.0457902 | 46.53 | -0.22% | 0.25x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.28054 | 44.39 | +0.04% | 0.77x | WEAK 42/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.0005953 | 79.81 | +1.23% | 2.15x | 6557 | STRONG 80/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
