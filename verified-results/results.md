# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T22:44:42.520728+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49665482061
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2f07a3c3327bc9ffefc5e715b059feb89a241942 (atomic ledger/results publication)
**Ledger generation:** 4304 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10062 | 101.406 | 95.528 | +10.57% | -0.19% | 1.68x | 8.9 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 23.306 | 84.283 | 92.345 | +8.30% | -0.58% | 0.48x | 2.6 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.181 | 81.063 | 69.474 | +9.60% | -0.68% | 16.76x | 18.3 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.36 | 71.626 | 70.746 | +2.36% | -0.54% | 1.36x | 1.6 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 7.0142 | 70.151 | 65.768 | +1.81% | -0.57% | 1.72x | 3.7 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | CRV/USD | 0.12266 | 63.267 | 67.120 | +5.21% | -0.11% | 0.67x | 11.4 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | ETH/USD | 1397.66 | 60.020 | 62.098 | +1.02% | -0.43% | 1.00x | 0.1 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | DRV/USD | 0.3082 | 59.946 | 67.160 | +8.10% | +0.10% | 0.23x | 19.5 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.335 | 59.031 | 65.516 | +1.72% | -0.32% | 0.51x | 3.0 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | QNT/USD | 114.99 | 59.003 | 64.931 | +3.42% | -0.43% | 0.62x | 4.4 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ADA/USD | 0.120946 | 55.334 | 62.680 | +2.76% | -0.13% | 0.33x | 3.6 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.75075 | 52.045 | 59.377 | +0.72% | -0.31% | 0.42x | 1.3 | 2026-12-15T22:44:33.213627+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.528 | 0.10062 | -0.19% | 1.68x |
| 2 | VVV/USD | 92.345 | 23.306 | -0.58% | 0.48x |
| 3 | HYPE/USD | 70.746 | 62.36 | -0.54% | 1.36x |
| 4 | LIGHTER/USD | 69.474 | 2.181 | -0.68% | 16.76x |
| 5 | DRV/USD | 67.160 | 0.3082 | +0.10% | 0.23x |
| 6 | CRV/USD | 67.120 | 0.12266 | -0.11% | 0.67x |
| 7 | LINK/USD | 65.768 | 7.0142 | -0.57% | 1.72x |
| 8 | NEAR/USD | 65.516 | 2.335 | -0.32% | 0.51x |
| 9 | QNT/USD | 64.931 | 114.99 | -0.43% | 0.62x |
| 10 | ADA/USD | 62.680 | 0.120946 | -0.13% | 0.33x |
| 11 | ETH/USD | 62.098 | 1397.66 | -0.43% | 1.00x |
| 12 | XRP/USD | 59.377 | 0.75075 | -0.31% | 0.42x |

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

- Persisted scans: 4304; predictions: 41560; observations: 2602611.
- Matured sampled outcomes across 1/6/24/48h: 122777; gap abstentions: 38538. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49665482061 · **Generation:** 4304 · **Legacy run:** 49665482061
**Main quote time:** 2026-12-15T22:44:42.520728+00:00 · **Legacy report time:** 2026-12-15T22:45:08.781633+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10062 | 101.41 | -0.19% | 1.68x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 23.306 | 84.28 | -0.58% | 0.48x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 3 | LIGHTER/USD | 2.181 | 81.06 | -0.68% | 16.76x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 4 | HYPE/USD | 62.36 | 71.63 | -0.54% | 1.36x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD | 7.0142 | 70.15 | -0.57% | 1.72x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | CRV/USD | 0.12266 | 63.27 | -0.11% | 0.67x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 7 | ETH/USD | 1397.66 | 60.02 | -0.43% | 1.00x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | DRV/USD | 0.3082 | 59.95 | +0.10% | 0.23x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 9 | NEAR/USD | 2.335 | 59.03 | -0.32% | 0.51x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | QNT/USD | 114.99 | 59.00 | -0.43% | 0.62x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | ADA/USD | 0.120946 | 55.33 | -0.13% | 0.33x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XRP/USD | 0.75075 | 52.05 | -0.31% | 0.42x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10081 | 91.70 | +0.54% | 2.27x | 13223 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
