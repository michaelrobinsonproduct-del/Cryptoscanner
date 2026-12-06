# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T13:36:42.566287+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47655773904
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 36db3dd2f88fbb649f40d70c5549f4549c9281c6 (atomic ledger/results publication)
**Ledger generation:** 3251 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.56 | 92.847 | 99.175 | +7.09% | -0.26% | 0.50x | 1.7 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | INJ/USD | 5.386 | 92.421 | 96.287 | +10.39% | -0.17% | 0.70x | 7.4 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XBT/USD | 46197.3 | 90.949 | 97.217 | +7.37% | +0.10% | 0.32x | 5.6 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | UNI/USD | 3.9812 | 90.628 | 91.394 | +6.31% | -0.14% | 0.99x | 15.6 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | ETH/USD | 1417.27 | 90.265 | 96.965 | +6.73% | +0.01% | 0.33x | 6.1 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | HYPE/USD | 62.66 | 89.999 | 97.605 | +6.69% | +0.00% | 0.24x | 4.8 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | AAVE/USD | 82.66 | 87.702 | 87.576 | +8.38% | -0.19% | 1.11x | 4.8 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0479793 | 87.012 | 95.254 | +7.84% | -0.10% | 0.23x | 9.5 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | TAO/USD | 153.4819 | 84.622 | 94.072 | +6.49% | -0.05% | 0.08x | 11.9 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | BCH/USD | 175.45 | 82.829 | 85.498 | +11.14% | +0.81% | 0.33x | 10.3 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5907 | 81.449 | 89.522 | +5.29% | +0.05% | 0.17x | 5.1 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | STRK/USD | 0.06778 | 75.004 | 87.447 | +6.69% | -2.08% | 0.80x | 25.1 | 2026-12-06T13:36:36.611687+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 84/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 99.175 | 60.56 | -0.26% | 0.50x |
| 2 | HYPE/USD | 97.605 | 62.66 | +0.00% | 0.24x |
| 3 | XBT/USD | 97.217 | 46197.3 | +0.10% | 0.32x |
| 4 | ETH/USD | 96.965 | 1417.27 | +0.01% | 0.33x |
| 5 | INJ/USD | 96.287 | 5.386 | -0.17% | 0.70x |
| 6 | XDG/USD | 95.254 | 0.0479793 | -0.10% | 0.23x |
| 7 | TAO/USD | 94.072 | 153.4819 | -0.05% | 0.08x |
| 8 | UNI/USD | 91.394 | 3.9812 | -0.14% | 0.99x |
| 9 | SUI/USD | 89.522 | 0.5907 | +0.05% | 0.17x |
| 10 | AAVE/USD | 87.576 | 82.66 | -0.19% | 1.11x |
| 11 | STRK/USD | 87.447 | 0.06778 | -2.08% | 0.80x |
| 12 | BCH/USD | 85.498 | 175.45 | +0.81% | 0.33x |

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

- Persisted scans: 3251; predictions: 29973; observations: 1971703.
- Matured sampled outcomes across 1/6/24/48h: 84073; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 530 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47655773904 · **Generation:** 3251 · **Legacy run:** 47655773904
**Main quote time:** 2026-12-06T13:36:42.566287+00:00 · **Legacy report time:** 2026-12-06T13:37:07.601496+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 60.56 | 92.85 | -0.26% | 0.50x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | INJ/USD | 5.386 | 92.42 | -0.17% | 0.70x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 3 | XBT/USD | 46197.3 | 90.95 | +0.10% | 0.32x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 4 | UNI/USD | 3.9812 | 90.63 | -0.14% | 0.99x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 5 | ETH/USD | 1417.27 | 90.27 | +0.01% | 0.33x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 6 | HYPE/USD | 62.66 | 90.00 | +0.00% | 0.24x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | AAVE/USD | 82.66 | 87.70 | -0.19% | 1.11x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 8 | XDG/USD | 0.0479793 | 87.01 | -0.10% | 0.23x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 9 | TAO/USD | 153.4819 | 84.62 | -0.05% | 0.08x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 10 | BCH/USD | 175.45 | 82.83 | +0.81% | 0.33x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 11 | SUI/USD | 0.5907 | 81.45 | +0.05% | 0.17x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 12 | STRK/USD | 0.06778 | 75.00 | -2.08% | 0.80x | WEAK 33/100 | VERY_HIGH 84/100 | Do nothing |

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
