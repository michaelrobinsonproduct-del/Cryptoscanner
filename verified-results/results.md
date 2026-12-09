# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T23:34:03.055393+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48430960378
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f7548a74fbc439f32d193be1b1bd06f475aa874d (atomic ledger/results publication)
**Ledger generation:** 3604 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 50383.9 | 96.142 | 99.990 | +6.53% | +0.12% | 0.55x | 0.0 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ETH/USD | 1509.04 | 95.499 | 94.429 | +5.65% | -0.00% | 1.11x | 0.2 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 3 | HYPE/USD | 64 | 89.876 | 98.437 | +7.89% | +0.00% | 0.14x | 3.1 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | VVV/USD | 24.489 | 86.037 | 88.078 | +6.49% | +0.64% | 0.48x | 6.9 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LTC/USD | 35.74 | 82.053 | 69.628 | +2.29% | -0.08% | 2.28x | 2.8 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.81381 | 80.913 | 76.907 | +3.21% | +0.05% | 1.38x | 1.1 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SOL/USD | 62.09 | 76.155 | 82.462 | +4.04% | -0.13% | 0.43x | 1.6 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.07651 | 74.304 | 77.391 | +8.76% | -0.49% | 0.94x | 22.2 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | LINK/USD | 7.54849 | 73.775 | 80.667 | +3.89% | +0.28% | 0.17x | 3.1 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AAVE/USD | 92.29 | 71.014 | 76.608 | +4.27% | +0.34% | 0.27x | 6.5 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XMR/USD | 356.51 | 69.803 | 71.168 | +2.79% | +0.06% | 0.83x | 6.7 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XDG/USD | 0.049368 | 66.582 | 66.955 | +1.74% | +0.19% | 0.87x | 0.4 | 2026-12-09T23:33:56.952678+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50383.9 | +0.12% | 0.55x |
| 2 | HYPE/USD | 98.437 | 64 | +0.00% | 0.14x |
| 3 | ETH/USD | 94.429 | 1509.04 | -0.00% | 1.11x |
| 4 | VVV/USD | 88.078 | 24.489 | +0.64% | 0.48x |
| 5 | SOL/USD | 82.462 | 62.09 | -0.13% | 0.43x |
| 6 | LINK/USD | 80.667 | 7.54849 | +0.28% | 0.17x |
| 7 | TRUST/USD | 77.391 | 0.07651 | -0.49% | 0.94x |
| 8 | XRP/USD | 76.907 | 0.81381 | +0.05% | 1.38x |
| 9 | AAVE/USD | 76.608 | 92.29 | +0.34% | 0.27x |
| 10 | XMR/USD | 71.168 | 356.51 | +0.06% | 0.83x |
| 11 | LTC/USD | 69.628 | 35.74 | -0.08% | 2.28x |
| 12 | XDG/USD | 66.955 | 0.049368 | +0.19% | 0.87x |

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

- Persisted scans: 3604; predictions: 33976; observations: 2183758.
- Matured sampled outcomes across 1/6/24/48h: 95330; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48430960378 · **Generation:** 3604 · **Legacy run:** 48430960378
**Main quote time:** 2026-12-09T23:34:03.055393+00:00 · **Legacy report time:** 2026-12-09T23:34:33.999671+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 50383.9 | 96.14 | +0.12% | 0.55x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 2 | ETH/USD | 1509.04 | 95.50 | -0.00% | 1.11x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 3 | HYPE/USD | 64 | 89.88 | +0.00% | 0.14x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 4 | VVV/USD | 24.489 | 86.04 | +0.64% | 0.48x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 5 | LTC/USD | 35.74 | 82.05 | -0.08% | 2.28x | STRONG 71/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.81381 | 80.91 | +0.05% | 1.38x | STRONG 75/100 | HIGH 55/100 | Watch |
| 7 | SOL/USD | 62.09 | 76.15 | -0.13% | 0.43x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 8 | TRUST/USD | 0.07651 | 74.30 | -0.49% | 0.94x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | LINK/USD | 7.54849 | 73.78 | +0.28% | 0.17x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 10 | AAVE/USD | 92.29 | 71.01 | +0.34% | 0.27x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 11 | XMR/USD | 356.51 | 69.80 | +0.06% | 0.83x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 12 | XDG/USD | 0.049368 | 66.58 | +0.19% | 0.87x | MODERATE 53/100 | HIGH 62/100 | Watch |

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
