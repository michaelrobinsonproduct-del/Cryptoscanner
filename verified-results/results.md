# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T18:55:01.163105+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47178440721
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6df5b95fb0ef5efcf1013cc1de59f4d74bfaefe3 (atomic ledger/results publication)
**Ledger generation:** 2897 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.4057 | 121.526 | 98.238 | +8.41% | +1.66% | 2.73x | 3.5 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.0502 | 100.862 | 89.355 | +5.29% | +0.79% | 1.76x | 2.0 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | INJ/USD | 6.18 | 91.440 | 70.699 | +2.59% | +1.15% | 5.59x | 4.9 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PAXG/USD | 3736.1 | 90.237 | 75.025 | +2.94% | +0.04% | 4.83x | 1.1 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XAUT/USD | 3734.8 | 78.826 | 63.438 | +2.83% | +0.08% | 2.76x | 0.5 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.824 | 78.524 | 80.926 | +6.24% | +0.17% | 0.67x | 7.3 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 64.89 | 74.531 | 61.092 | +1.09% | +1.40% | 1.64x | 3.1 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | CT/USD | 0.1389 | 56.492 | 36.768 | +3.27% | +0.94% | 3.93x | 36.0 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | XPL/USD | 0.04637 | 54.900 | 44.696 | +2.02% | +0.63% | 1.71x | 6.5 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.05014 | 51.909 | 47.879 | +0.32% | +0.52% | 1.14x | 4.0 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 11 | MORPHO/USD | 1.59989 | 50.432 | 52.775 | +3.63% | +0.62% | 0.46x | 17.6 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | TRIA/USD | 0.002532 | 48.608 | 51.690 | +5.24% | -0.79% | 1.09x | 31.6 | 2026-12-03T18:54:51.901200+00:00 | Not calibrated | WEAK 24/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 98.238 | 3.4057 | +1.66% | 2.73x |
| 2 | NIGHT/USD | 89.355 | 0.0502 | +0.79% | 1.76x |
| 3 | TRUMP/USD | 80.926 | 0.824 | +0.17% | 0.67x |
| 4 | PAXG/USD | 75.025 | 3736.1 | +0.04% | 4.83x |
| 5 | INJ/USD | 70.699 | 6.18 | +1.15% | 5.59x |
| 6 | XAUT/USD | 63.438 | 3734.8 | +0.08% | 2.76x |
| 7 | HYPE/USD | 61.092 | 64.89 | +1.40% | 1.64x |
| 8 | MORPHO/USD | 52.775 | 1.59989 | +0.62% | 0.46x |
| 9 | TRIA/USD | 51.690 | 0.002532 | -0.79% | 1.09x |
| 10 | HBAR/USD | 47.879 | 0.05014 | +0.52% | 1.14x |
| 11 | XPL/USD | 44.696 | 0.04637 | +0.63% | 1.71x |
| 12 | CT/USD | 36.768 | 0.1389 | +0.94% | 3.93x |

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

- Persisted scans: 2897; predictions: 26463; observations: 1757234.
- Matured sampled outcomes across 1/6/24/48h: 73167; gap abstentions: 28047. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47178440721 · **Generation:** 2897 · **Legacy run:** 47178440721
**Main quote time:** 2026-12-03T18:55:01.163105+00:00 · **Legacy report time:** 2026-12-03T18:55:43.508254+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.4057 | 121.53 | +1.66% | 2.73x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.0502 | 100.86 | +0.79% | 1.76x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | INJ/USD | 6.18 | 91.44 | +1.15% | 5.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PAXG/USD ⭐ | 3736.1 | 90.24 | +0.04% | 4.83x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | XAUT/USD | 3734.8 | 78.83 | +0.08% | 2.76x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | TRUMP/USD | 0.824 | 78.52 | +0.17% | 0.67x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 64.89 | 74.53 | +1.40% | 1.64x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 8 | CT/USD ⭐ | 0.1389 | 56.49 | +0.94% | 3.93x | STRONG 78/100 | VERY_HIGH 72/100 | Watch |
| 9 | XPL/USD | 0.04637 | 54.90 | +0.63% | 1.71x | STRONG 72/100 | HIGH 60/100 | Watch |
| 10 | HBAR/USD | 0.05014 | 51.91 | +0.52% | 1.14x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 11 | MORPHO/USD | 1.59989 | 50.43 | +0.62% | 0.46x | MODERATE 50/100 | VERY_HIGH 81/100 | Watch |
| 12 | TRIA/USD | 0.002532 | 48.61 | -0.79% | 1.09x | WEAK 24/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3736.1 | 92.68 | +0.09% | 6.02x | 6934 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CT/USD ⭐ | 0.1389 | 73.23 | +0.94% | 3.93x | 3103 | STRONG 92/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PAXG/USD, CT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
