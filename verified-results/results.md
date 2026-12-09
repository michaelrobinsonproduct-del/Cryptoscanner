# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T10:58:51.079026+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48285943127
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3e3639d1b16565b59b8651df6a8fb60e529315c5 (atomic ledger/results publication)
**Ledger generation:** 3535 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SYRUP/USD | 0.08073 | 81.328 | 67.471 | +7.67% | +0.27% | 2.25x | 18.6 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | STRONG 91/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 61.22 | 74.060 | 76.604 | +3.20% | +0.51% | 0.49x | 1.6 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.08675 | 70.384 | 72.157 | +9.51% | +0.60% | 0.52x | 18.3 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | ANTS/USD | 0.3312 | 66.772 | 75.162 | +9.89% | -0.78% | 0.55x | 9.1 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | XBT/USD | 48564.9 | 65.742 | 73.803 | +2.69% | -0.35% | 0.37x | 0.0 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XMR/USD | 354.88 | 58.375 | 65.321 | +2.32% | +0.05% | 0.28x | 11.9 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | LTC/USD | 35.46 | 57.413 | 64.007 | +1.49% | -0.17% | 0.43x | 2.8 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | APE/USD | 0.04202 | 57.142 | 59.208 | +4.35% | -0.78% | 1.18x | 7.1 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | XRP/USD | 0.80086 | 57.048 | 65.901 | +1.57% | -0.06% | 0.14x | 0.1 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SOL/USD | 60.54 | 56.236 | 64.261 | +1.44% | -0.02% | 0.21x | 1.7 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1447 | 55.215 | 64.091 | +1.30% | -0.13% | 0.18x | 0.1 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SENT/USD | 0.024302 | 52.769 | 48.917 | +2.89% | +0.00% | 1.39x | 4.1 | 2026-12-09T10:58:44.526102+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 76.604 | 61.22 | +0.51% | 0.49x |
| 2 | ANTS/USD | 75.162 | 0.3312 | -0.78% | 0.55x |
| 3 | XBT/USD | 73.803 | 48564.9 | -0.35% | 0.37x |
| 4 | USELESS/USD | 72.157 | 0.08675 | +0.60% | 0.52x |
| 5 | SYRUP/USD | 67.471 | 0.08073 | +0.27% | 2.25x |
| 6 | XRP/USD | 65.901 | 0.80086 | -0.06% | 0.14x |
| 7 | XMR/USD | 65.321 | 354.88 | +0.05% | 0.28x |
| 8 | SOL/USD | 64.261 | 60.54 | -0.02% | 0.21x |
| 9 | ETH/USD | 64.091 | 1447 | -0.13% | 0.18x |
| 10 | LTC/USD | 64.007 | 35.46 | -0.17% | 0.43x |
| 11 | APE/USD | 59.208 | 0.04202 | -0.78% | 1.18x |
| 12 | SENT/USD | 48.917 | 0.024302 | +0.00% | 1.39x |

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

- Persisted scans: 3535; predictions: 33148; observations: 2142539.
- Matured sampled outcomes across 1/6/24/48h: 93378; gap abstentions: 35881. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48285943127 · **Generation:** 3535 · **Legacy run:** 48285943127
**Main quote time:** 2026-12-09T10:58:51.079026+00:00 · **Legacy report time:** 2026-12-09T10:59:19.930796+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.08073 | 81.33 | +0.27% | 2.25x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | HYPE/USD | 61.22 | 74.06 | +0.51% | 0.49x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 3 | USELESS/USD | 0.08675 | 70.38 | +0.60% | 0.52x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 4 | ANTS/USD | 0.3312 | 66.77 | -0.78% | 0.55x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 5 | XBT/USD | 48564.9 | 65.74 | -0.35% | 0.37x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 6 | XMR/USD | 354.88 | 58.38 | +0.05% | 0.28x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 7 | LTC/USD | 35.46 | 57.41 | -0.17% | 0.43x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | APE/USD | 0.04202 | 57.14 | -0.78% | 1.18x | WEAK 39/100 | VERY_HIGH 73/100 | Watch |
| 9 | XRP/USD | 0.80086 | 57.05 | -0.06% | 0.14x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SOL/USD | 60.54 | 56.24 | -0.02% | 0.21x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ETH/USD | 1447 | 55.22 | -0.13% | 0.18x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SENT/USD | 0.024302 | 52.77 | +0.00% | 1.39x | MODERATE 61/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SYRUP/USD ⭐ | 0.08049 | 72.37 | +0.27% | 2.25x | 2098 | STRONG 96/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
