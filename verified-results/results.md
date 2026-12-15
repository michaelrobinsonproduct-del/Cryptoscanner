# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T17:19:48.180716+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49599778821
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9f6e787c3c15dba4c694244cdcf946d3597bdce0 (atomic ledger/results publication)
**Ledger generation:** 4272 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09927 | 98.619 | 94.960 | +9.09% | +0.76% | 0.98x | 10.1 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.6024 | 78.077 | 70.815 | +10.18% | +0.29% | 1.58x | 21.2 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.54 | 63.090 | 60.501 | +1.02% | +0.42% | 1.05x | 3.2 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 4 | QNT/USD | 113.81 | 61.250 | 60.498 | +2.36% | -0.41% | 1.28x | 7.1 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.07215 | 59.250 | 59.478 | +3.15% | +0.44% | 0.76x | 2.8 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 6 | VVV/USD | 22.155 | 58.961 | 64.542 | +2.95% | +0.39% | 0.25x | 8.6 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ADA/USD | 0.120169 | 57.437 | 58.411 | +2.10% | +0.41% | 0.70x | 5.6 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 6.94047 | 54.378 | 58.237 | +0.73% | +0.28% | 0.48x | 3.8 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.099 | 53.656 | 60.027 | +5.48% | -0.24% | 0.48x | 19.2 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | WEAK 27/100 | EXTREME 94/100 | Do nothing | WATCH |
| 10 | UNI/USD | 3.8189 | 47.163 | 45.405 | +0.69% | +0.52% | 0.92x | 3.4 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SENT/USD | 0.022548 | 44.504 | 28.728 | +0.26% | +0.16% | 4.65x | 8.0 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 12 | INJ/USD | 4.695 | 44.155 | 48.715 | +1.56% | +0.02% | 0.53x | 6.4 | 2026-12-15T17:19:39.296423+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.960 | 0.09927 | +0.76% | 0.98x |
| 2 | PEARL/USD | 70.815 | 1.6024 | +0.29% | 1.58x |
| 3 | VVV/USD | 64.542 | 22.155 | +0.39% | 0.25x |
| 4 | HYPE/USD | 60.501 | 61.54 | +0.42% | 1.05x |
| 5 | QNT/USD | 60.498 | 113.81 | -0.41% | 1.28x |
| 6 | LIGHTER/USD | 60.027 | 2.099 | -0.24% | 0.48x |
| 7 | CC/USD | 59.478 | 0.07215 | +0.44% | 0.76x |
| 8 | ADA/USD | 58.411 | 0.120169 | +0.41% | 0.70x |
| 9 | LINK/USD | 58.237 | 6.94047 | +0.28% | 0.48x |
| 10 | INJ/USD | 48.715 | 4.695 | +0.02% | 0.53x |
| 11 | UNI/USD | 45.405 | 3.8189 | +0.52% | 0.92x |
| 12 | SENT/USD | 28.728 | 0.022548 | +0.16% | 4.65x |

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

- Persisted scans: 4272; predictions: 41176; observations: 2583589.
- Matured sampled outcomes across 1/6/24/48h: 121997; gap abstentions: 37967. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49599778821 · **Generation:** 4272 · **Legacy run:** 49599778821
**Main quote time:** 2026-12-15T17:19:48.180716+00:00 · **Legacy report time:** 2026-12-15T17:20:14.733843+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09927 | 98.62 | +0.76% | 0.98x | STRONG 84/100 | HIGH 68/100 | Watch |
| 2 | PEARL/USD ⭐ | 1.6024 | 78.08 | +0.29% | 1.58x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 3 | HYPE/USD | 61.54 | 63.09 | +0.42% | 1.05x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 4 | QNT/USD | 113.81 | 61.25 | -0.41% | 1.28x | WEAK 41/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.07215 | 59.25 | +0.44% | 0.76x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 6 | VVV/USD | 22.155 | 58.96 | +0.39% | 0.25x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | ADA/USD | 0.120169 | 57.44 | +0.41% | 0.70x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 6.94047 | 54.38 | +0.28% | 0.48x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | LIGHTER/USD | 2.099 | 53.66 | -0.24% | 0.48x | WEAK 27/100 | EXTREME 94/100 | Do nothing |
| 10 | UNI/USD | 3.8189 | 47.16 | +0.52% | 0.92x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 11 | SENT/USD | 0.022548 | 44.50 | +0.16% | 4.65x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 12 | INJ/USD | 4.695 | 44.16 | +0.02% | 0.53x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09911 | 93.49 | +0.87% | 2.26x | 12080 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZBCN/USD | 0.001377 | 80.84 | +0.58% | 14.35x | 4124 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.6051 | 79.17 | +0.98% | 1.59x | 7535 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ALGO/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
