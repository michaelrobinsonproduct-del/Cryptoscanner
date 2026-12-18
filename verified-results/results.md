# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T13:01:40.720002+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50299502453
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a4ca92a207c47b7d676c44c986ff80b2350e2f83 (atomic ledger/results publication)
**Ledger generation:** 4588 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.54936 | 74.100 | 60.101 | +1.34% | -0.20% | 3.51x | 3.4 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002621 | 73.469 | 61.127 | +4.01% | -0.53% | 3.66x | 11.5 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2528 | 73.191 | 60.223 | +1.03% | -0.41% | 4.70x | 4.0 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 64.43 | 69.588 | 74.172 | +3.07% | +0.23% | 0.43x | 4.7 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0457932 | 62.632 | 53.846 | +0.37% | -0.23% | 1.99x | 2.4 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10413 | 61.651 | 64.409 | +2.03% | +0.30% | 0.58x | 9.6 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 4.1941 | 61.005 | 62.052 | +5.68% | +0.53% | 0.63x | 24.0 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07578 | 59.632 | 63.229 | +3.54% | +0.32% | 0.48x | 2.6 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.280857 | 55.197 | 47.606 | +0.95% | -0.08% | 1.80x | 0.0 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 10 | WLD/USD | 0.2223 | 50.718 | 42.361 | +0.45% | +0.00% | 1.84x | 9.0 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5612 | 48.980 | 57.233 | +0.57% | -0.25% | 0.30x | 3.6 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | VVV/USD | 26.57 | 47.252 | 55.356 | +1.86% | +0.01% | 0.18x | 8.7 | 2026-12-18T13:01:31.985980+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 74.172 | 64.43 | +0.23% | 0.43x |
| 2 | ALGO/USD | 64.409 | 0.10413 | +0.30% | 0.58x |
| 3 | CC/USD | 63.229 | 0.07578 | +0.32% | 0.48x |
| 4 | PIEVERSE/USD | 62.052 | 4.1941 | +0.53% | 0.63x |
| 5 | PUMP/USD | 61.127 | 0.002621 | -0.53% | 3.66x |
| 6 | NEAR/USD | 60.223 | 2.2528 | -0.41% | 4.70x |
| 7 | LINK/USD | 60.101 | 7.54936 | -0.20% | 3.51x |
| 8 | SUI/USD | 57.233 | 0.5612 | -0.25% | 0.30x |
| 9 | VVV/USD | 55.356 | 26.57 | +0.01% | 0.18x |
| 10 | XDG/USD | 53.846 | 0.0457932 | -0.23% | 1.99x |
| 11 | TRX/USD | 47.606 | 0.280857 | -0.08% | 1.80x |
| 12 | WLD/USD | 42.361 | 0.2223 | +0.00% | 1.84x |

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

- Persisted scans: 4588; predictions: 44925; observations: 2772723.
- Matured sampled outcomes across 1/6/24/48h: 134501; gap abstentions: 41159. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50299502453 · **Generation:** 4588 · **Legacy run:** 50299502453
**Main quote time:** 2026-12-18T13:01:40.720002+00:00 · **Legacy report time:** 2026-12-18T13:02:13.282099+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD | 7.54936 | 74.10 | -0.20% | 3.51x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | PUMP/USD | 0.002621 | 73.47 | -0.53% | 3.66x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 3 | NEAR/USD | 2.2528 | 73.19 | -0.41% | 4.70x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 64.43 | 69.59 | +0.23% | 0.43x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 5 | XDG/USD | 0.0457932 | 62.63 | -0.23% | 1.99x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 6 | ALGO/USD | 0.10413 | 61.65 | +0.30% | 0.58x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | PIEVERSE/USD | 4.1941 | 61.00 | +0.53% | 0.63x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 8 | CC/USD | 0.07578 | 59.63 | +0.32% | 0.48x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD | 0.280857 | 55.20 | -0.08% | 1.80x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 10 | WLD/USD | 0.2223 | 50.72 | +0.00% | 1.84x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 11 | SUI/USD | 0.5612 | 48.98 | -0.25% | 0.30x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | VVV/USD | 26.57 | 47.25 | +0.01% | 0.18x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.0081 | 56.82 | +0.50% | 1.28x | 11229 | MODERATE 53/100 | HIGH 67/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
