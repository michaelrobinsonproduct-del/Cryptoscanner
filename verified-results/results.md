# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T01:24:13.412175+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49691701549
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 87e62d98696ebc3d07353981a86b59f8b5ce3383 (atomic ledger/results publication)
**Ledger generation:** 4318 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZRX/USD | 0.06694 | 79.387 | 57.352 | +7.41% | +5.22% | 0.70x | 37.4 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 100/100 | Do nothing | WATCH |
| 2 | NEAR/USD | 2.3459 | 75.885 | 57.552 | +0.64% | +0.67% | 4.27x | 3.8 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.5325 | 73.579 | 57.350 | +0.60% | +0.25% | 2.79x | 3.8 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XMR/USD | 351.52 | 69.641 | 55.155 | +0.63% | -0.10% | 14.82x | 8.5 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 5 | IMX/USD | 0.07416 | 61.282 | 57.290 | +9.30% | +1.89% | 0.45x | 37.9 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.279594 | 58.428 | 42.727 | +0.31% | +0.14% | 3.36x | 0.2 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | TAO/USD | 145.3437 | 57.246 | 55.915 | +0.65% | +0.15% | 1.06x | 7.2 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 55.05 | 57.084 | 57.028 | +0.42% | +0.09% | 0.96x | 1.8 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1388.86 | 56.024 | 59.887 | +0.70% | +0.06% | 0.59x | 0.1 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LINK/USD | 6.96345 | 54.024 | 55.255 | +0.59% | +0.06% | 0.85x | 5.7 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XBT/USD | 44518.5 | 52.994 | 59.416 | +0.63% | -0.01% | 0.36x | 0.0 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LTC/USD | 40.8 | 52.304 | 54.596 | +0.47% | +0.44% | 0.55x | 7.4 | 2026-12-16T01:24:07.096245+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 59.887 | 1388.86 | +0.06% | 0.59x |
| 2 | XBT/USD | 59.416 | 44518.5 | -0.01% | 0.36x |
| 3 | NEAR/USD | 57.552 | 2.3459 | +0.67% | 4.27x |
| 4 | ZRX/USD | 57.352 | 0.06694 | +5.22% | 0.70x |
| 5 | SUI/USD | 57.350 | 0.5325 | +0.25% | 2.79x |
| 6 | IMX/USD | 57.290 | 0.07416 | +1.89% | 0.45x |
| 7 | SOL/USD | 57.028 | 55.05 | +0.09% | 0.96x |
| 8 | TAO/USD | 55.915 | 145.3437 | +0.15% | 1.06x |
| 9 | LINK/USD | 55.255 | 6.96345 | +0.06% | 0.85x |
| 10 | XMR/USD | 55.155 | 351.52 | -0.10% | 14.82x |
| 11 | LTC/USD | 54.596 | 40.8 | +0.44% | 0.55x |
| 12 | TRX/USD | 42.727 | 0.279594 | +0.14% | 3.36x |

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

- Persisted scans: 4318; predictions: 41710; observations: 2610955.
- Matured sampled outcomes across 1/6/24/48h: 123161; gap abstentions: 38758. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49691701549 · **Generation:** 4318 · **Legacy run:** 49691701549
**Main quote time:** 2026-12-16T01:24:13.412175+00:00 · **Legacy report time:** 2026-12-16T01:24:47.380367+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZRX/USD | 0.06694 | 79.39 | +5.22% | 0.70x | MODERATE 55/100 | EXTREME 100/100 | Do nothing |
| 2 | NEAR/USD ⭐ | 2.3459 | 75.88 | +0.67% | 4.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5325 | 73.58 | +0.25% | 2.79x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD | 351.52 | 69.64 | -0.10% | 14.82x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 5 | IMX/USD | 0.07416 | 61.28 | +1.89% | 0.45x | MODERATE 46/100 | EXTREME 94/100 | Do nothing |
| 6 | TRX/USD | 0.279594 | 58.43 | +0.14% | 3.36x | STRONG 74/100 | HIGH 55/100 | Watch |
| 7 | TAO/USD ⭐ | 145.3437 | 57.25 | +0.15% | 1.06x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 55.05 | 57.08 | +0.09% | 0.96x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1388.86 | 56.02 | +0.06% | 0.59x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | LINK/USD | 6.96345 | 54.02 | +0.06% | 0.85x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 11 | XBT/USD | 44518.5 | 52.99 | -0.01% | 0.36x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LTC/USD | 40.8 | 52.30 | +0.44% | 0.55x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3411 | 60.36 | +0.67% | 4.27x | 21894 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5325 | 59.65 | +0.25% | 2.79x | 7233 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 145.009 | 55.23 | +0.15% | 1.06x | 7975 | MODERATE 63/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD | 0.0443544 | 53.50 | +0.15% | 1.03x | 6840 | MODERATE 52/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, SUI/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
