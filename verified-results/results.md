# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T08:07:17.340649+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48740869347
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e766e81c05d2f3896fd23d662a65dcaeb08422c7 (atomic ledger/results publication)
**Ledger generation:** 3774 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10053 | 72.621 | 79.301 | +4.11% | -0.42% | 0.54x | 9.0 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | XLM/USD | 0.12149 | 71.098 | 74.170 | +3.58% | +0.91% | 0.24x | 8.8 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | GBP/USD | 1.29375 | 63.211 | 56.613 | +0.26% | -0.06% | 1.69x | 0.4 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SENT/USD | 0.023868 | 60.893 | 46.532 | +2.83% | +0.76% | 2.05x | 8.4 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Watch | WATCH |
| 5 | XAUT/USD | 3690.5 | 57.516 | 41.224 | +0.91% | +0.26% | 26.50x | 0.3 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 6 | CAP/USD | 0.103099 | 55.785 | 55.594 | +2.78% | -0.15% | 1.09x | 6.1 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 7 | AUD/USD | 0.65127 | 52.381 | 38.804 | +0.35% | -0.06% | 2.39x | 2.8 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 8 | TRX/USD | 0.2692 | 44.020 | 41.733 | +0.34% | +0.03% | 1.21x | 1.6 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PAXG/USD | 3686.77 | 38.525 | 44.518 | +1.05% | +0.29% | 0.26x | 1.4 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4802 | 35.981 | 35.961 | +0.97% | +0.29% | 0.86x | 8.1 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 11 | AKE/USD | 0.00054071 | 31.226 | 25.164 | +1.54% | -0.68% | 1.95x | 34.4 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | WEAK 26/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | PIEVERSE/USD | 4.445 | 20.058 | 30.295 | +1.44% | -1.26% | 0.60x | 25.9 | 2026-12-11T08:07:10.213413+00:00 | Not calibrated | WEAK 5/100 | EXTREME 97/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 79.301 | 0.10053 | -0.42% | 0.54x |
| 2 | XLM/USD | 74.170 | 0.12149 | +0.91% | 0.24x |
| 3 | GBP/USD | 56.613 | 1.29375 | -0.06% | 1.69x |
| 4 | CAP/USD | 55.594 | 0.103099 | -0.15% | 1.09x |
| 5 | SENT/USD | 46.532 | 0.023868 | +0.76% | 2.05x |
| 6 | PAXG/USD | 44.518 | 3686.77 | +0.29% | 0.26x |
| 7 | TRX/USD | 41.733 | 0.2692 | +0.03% | 1.21x |
| 8 | XAUT/USD | 41.224 | 3690.5 | +0.26% | 26.50x |
| 9 | AUD/USD | 38.804 | 0.65127 | -0.06% | 2.39x |
| 10 | PEARL/USD | 35.961 | 1.4802 | +0.29% | 0.86x |
| 11 | PIEVERSE/USD | 30.295 | 4.445 | -1.26% | 0.60x |
| 12 | AKE/USD | 25.164 | 0.00054071 | -0.68% | 1.95x |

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

- Persisted scans: 3774; predictions: 35539; observations: 2284642.
- Matured sampled outcomes across 1/6/24/48h: 101224; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 690 (sampled only; not a success-rate estimate).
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

**Writer:** 48740869347 · **Generation:** 3774 · **Legacy run:** 48740869347
**Main quote time:** 2026-12-11T08:07:17.340649+00:00 · **Legacy report time:** 2026-12-11T08:08:09.803122+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10053 | 72.62 | -0.42% | 0.54x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 2 | XLM/USD | 0.12149 | 71.10 | +0.91% | 0.24x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | GBP/USD | 1.29375 | 63.21 | -0.06% | 1.69x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 4 | SENT/USD ⭐ | 0.023868 | 60.89 | +0.76% | 2.05x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 5 | XAUT/USD ⭐ | 3690.5 | 57.52 | +0.26% | 26.50x | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 6 | CAP/USD | 0.103099 | 55.78 | -0.15% | 1.09x | WEAK 38/100 | HIGH 68/100 | Watch |
| 7 | AUD/USD | 0.65127 | 52.38 | -0.06% | 2.39x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 8 | TRX/USD | 0.2692 | 44.02 | +0.03% | 1.21x | MODERATE 47/100 | HIGH 62/100 | Watch |
| 9 | PAXG/USD | 3686.77 | 38.52 | +0.29% | 0.26x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEARL/USD | 1.4802 | 35.98 | +0.29% | 0.86x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 11 | AKE/USD | 0.00054071 | 31.23 | -0.68% | 1.95x | WEAK 26/100 | EXTREME 85/100 | Do nothing |
| 12 | PIEVERSE/USD | 4.445 | 20.06 | -1.26% | 0.60x | WEAK 5/100 | EXTREME 97/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.023876 | 63.47 | +0.76% | 2.05x | 3603 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 2 | XAUT/USD ⭐ | 3690.5 | 59.17 | +0.26% | 26.50x | 2750 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 3 | LTC/USD | 36.16 | 59.13 | +0.11% | 3.33x | 14535 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SENT/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
