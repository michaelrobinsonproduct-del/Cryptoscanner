# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T12:02:24.343761+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52959946925
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ff231abf42531a4d8d543b94befe166ce9f11678 (atomic ledger/results publication)
**Ledger generation:** 6048 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10651 | 114.390 | 99.061 | +9.43% | +0.07% | 5.89x | 1.9 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.6648 | 95.837 | 79.064 | +4.54% | +0.37% | 2.49x | 15.4 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.003689 | 92.447 | 87.883 | +5.94% | +0.85% | 1.03x | 8.1 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 4 | STRK/USD | 0.08188 | 91.962 | 95.112 | +11.27% | -0.65% | 1.01x | 9.8 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 5 | DASH/USD | 36.171 | 88.183 | 88.280 | +5.72% | +0.92% | 0.53x | 8.9 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | HYPE/USD | 71.33 | 87.718 | 98.597 | +7.80% | -0.54% | 0.18x | 2.8 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ZEC/USD | 1051.08 | 87.034 | 97.621 | +7.98% | -0.83% | 0.36x | 4.8 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5667 | 85.221 | 67.476 | +2.03% | +0.55% | 2.70x | 3.5 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | LTC/USD | 41.55 | 79.825 | 76.819 | +3.46% | +0.07% | 1.26x | 4.8 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.54 | 72.888 | 81.736 | +5.57% | -0.55% | 0.39x | 7.9 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 61.33 | 66.653 | 65.552 | +1.62% | +0.07% | 1.08x | 1.6 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 12 | AERO/USD | 0.4483 | 66.076 | 72.200 | +10.72% | +0.25% | 0.26x | 15.7 | 2026-12-31T12:02:15.596098+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.061 | 0.10651 | +0.07% | 5.89x |
| 2 | HYPE/USD | 98.597 | 71.33 | -0.54% | 0.18x |
| 3 | ZEC/USD | 97.621 | 1051.08 | -0.83% | 0.36x |
| 4 | STRK/USD | 95.112 | 0.08188 | -0.65% | 1.01x |
| 5 | DASH/USD | 88.280 | 36.171 | +0.92% | 0.53x |
| 6 | PUMP/USD | 87.883 | 0.003689 | +0.85% | 1.03x |
| 7 | LIGHTER/USD | 81.736 | 2.54 | -0.55% | 0.39x |
| 8 | NEAR/USD | 79.064 | 2.6648 | +0.37% | 2.49x |
| 9 | LTC/USD | 76.819 | 41.55 | +0.07% | 1.26x |
| 10 | AERO/USD | 72.200 | 0.4483 | +0.25% | 0.26x |
| 11 | SUI/USD | 67.476 | 0.5667 | +0.55% | 2.70x |
| 12 | SOL/USD | 65.552 | 61.33 | +0.07% | 1.08x |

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

- Persisted scans: 6048; predictions: 58596; observations: 3652582.
- Matured sampled outcomes across 1/6/24/48h: 180208; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1248 (sampled only; not a success-rate estimate).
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

**Writer:** 52959946925 · **Generation:** 6048 · **Legacy run:** 52959946925
**Main quote time:** 2026-12-31T12:02:24.343761+00:00 · **Legacy report time:** 2026-12-31T12:03:02.402586+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10651 | 114.39 | +0.07% | 5.89x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.6648 | 95.84 | +0.37% | 2.49x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | PUMP/USD ⭐ | 0.003689 | 92.45 | +0.85% | 1.03x | STRONG 91/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD | 0.08188 | 91.96 | -0.65% | 1.01x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 5 | DASH/USD | 36.171 | 88.18 | +0.92% | 0.53x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 6 | HYPE/USD | 71.33 | 87.72 | -0.54% | 0.18x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 7 | ZEC/USD | 1051.08 | 87.03 | -0.83% | 0.36x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 8 | SUI/USD ⭐ | 0.5667 | 85.22 | +0.55% | 2.70x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | LTC/USD ⭐ | 41.55 | 79.82 | +0.07% | 1.26x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | LIGHTER/USD | 2.54 | 72.89 | -0.55% | 0.39x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 61.33 | 66.65 | +0.07% | 1.08x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 12 | AERO/USD | 0.4483 | 66.08 | +0.25% | 0.26x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.10637 | 100.00 | +0.07% | 5.89x | 18010 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.6583 | 92.08 | +0.37% | 2.49x | 28239 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 41.54 | 89.69 | +0.07% | 1.26x | 19576 | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | PUMP/USD ⭐ | 0.003692 | 84.89 | +0.85% | 1.03x | 6819 | STRONG 87/100 | HIGH 62/100 | Watch |
| 5 | SUI/USD ⭐ | 0.5661 | 80.04 | +0.55% | 2.70x | 8368 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CC/USD, NEAR/USD, PUMP/USD, SUI/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
