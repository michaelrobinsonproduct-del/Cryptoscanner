# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T12:34:02.540300+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48302126550
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b8c19c44fa3e4fc956f08b5585669292e630c8ab (atomic ledger/results publication)
**Ledger generation:** 3544 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.35 | 108.140 | 89.151 | +5.11% | +0.80% | 3.55x | 3.2 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 48969 | 85.058 | 79.785 | +3.54% | +0.28% | 1.39x | 0.0 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ANTS/USD | 0.3219 | 83.231 | 70.495 | +6.80% | +0.75% | 1.90x | 18.6 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | SYRUP/USD | 0.08123 | 82.589 | 70.656 | +8.34% | +0.71% | 1.84x | 12.3 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | APE/USD | 0.0433 | 80.898 | 65.727 | +7.52% | +1.86% | 1.58x | 23.1 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | LINK/USD | 7.37416 | 79.114 | 61.531 | +1.49% | +0.52% | 13.05x | 7.8 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SOL/USD | 61.28 | 74.668 | 72.951 | +2.68% | +0.26% | 1.04x | 1.6 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AAVE/USD | 89.88 | 70.725 | 50.421 | +1.55% | +1.06% | 7.16x | 3.3 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | XRP/USD | 0.80015 | 67.473 | 64.146 | +1.48% | +0.23% | 1.22x | 2.4 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ETH/USD | 1455.26 | 64.786 | 67.314 | +1.88% | +0.31% | 0.59x | 1.7 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LTC/USD | 35.53 | 63.116 | 64.003 | +1.69% | +0.14% | 0.84x | 5.6 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 12 | DRV/USD | 0.317 | 62.693 | 59.930 | +3.58% | +0.91% | 0.82x | 0.3 | 2026-12-09T12:33:54.827726+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 89.151 | 62.35 | +0.80% | 3.55x |
| 2 | XBT/USD | 79.785 | 48969 | +0.28% | 1.39x |
| 3 | SOL/USD | 72.951 | 61.28 | +0.26% | 1.04x |
| 4 | SYRUP/USD | 70.656 | 0.08123 | +0.71% | 1.84x |
| 5 | ANTS/USD | 70.495 | 0.3219 | +0.75% | 1.90x |
| 6 | ETH/USD | 67.314 | 1455.26 | +0.31% | 0.59x |
| 7 | APE/USD | 65.727 | 0.0433 | +1.86% | 1.58x |
| 8 | XRP/USD | 64.146 | 0.80015 | +0.23% | 1.22x |
| 9 | LTC/USD | 64.003 | 35.53 | +0.14% | 0.84x |
| 10 | LINK/USD | 61.531 | 7.37416 | +0.52% | 13.05x |
| 11 | DRV/USD | 59.930 | 0.317 | +0.91% | 0.82x |
| 12 | AAVE/USD | 50.421 | 89.88 | +1.06% | 7.16x |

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

- Persisted scans: 3544; predictions: 33256; observations: 2147906.
- Matured sampled outcomes across 1/6/24/48h: 93565; gap abstentions: 35989. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48302126550 · **Generation:** 3544 · **Legacy run:** 48302126550
**Main quote time:** 2026-12-09T12:34:02.540300+00:00 · **Legacy report time:** 2026-12-09T12:34:32.136869+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.35 | 108.14 | +0.80% | 3.55x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 48969 | 85.06 | +0.28% | 1.39x | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | ANTS/USD ⭐ | 0.3219 | 83.23 | +0.75% | 1.90x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 4 | SYRUP/USD ⭐ | 0.08123 | 82.59 | +0.71% | 1.84x | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 5 | APE/USD ⭐ | 0.0433 | 80.90 | +1.86% | 1.58x | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 6 | LINK/USD ⭐ | 7.37416 | 79.11 | +0.52% | 13.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | SOL/USD ⭐ | 61.28 | 74.67 | +0.26% | 1.04x | STRONG 82/100 | HIGH 62/100 | Watch |
| 8 | AAVE/USD | 89.88 | 70.73 | +1.06% | 7.16x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 9 | XRP/USD ⭐ | 0.80015 | 67.47 | +0.23% | 1.22x | STRONG 79/100 | HIGH 62/100 | Watch |
| 10 | ETH/USD | 1455.26 | 64.79 | +0.31% | 0.59x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 11 | LTC/USD | 35.53 | 63.12 | +0.14% | 0.84x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 12 | DRV/USD | 0.317 | 62.69 | +0.91% | 0.82x | MODERATE 61/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.32 | 100.00 | +0.80% | 3.55x | 12746 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 48957.2 | 93.61 | +0.28% | 1.39x | 138440 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 61.29 | 82.06 | +0.26% | 1.04x | 41204 | STRONG 86/100 | HIGH 62/100 | Watch |
| 4 | APE/USD ⭐ | 0.0433 | 79.31 | +1.86% | 1.58x | 5900 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 5 | ANTS/USD ⭐ | 0.3222 | 78.74 | +0.75% | 1.90x | 14800 | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 6 | SYRUP/USD ⭐ | 0.08113 | 72.71 | +0.71% | 1.84x | 2177 | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.8001 | 68.70 | +0.23% | 1.22x | 27638 | STRONG 79/100 | HIGH 62/100 | Watch |
| 8 | LINK/USD ⭐ | 7.37416 | 67.08 | +0.52% | 13.05x | 6681 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD, XBT/USD, ANTS/USD, SYRUP/USD, APE/USD, LINK/USD, SOL/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
