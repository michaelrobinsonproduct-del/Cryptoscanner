# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T06:10:59.641071+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51736568033
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f082677e4d31049eaefbdf670689066931bc1443 (atomic ledger/results publication)
**Ledger generation:** 5350 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03869 | 108.613 | 93.355 | +6.55% | +0.05% | 2.84x | 2.6 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SUI/USD | 0.59 | 77.024 | 61.345 | +1.15% | +0.14% | 7.02x | 3.4 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 61.7 | 74.537 | 59.213 | +0.83% | +0.06% | 3.16x | 3.2 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2688 | 73.424 | 60.312 | +1.07% | -0.38% | 2.71x | 4.4 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 70.8 | 71.996 | 58.065 | +0.64% | +0.16% | 2.32x | 2.8 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XMR/USD | 392.37 | 68.584 | 64.485 | +2.14% | +0.34% | 1.24x | 11.0 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1343 | 66.370 | 70.008 | +2.68% | -0.59% | 0.93x | 7.4 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XRP/USD | 0.81667 | 62.222 | 59.952 | +0.77% | -0.04% | 1.25x | 0.9 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LINK/USD | 7.94558 | 60.183 | 55.009 | +0.29% | -0.01% | 1.52x | 2.5 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 49728.3 | 60.088 | 62.751 | +1.11% | +0.18% | 0.64x | 0.0 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ETH/USD | 1574.34 | 55.643 | 60.836 | +0.89% | +0.16% | 0.40x | 0.8 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.120727 | 53.382 | 54.618 | +0.72% | +0.31% | 0.72x | 1.8 | 2026-12-25T06:10:53.863114+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 93.355 | 0.03869 | +0.05% | 2.84x |
| 2 | ENA/USD | 70.008 | 0.1343 | -0.59% | 0.93x |
| 3 | XMR/USD | 64.485 | 392.37 | +0.34% | 1.24x |
| 4 | XBT/USD | 62.751 | 49728.3 | +0.18% | 0.64x |
| 5 | SUI/USD | 61.345 | 0.59 | +0.14% | 7.02x |
| 6 | ETH/USD | 60.836 | 1574.34 | +0.16% | 0.40x |
| 7 | NEAR/USD | 60.312 | 2.2688 | -0.38% | 2.71x |
| 8 | XRP/USD | 59.952 | 0.81667 | -0.04% | 1.25x |
| 9 | SOL/USD | 59.213 | 61.7 | +0.06% | 3.16x |
| 10 | HYPE/USD | 58.065 | 70.8 | +0.16% | 2.32x |
| 11 | LINK/USD | 55.009 | 7.94558 | -0.01% | 1.52x |
| 12 | XLM/USD | 54.618 | 0.120727 | +0.31% | 0.72x |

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

- Persisted scans: 5350; predictions: 51898; observations: 3230860.
- Matured sampled outcomes across 1/6/24/48h: 154308; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51736568033 · **Generation:** 5350 · **Legacy run:** 51736568033
**Main quote time:** 2026-12-25T06:10:59.641071+00:00 · **Legacy report time:** 2026-12-25T06:11:23.907899+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03869 | 108.61 | +0.05% | 2.84x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SUI/USD ⭐ | 0.59 | 77.02 | +0.14% | 7.02x | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 61.7 | 74.54 | +0.06% | 3.16x | STRONG 82/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD | 2.2688 | 73.42 | -0.38% | 2.71x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 70.8 | 72.00 | +0.16% | 2.32x | STRONG 81/100 | HIGH 55/100 | Watch |
| 6 | XMR/USD ⭐ | 392.37 | 68.58 | +0.34% | 1.24x | STRONG 74/100 | HIGH 68/100 | Watch |
| 7 | ENA/USD | 0.1343 | 66.37 | -0.59% | 0.93x | WEAK 38/100 | HIGH 68/100 | Watch |
| 8 | XRP/USD | 0.81667 | 62.22 | -0.04% | 1.25x | WEAK 41/100 | HIGH 68/100 | Watch |
| 9 | LINK/USD | 7.94558 | 60.18 | -0.01% | 1.52x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 49728.3 | 60.09 | +0.18% | 0.64x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 11 | ETH/USD | 1574.34 | 55.64 | +0.16% | 0.40x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.120727 | 53.38 | +0.31% | 0.72x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03869 | 99.14 | +0.05% | 2.84x | 20650 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 392.95 | 77.87 | +0.34% | 1.24x | 9884 | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | KAS/USD | 0.02532 | 75.24 | +0.08% | 5.64x | 2949 | STRONG 78/100 | HIGH 66/100 | Watch |
| 4 | ZEC/USD | 815.17 | 71.06 | +0.38% | 3.03x | 53503 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.5901 | 71.01 | +0.14% | 7.02x | 7900 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, SUI/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
