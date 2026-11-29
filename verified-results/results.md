# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T07:28:32.501966+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46237861285
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 5f9ae01aa3b9840ff0cc92397ad77180c521d22a (atomic ledger/results publication)
**Ledger generation:** 2270 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05638 | 105.980 | 95.563 | +7.06% | +1.26% | 1.41x | 8.9 | 2026-11-29T07:28:25.531689+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1650.28 | 72.544 | 56.764 | +0.26% | +0.16% | 6.54x | 0.1 | 2026-11-29T07:28:25.531689+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SENT/USD | 0.025777 | 62.832 | 42.944 | +2.24% | +0.98% | 4.58x | 7.8 | 2026-11-29T07:28:25.531689+00:00 | Not calibrated | STRONG 86/100 | HIGH 67/100 | Watch | WATCH |
| 4 | LINK/USD | 9.27036 | 59.391 | 59.270 | +2.55% | +0.68% | 0.67x | 3.6 | 2026-11-29T07:28:25.531689+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 63.09 | 53.005 | 58.337 | +0.59% | +0.41% | 0.26x | 1.6 | 2026-11-29T07:28:25.531689+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 59498.3 | 52.821 | 57.058 | +0.30% | +0.11% | 0.52x | 0.0 | 2026-11-29T07:28:25.531689+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 70.92 | 51.671 | 58.665 | +0.62% | +0.25% | 0.17x | 1.4 | 2026-11-29T07:28:25.531689+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TRX/USD | 0.300296 | 28.750 | 35.438 | +0.27% | -0.01% | 0.34x | 1.4 | 2026-11-29T07:28:25.531689+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | TREAD/USD | 1.2894 | 16.210 | 34.993 | +0.80% | -3.16% | 0.70x | 3.9 | 2026-11-29T07:28:25.531689+00:00 | Not calibrated | WEAK 13/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.563 | 0.05638 | +1.26% | 1.41x |
| 2 | LINK/USD | 59.270 | 9.27036 | +0.68% | 0.67x |
| 3 | SOL/USD | 58.665 | 70.92 | +0.25% | 0.17x |
| 4 | HYPE/USD | 58.337 | 63.09 | +0.41% | 0.26x |
| 5 | XBT/USD | 57.058 | 59498.3 | +0.11% | 0.52x |
| 6 | ETH/USD | 56.764 | 1650.28 | +0.16% | 6.54x |
| 7 | SENT/USD | 42.944 | 0.025777 | +0.98% | 4.58x |
| 8 | TRX/USD | 35.438 | 0.300296 | -0.01% | 0.34x |
| 9 | TREAD/USD | 34.993 | 1.2894 | -3.16% | 0.70x |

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

- Persisted scans: 2270; predictions: 19913; observations: 1374844.
- Matured sampled outcomes across 1/6/24/48h: 49806; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46237861285 · **Generation:** 2270 · **Legacy run:** 46237861285
**Main quote time:** 2026-11-29T07:28:32.501966+00:00 · **Legacy report time:** 2026-11-29T07:29:23.127002+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05638 | 105.98 | +1.26% | 1.41x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1650.28 | 72.54 | +0.16% | 6.54x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | SENT/USD ⭐ | 0.025777 | 62.83 | +0.98% | 4.58x | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 4 | LINK/USD | 9.27036 | 59.39 | +0.68% | 0.67x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD | 63.09 | 53.00 | +0.41% | 0.26x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 59498.3 | 52.82 | +0.11% | 0.52x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 70.92 | 51.67 | +0.25% | 0.17x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | TRX/USD | 0.300296 | 28.75 | -0.01% | 0.34x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | TREAD/USD | 1.2894 | 16.21 | -3.16% | 0.70x | WEAK 13/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05617 | 90.43 | +1.26% | 1.41x | 23532 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SENT/USD ⭐ | 0.025777 | 68.53 | +0.98% | 4.58x | 4890 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1651.04 | 63.98 | +0.16% | 6.54x | 26221 | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 721.16 | 59.58 | +0.36% | 9.39x | 14550 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, ETH/USD, SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
