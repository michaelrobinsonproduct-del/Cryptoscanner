# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T22:02:51.104182+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46194345491
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 6eeb47065546cc16e3a34280b39d62f6b066f2d2 (atomic ledger/results publication)
**Ledger generation:** 2212 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 426.66 | 79.831 | 78.582 | +4.76% | +0.76% | 0.75x | 19.5 | 2026-11-28T22:02:46.336887+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05216 | 76.429 | 75.470 | +3.82% | -0.06% | 1.12x | 7.7 | 2026-11-28T22:02:46.336887+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 3 | SENT/USD | 0.024829 | 74.270 | 62.073 | +4.70% | -0.56% | 7.14x | 4.4 | 2026-11-28T22:02:46.336887+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | TEL/USD | 0.002322 | 51.136 | 63.439 | +10.57% | -0.94% | 0.24x | 25.9 | 2026-11-28T22:02:46.336887+00:00 | Not calibrated | WEAK 21/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | VVV/USD | 26.209 | 50.194 | 48.644 | +1.79% | +0.18% | 1.07x | 8.0 | 2026-11-28T22:02:46.336887+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 6 | BCH/USD | 210.8 | 46.146 | 44.252 | +1.84% | -0.01% | 1.20x | 9.0 | 2026-11-28T22:02:46.336887+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.07485 | 36.145 | 38.770 | +0.94% | +0.03% | 0.72x | 5.4 | 2026-11-28T22:02:46.336887+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | AKE/USD | 0.00110895 | 34.566 | 37.874 | +2.07% | +0.09% | 0.63x | 21.5 | 2026-11-28T22:02:46.336887+00:00 | Not calibrated | WEAK 27/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 78.582 | 426.66 | +0.76% | 0.75x |
| 2 | NIGHT/USD | 75.470 | 0.05216 | -0.06% | 1.12x |
| 3 | TEL/USD | 63.439 | 0.002322 | -0.94% | 0.24x |
| 4 | SENT/USD | 62.073 | 0.024829 | -0.56% | 7.14x |
| 5 | VVV/USD | 48.644 | 26.209 | +0.18% | 1.07x |
| 6 | BCH/USD | 44.252 | 210.8 | -0.01% | 1.20x |
| 7 | CC/USD | 38.770 | 0.07485 | +0.03% | 0.72x |
| 8 | AKE/USD | 37.874 | 0.00110895 | +0.09% | 0.63x |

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

- Persisted scans: 2212; predictions: 19518; observations: 1339564.
- Matured sampled outcomes across 1/6/24/48h: 47886; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46194345491 · **Generation:** 2212 · **Legacy run:** 46194345491
**Main quote time:** 2026-11-28T22:02:51.104182+00:00 · **Legacy report time:** 2026-11-28T22:03:38.829690+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 426.66 | 79.83 | +0.76% | 0.75x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 2 | NIGHT/USD | 0.05216 | 76.43 | -0.06% | 1.12x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 3 | SENT/USD | 0.024829 | 74.27 | -0.56% | 7.14x | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 4 | TEL/USD | 0.002322 | 51.14 | -0.94% | 0.24x | WEAK 21/100 | EXTREME 100/100 | Do nothing |
| 5 | VVV/USD ⭐ | 26.209 | 50.19 | +0.18% | 1.07x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 6 | BCH/USD | 210.8 | 46.15 | -0.01% | 1.20x | WEAK 33/100 | VERY_HIGH 73/100 | Do nothing |
| 7 | CC/USD | 0.07485 | 36.15 | +0.03% | 0.72x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |
| 8 | AKE/USD | 0.00110895 | 34.57 | +0.09% | 0.63x | WEAK 27/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.166 | 48.32 | +0.18% | 1.07x | 6044 | MODERATE 59/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
