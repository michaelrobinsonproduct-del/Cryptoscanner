# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T14:47:50.987181+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52544398354
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c94a1972c66c00c5c1d9a88248f160fe5e072067 (atomic ledger/results publication)
**Ledger generation:** 5815 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 838.7 | 92.933 | 71.538 | +2.65% | +1.28% | 14.94x | 4.1 | 2026-12-29T14:47:42.579197+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.09441 | 86.404 | 89.941 | +6.68% | -0.42% | 0.86x | 2.1 | 2026-12-29T14:47:42.579197+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003498 | 85.652 | 78.927 | +10.31% | +0.75% | 1.30x | 5.7 | 2026-12-29T14:47:42.579197+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 37.387 | 63.356 | 61.096 | +1.83% | -1.51% | 1.98x | 13.4 | 2026-12-29T14:47:42.579197+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 5 | NEAR/USD | 2.2398 | 60.840 | 63.204 | +1.52% | +0.38% | 0.58x | 4.9 | 2026-12-29T14:47:42.579197+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 40.17 | 59.905 | 58.662 | +0.88% | +0.65% | 0.80x | 5.0 | 2026-12-29T14:47:42.579197+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XMR/USD | 397.01 | 54.260 | 52.932 | +0.97% | +0.52% | 0.87x | 0.3 | 2026-12-29T14:47:42.579197+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 8 | STRK/USD | 0.05698 | 46.584 | 66.137 | +4.55% | -2.48% | 0.28x | 14.1 | 2026-12-29T14:47:42.579197+00:00 | Not calibrated | WEAK 23/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.286672 | 43.791 | 42.871 | +0.84% | +0.09% | 1.05x | 0.5 | 2026-12-29T14:47:42.579197+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 89.941 | 0.09441 | -0.42% | 0.86x |
| 2 | PENGU/USD | 78.927 | 0.003498 | +0.75% | 1.30x |
| 3 | ZEC/USD | 71.538 | 838.7 | +1.28% | 14.94x |
| 4 | STRK/USD | 66.137 | 0.05698 | -2.48% | 0.28x |
| 5 | NEAR/USD | 63.204 | 2.2398 | +0.38% | 0.58x |
| 6 | VVV/USD | 61.096 | 37.387 | -1.51% | 1.98x |
| 7 | LTC/USD | 58.662 | 40.17 | +0.65% | 0.80x |
| 8 | XMR/USD | 52.932 | 397.01 | +0.52% | 0.87x |
| 9 | TRX/USD | 42.871 | 0.286672 | +0.09% | 1.05x |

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

- Persisted scans: 5815; predictions: 55852; observations: 3511690.
- Matured sampled outcomes across 1/6/24/48h: 169998; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52544398354 · **Generation:** 5815 · **Legacy run:** 52544398354
**Main quote time:** 2026-12-29T14:47:50.987181+00:00 · **Legacy report time:** 2026-12-29T14:48:21.250105+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 838.7 | 92.93 | +1.28% | 14.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.09441 | 86.40 | -0.42% | 0.86x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 3 | PENGU/USD ⭐ | 0.003498 | 85.65 | +0.75% | 1.30x | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 37.387 | 63.36 | -1.51% | 1.98x | MODERATE 47/100 | VERY_HIGH 71/100 | Do nothing |
| 5 | NEAR/USD | 2.2398 | 60.84 | +0.38% | 0.58x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 40.17 | 59.91 | +0.65% | 0.80x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 7 | XMR/USD | 397.01 | 54.26 | +0.52% | 0.87x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 8 | STRK/USD | 0.05698 | 46.58 | -2.48% | 0.28x | WEAK 23/100 | EXTREME 86/100 | Do nothing |
| 9 | TRX/USD | 0.286672 | 43.79 | +0.09% | 1.05x | MODERATE 47/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 838.41 | 89.27 | +1.28% | 14.94x | 26160 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.003501 | 81.10 | +0.75% | 1.30x | 4753 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
