# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T15:46:58.677884+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52131635053
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ae2b1bdc3fe79e3eb1d6eaf9643095ea6f66d97b (atomic ledger/results publication)
**Ledger generation:** 5584 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.67 | 78.185 | 62.937 | +1.25% | +0.05% | 7.88x | 1.6 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XMR/USD | 391.77 | 71.382 | 57.487 | +0.68% | +0.22% | 2.28x | 4.6 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 49871.4 | 64.642 | 63.130 | +1.16% | -0.13% | 1.21x | 0.0 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | LTC/USD | 42.68 | 64.622 | 51.792 | +1.19% | -0.05% | 2.31x | 4.7 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 809.15 | 64.222 | 58.255 | +0.69% | -0.17% | 1.68x | 3.1 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 6 | UNI/USD | 4.6242 | 59.240 | 52.414 | +1.76% | +0.36% | 1.50x | 9.3 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.71391 | 58.644 | 59.861 | +3.60% | +0.00% | 0.88x | 17.0 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.003232 | 57.802 | 52.184 | +3.29% | +0.47% | 1.33x | 9.3 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ETH/USD | 1594.89 | 55.977 | 62.407 | +1.06% | -0.12% | 0.41x | 0.1 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | NIGHT/USD | 0.03913 | 40.399 | 51.303 | +2.06% | -0.51% | 0.16x | 7.7 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BNB/USD | 469.39 | 39.713 | 35.547 | +0.60% | -0.09% | 1.46x | 2.3 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | WEAK 40/100 | HIGH 66/100 | Watch | WATCH |
| 12 | SHIB/USD | 3.201e-06 | 38.222 | 37.188 | +1.01% | +0.13% | 1.04x | 3.1 | 2026-12-27T15:46:50.906560+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 63.130 | 49871.4 | -0.13% | 1.21x |
| 2 | SOL/USD | 62.937 | 60.67 | +0.05% | 7.88x |
| 3 | ETH/USD | 62.407 | 1594.89 | -0.12% | 0.41x |
| 4 | DGAI/USD | 59.861 | 0.71391 | +0.00% | 0.88x |
| 5 | ZEC/USD | 58.255 | 809.15 | -0.17% | 1.68x |
| 6 | XMR/USD | 57.487 | 391.77 | +0.22% | 2.28x |
| 7 | UNI/USD | 52.414 | 4.6242 | +0.36% | 1.50x |
| 8 | PUMP/USD | 52.184 | 0.003232 | +0.47% | 1.33x |
| 9 | LTC/USD | 51.792 | 42.68 | -0.05% | 2.31x |
| 10 | NIGHT/USD | 51.303 | 0.03913 | -0.51% | 0.16x |
| 11 | SHIB/USD | 37.188 | 3.201e-06 | +0.13% | 1.04x |
| 12 | BNB/USD | 35.547 | 469.39 | -0.09% | 1.46x |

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

- Persisted scans: 5584; predictions: 53880; observations: 3372031.
- Matured sampled outcomes across 1/6/24/48h: 163412; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52131635053 · **Generation:** 5584 · **Legacy run:** 52131635053
**Main quote time:** 2026-12-27T15:46:58.677884+00:00 · **Legacy report time:** 2026-12-27T15:47:30.565408+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 60.67 | 78.18 | +0.05% | 7.88x | STRONG 84/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 391.77 | 71.38 | +0.22% | 2.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD | 49871.4 | 64.64 | -0.13% | 1.21x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | LTC/USD | 42.68 | 64.62 | -0.05% | 2.31x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | ZEC/USD | 809.15 | 64.22 | -0.17% | 1.68x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 6 | UNI/USD ⭐ | 4.6242 | 59.24 | +0.36% | 1.50x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 7 | DGAI/USD | 0.71391 | 58.64 | +0.00% | 0.88x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | PUMP/USD ⭐ | 0.003232 | 57.80 | +0.47% | 1.33x | STRONG 84/100 | HIGH 60/100 | Watch |
| 9 | ETH/USD | 1594.89 | 55.98 | -0.12% | 0.41x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | NIGHT/USD | 0.03913 | 40.40 | -0.51% | 0.16x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BNB/USD | 469.39 | 39.71 | -0.09% | 1.46x | WEAK 40/100 | HIGH 66/100 | Watch |
| 12 | SHIB/USD | 3.201e-06 | 38.22 | +0.13% | 1.04x | WEAK 44/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD ⭐ | 0.003232 | 64.71 | +0.47% | 1.33x | 2426 | STRONG 87/100 | HIGH 60/100 | Watch |
| 2 | UNI/USD ⭐ | 4.6242 | 59.74 | +0.36% | 1.50x | 6442 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 391.8 | 54.84 | +0.22% | 2.28x | 9554 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, UNI/USD, PUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
