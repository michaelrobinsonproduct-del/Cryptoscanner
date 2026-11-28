# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T19:32:28.583668+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46181436109
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 20f1057fb92e34f61702392ed84fef0800befd00 (atomic ledger/results publication)
**Ledger generation:** 2197 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05215 | 68.240 | 76.404 | +3.80% | -0.10% | 0.23x | 7.7 | 2026-11-28T19:32:23.830717+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | CC/USD | 0.07567 | 66.900 | 48.435 | +2.05% | +0.69% | 10.21x | 1.3 | 2026-11-28T19:32:23.830717+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 3 | MNT/USD | 0.3939 | 65.182 | 72.144 | +6.98% | -0.05% | 0.33x | 7.6 | 2026-11-28T19:32:23.830717+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | VVV/USD | 26.381 | 54.881 | 54.353 | +2.45% | -0.07% | 1.09x | 9.1 | 2026-11-28T19:32:23.830717+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XMR/USD | 422.76 | 54.282 | 66.295 | +3.80% | -1.78% | 0.69x | 30.7 | 2026-11-28T19:32:23.830717+00:00 | Not calibrated | WEAK 22/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.00112768 | 48.497 | 45.863 | +3.79% | +0.18% | 1.18x | 29.8 | 2026-11-28T19:32:23.830717+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.722 | 44.209 | 37.341 | +1.29% | +0.87% | 1.25x | 9.9 | 2026-11-28T19:32:23.830717+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SENT/USD | 0.024295 | 40.603 | 44.569 | +2.45% | +0.43% | 0.39x | 7.9 | 2026-11-28T19:32:23.830717+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | BCH/USD | 208.54 | 35.563 | 35.934 | +0.74% | +0.05% | 0.94x | 5.8 | 2026-11-28T19:32:23.830717+00:00 | Not calibrated | WEAK 38/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 76.404 | 0.05215 | -0.10% | 0.23x |
| 2 | MNT/USD | 72.144 | 0.3939 | -0.05% | 0.33x |
| 3 | XMR/USD | 66.295 | 422.76 | -1.78% | 0.69x |
| 4 | VVV/USD | 54.353 | 26.381 | -0.07% | 1.09x |
| 5 | CC/USD | 48.435 | 0.07567 | +0.69% | 10.21x |
| 6 | AKE/USD | 45.863 | 0.00112768 | +0.18% | 1.18x |
| 7 | SENT/USD | 44.569 | 0.024295 | +0.43% | 0.39x |
| 8 | PEARL/USD | 37.341 | 1.722 | +0.87% | 1.25x |
| 9 | BCH/USD | 35.934 | 208.54 | +0.05% | 0.94x |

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

- Persisted scans: 2197; predictions: 19402; observations: 1330444.
- Matured sampled outcomes across 1/6/24/48h: 47335; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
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

**Writer:** 46181436109 · **Generation:** 2197 · **Legacy run:** 46181436109
**Main quote time:** 2026-11-28T19:32:28.583668+00:00 · **Legacy report time:** 2026-11-28T19:33:05.983079+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05215 | 68.24 | -0.10% | 0.23x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 2 | CC/USD ⭐ | 0.07567 | 66.90 | +0.69% | 10.21x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 3 | MNT/USD | 0.3939 | 65.18 | -0.05% | 0.33x | WEAK 38/100 | EXTREME 88/100 | Do nothing |
| 4 | VVV/USD | 26.381 | 54.88 | -0.07% | 1.09x | WEAK 37/100 | HIGH 68/100 | Watch |
| 5 | XMR/USD | 422.76 | 54.28 | -1.78% | 0.69x | WEAK 22/100 | EXTREME 92/100 | Do nothing |
| 6 | AKE/USD ⭐ | 0.00112768 | 48.50 | +0.18% | 1.18x | MODERATE 49/100 | VERY_HIGH 79/100 | Watch |
| 7 | PEARL/USD ⭐ | 1.722 | 44.21 | +0.87% | 1.25x | MODERATE 67/100 | HIGH 60/100 | Watch |
| 8 | SENT/USD | 0.024295 | 40.60 | +0.43% | 0.39x | MODERATE 50/100 | VERY_HIGH 82/100 | Watch |
| 9 | BCH/USD | 208.54 | 35.56 | +0.05% | 0.94x | WEAK 38/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07577 | 73.51 | +0.69% | 10.21x | 4956 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | AKE/USD ⭐ | 0.00112768 | 71.27 | +0.18% | 1.18x | 5990 | MODERATE 61/100 | VERY_HIGH 79/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.722 | 43.09 | +0.87% | 1.25x | 3556 | MODERATE 57/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** CC/USD, AKE/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
