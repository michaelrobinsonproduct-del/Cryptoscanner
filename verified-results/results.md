# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T07:26:51.140138+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51274022720
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5d1467f7804fbfd85b19edcf4b80cce0e073b34f (atomic ledger/results publication)
**Ledger generation:** 5124 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.792 | 70.715 | 55.530 | +0.78% | +0.04% | 4.29x | 9.4 | 2026-12-23T07:26:47.428748+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15722 | 61.541 | 38.777 | +0.26% | +1.59% | 2.48x | 16.5 | 2026-12-23T07:26:47.428748+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TRX/USD | 0.283768 | 57.228 | 43.330 | +0.28% | -0.22% | 3.82x | 1.9 | 2026-12-23T07:26:47.428748+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.4896 | 43.230 | 38.139 | +0.64% | +0.07% | 1.48x | 7.4 | 2026-12-23T07:26:47.428748+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 5 | MON/USD | 0.00808 | 39.584 | 40.040 | +1.13% | -0.25% | 1.08x | 12.4 | 2026-12-23T07:26:47.428748+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | JTO/USD | 0.1496 | 39.563 | 37.245 | +1.53% | +0.92% | 0.77x | 9.4 | 2026-12-23T07:26:47.428748+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 3.9997 | 38.845 | 20.725 | +0.31% | +0.62% | 3.02x | 27.5 | 2026-12-23T07:26:47.428748+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 55.530 | 29.792 | +0.04% | 4.29x |
| 2 | TRX/USD | 43.330 | 0.283768 | -0.22% | 3.82x |
| 3 | MON/USD | 40.040 | 0.00808 | -0.25% | 1.08x |
| 4 | ONDO/USD | 38.777 | 0.15722 | +1.59% | 2.48x |
| 5 | PEARL/USD | 38.139 | 1.4896 | +0.07% | 1.48x |
| 6 | JTO/USD | 37.245 | 0.1496 | +0.92% | 0.77x |
| 7 | PIEVERSE/USD | 20.725 | 3.9997 | +0.62% | 3.02x |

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

- Persisted scans: 5124; predictions: 49739; observations: 3094776.
- Matured sampled outcomes across 1/6/24/48h: 146055; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1031 (sampled only; not a success-rate estimate).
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

**Writer:** 51274022720 · **Generation:** 5124 · **Legacy run:** 51274022720
**Main quote time:** 2026-12-23T07:26:51.140138+00:00 · **Legacy report time:** 2026-12-23T07:27:42.514135+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.792 | 70.72 | +0.04% | 4.29x | STRONG 80/100 | HIGH 55/100 | Watch |
| 2 | ONDO/USD | 0.15722 | 61.54 | +1.59% | 2.48x | STRONG 81/100 | HIGH 61/100 | Watch |
| 3 | TRX/USD | 0.283768 | 57.23 | -0.22% | 3.82x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.4896 | 43.23 | +0.07% | 1.48x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 5 | MON/USD | 0.00808 | 39.58 | -0.25% | 1.08x | WEAK 25/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | JTO/USD | 0.1496 | 39.56 | +0.92% | 0.77x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 7 | PIEVERSE/USD ⭐ | 3.9997 | 38.84 | +0.62% | 3.02x | STRONG 74/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.4908 | 38.75 | +0.07% | 1.48x | 8961 | MODERATE 64/100 | HIGH 55/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.9997 | 31.42 | +0.62% | 3.02x | 1978 | STRONG 71/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** PEARL/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
