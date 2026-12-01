# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T08:26:44.259625+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46606655789
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 4e21d4fc50a126227d010eec352dc015e0d23432 (atomic ledger/results publication)
**Ledger generation:** 2562 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ADA/USD | 0.149561 | 75.944 | 62.658 | +1.62% | -0.34% | 3.37x | 1.7 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SUI/USD | 0.6753 | 73.355 | 59.900 | +0.91% | -0.09% | 2.39x | 3.0 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1694.35 | 72.895 | 67.518 | +1.86% | -0.24% | 1.66x | 0.9 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.7791 | 71.911 | 60.766 | +4.48% | +0.52% | 1.86x | 15.4 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | XBT/USD | 60519.1 | 69.889 | 66.527 | +1.65% | -0.05% | 1.36x | 0.0 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SYRUP/USD | 0.07518 | 64.345 | 67.952 | +7.34% | -0.25% | 0.77x | 18.7 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | PUMP/USD | 0.002907 | 63.892 | 73.514 | +3.71% | -0.38% | 0.23x | 10.3 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | NEAR/USD | 3.236 | 63.586 | 75.121 | +3.14% | -0.50% | 0.10x | 3.7 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | AVAX/USD | 6.606 | 60.224 | 45.827 | +0.46% | -0.12% | 5.96x | 1.5 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.94974 | 59.479 | 60.518 | +0.83% | -0.14% | 0.97x | 0.6 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SOL/USD | 72.93 | 56.386 | 58.563 | +0.61% | -0.01% | 0.79x | 1.4 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | LINK/USD | 9.30286 | 53.572 | 60.720 | +1.12% | -0.23% | 0.40x | 4.2 | 2026-12-01T08:26:35.711326+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 75.121 | 3.236 | -0.50% | 0.10x |
| 2 | PUMP/USD | 73.514 | 0.002907 | -0.38% | 0.23x |
| 3 | SYRUP/USD | 67.952 | 0.07518 | -0.25% | 0.77x |
| 4 | ETH/USD | 67.518 | 1694.35 | -0.24% | 1.66x |
| 5 | XBT/USD | 66.527 | 60519.1 | -0.05% | 1.36x |
| 6 | ADA/USD | 62.658 | 0.149561 | -0.34% | 3.37x |
| 7 | TRUMP/USD | 60.766 | 0.7791 | +0.52% | 1.86x |
| 8 | LINK/USD | 60.720 | 9.30286 | -0.23% | 0.40x |
| 9 | XRP/USD | 60.518 | 0.94974 | -0.14% | 0.97x |
| 10 | SUI/USD | 59.900 | 0.6753 | -0.09% | 2.39x |
| 11 | SOL/USD | 58.563 | 72.93 | -0.01% | 0.79x |
| 12 | AVAX/USD | 45.827 | 6.606 | -0.12% | 5.96x |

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

- Persisted scans: 2562; predictions: 22940; observations: 1552764.
- Matured sampled outcomes across 1/6/24/48h: 60547; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46606655789 · **Generation:** 2562 · **Legacy run:** 46606655789
**Main quote time:** 2026-12-01T08:26:44.259625+00:00 · **Legacy report time:** 2026-12-01T08:27:28.998226+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD | 0.149561 | 75.94 | -0.34% | 3.37x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | SUI/USD | 0.6753 | 73.35 | -0.09% | 2.39x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1694.35 | 72.89 | -0.24% | 1.66x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 4 | TRUMP/USD ⭐ | 0.7791 | 71.91 | +0.52% | 1.86x | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 5 | XBT/USD | 60519.1 | 69.89 | -0.05% | 1.36x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | SYRUP/USD | 0.07518 | 64.35 | -0.25% | 0.77x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | PUMP/USD | 0.002907 | 63.89 | -0.38% | 0.23x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | NEAR/USD | 3.236 | 63.59 | -0.50% | 0.10x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | AVAX/USD | 6.606 | 60.22 | -0.12% | 5.96x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.94974 | 59.48 | -0.14% | 0.97x | WEAK 35/100 | HIGH 68/100 | Watch |
| 11 | SOL/USD | 72.93 | 56.39 | -0.01% | 0.79x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | LINK/USD | 9.30286 | 53.57 | -0.23% | 0.40x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD | 0.1491 | 95.87 | +3.33% | 1.72x | 15157 | STRONG 88/100 | VERY_HIGH 71/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7791 | 79.25 | +0.52% | 1.86x | 5972 | STRONG 90/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
