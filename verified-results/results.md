# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T02:38:49.967886+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52663922750
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c784fac12285067373d3272c556f286d00a3656e (atomic ledger/results publication)
**Ledger generation:** 5884 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06367 | 104.897 | 85.345 | +8.50% | +0.91% | 3.64x | 12.6 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09282 | 75.784 | 75.011 | +3.62% | +0.32% | 0.92x | 3.2 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ZEC/USD | 867.68 | 70.021 | 54.998 | +0.33% | +0.00% | 2.99x | 4.6 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 178.3388 | 66.093 | 55.484 | +0.68% | +0.24% | 1.94x | 8.5 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04198 | 58.651 | 59.540 | +2.87% | -0.17% | 0.99x | 14.3 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 2.2877 | 58.050 | 54.896 | +0.36% | -0.63% | 1.63x | 5.2 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 7 | VVV/USD | 36.189 | 57.272 | 59.567 | +1.50% | -0.48% | 1.01x | 11.9 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | PENGU/USD | 0.003343 | 51.913 | 54.417 | +2.01% | -0.21% | 0.86x | 6.0 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | ZAMA/USD | 0.03204 | 42.405 | 52.788 | +4.23% | -1.14% | 0.53x | 18.7 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | WEAK 21/100 | EXTREME 91/100 | Do nothing | WATCH |
| 10 | PAXG/USD | 3531.06 | 36.285 | 36.177 | +0.28% | +0.06% | 0.98x | 1.5 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1227 | 29.238 | 27.430 | +0.66% | -0.24% | 1.30x | 16.3 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 12 | AKT/USD | 0.3506 | 26.444 | 25.748 | +0.26% | -0.11% | 1.13x | 14.2 | 2026-12-30T02:38:42.142165+00:00 | Not calibrated | WEAK 18/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 85.345 | 0.06367 | +0.91% | 3.64x |
| 2 | CC/USD | 75.011 | 0.09282 | +0.32% | 0.92x |
| 3 | VVV/USD | 59.567 | 36.189 | -0.48% | 1.01x |
| 4 | NIGHT/USD | 59.540 | 0.04198 | -0.17% | 0.99x |
| 5 | TAO/USD | 55.484 | 178.3388 | +0.24% | 1.94x |
| 6 | ZEC/USD | 54.998 | 867.68 | +0.00% | 2.99x |
| 7 | NEAR/USD | 54.896 | 2.2877 | -0.63% | 1.63x |
| 8 | PENGU/USD | 54.417 | 0.003343 | -0.21% | 0.86x |
| 9 | ZAMA/USD | 52.788 | 0.03204 | -1.14% | 0.53x |
| 10 | PAXG/USD | 36.177 | 3531.06 | +0.06% | 0.98x |
| 11 | PONS/USD | 27.430 | 0.1227 | -0.24% | 1.30x |
| 12 | AKT/USD | 25.748 | 0.3506 | -0.11% | 1.13x |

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

- Persisted scans: 5884; predictions: 56642; observations: 3553399.
- Matured sampled outcomes across 1/6/24/48h: 172596; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1158 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52663922750 · **Generation:** 5884 · **Legacy run:** 52663922750
**Main quote time:** 2026-12-30T02:38:49.967886+00:00 · **Legacy report time:** 2026-12-30T02:39:21.463012+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06367 | 104.90 | +0.91% | 3.64x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD | 0.09282 | 75.78 | +0.32% | 0.92x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 3 | ZEC/USD | 867.68 | 70.02 | +0.00% | 2.99x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD ⭐ | 178.3388 | 66.09 | +0.24% | 1.94x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 5 | NIGHT/USD | 0.04198 | 58.65 | -0.17% | 0.99x | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | NEAR/USD | 2.2877 | 58.05 | -0.63% | 1.63x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 7 | VVV/USD | 36.189 | 57.27 | -0.48% | 1.01x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | PENGU/USD | 0.003343 | 51.91 | -0.21% | 0.86x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 9 | ZAMA/USD | 0.03204 | 42.40 | -1.14% | 0.53x | WEAK 21/100 | EXTREME 91/100 | Do nothing |
| 10 | PAXG/USD | 3531.06 | 36.29 | +0.06% | 0.98x | WEAK 38/100 | HIGH 67/100 | Watch |
| 11 | PONS/USD | 0.1227 | 29.24 | -0.24% | 1.30x | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing |
| 12 | AKT/USD | 0.3506 | 26.44 | -0.11% | 1.13x | WEAK 18/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.0632 | 90.65 | +0.91% | 3.64x | 10480 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | TAO/USD ⭐ | 178.3388 | 49.64 | +0.24% | 1.94x | 8920 | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD | 39.51 | 43.22 | +0.10% | 1.08x | 12956 | MODERATE 47/100 | HIGH 62/100 | Watch |

**Same-run overlap:** STRK/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
