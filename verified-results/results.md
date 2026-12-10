# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T11:10:02.007147+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48531169525
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 619f524662cc67df54a01db894096c7b0cdfd530 (atomic ledger/results publication)
**Ledger generation:** 3668 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 577; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 802.86 | 81.001 | 58.691 | +1.03% | +1.90% | 2.28x | 7.0 | 2026-12-10T11:09:55.778662+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | AAVE/USD | 93.5 | 73.925 | 57.092 | +0.91% | +0.37% | 9.39x | 2.1 | 2026-12-10T11:09:55.778662+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 25.847 | 66.043 | 72.473 | +3.99% | +0.39% | 0.16x | 18.6 | 2026-12-10T11:09:55.778662+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XDC/USD | 0.02443 | 53.406 | 39.430 | +2.09% | -0.20% | 11.22x | 16.4 | 2026-12-10T11:09:55.778662+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | FET/USD | 0.0879 | 45.558 | 40.116 | +1.15% | +0.00% | 1.54x | 22.7 | 2026-12-10T11:09:55.778662+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 6 | PEARL/USD | 1.4828 | 44.898 | 46.829 | +3.07% | +0.58% | 0.52x | 14.9 | 2026-12-10T11:09:55.778662+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5414 | 41.653 | 47.487 | +0.54% | +0.06% | 0.39x | 9.2 | 2026-12-10T11:09:55.778662+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 72.473 | 25.847 | +0.39% | 0.16x |
| 2 | ZEC/USD | 58.691 | 802.86 | +1.90% | 2.28x |
| 3 | AAVE/USD | 57.092 | 93.5 | +0.37% | 9.39x |
| 4 | DOT/USD | 47.487 | 0.5414 | +0.06% | 0.39x |
| 5 | PEARL/USD | 46.829 | 1.4828 | +0.58% | 0.52x |
| 6 | FET/USD | 40.116 | 0.0879 | +0.00% | 1.54x |
| 7 | XDC/USD | 39.430 | 0.02443 | -0.20% | 11.22x |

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

- Persisted scans: 3668; predictions: 34440; observations: 2222027.
- Matured sampled outcomes across 1/6/24/48h: 97132; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48531169525 · **Generation:** 3668 · **Legacy run:** 48531169525
**Main quote time:** 2026-12-10T11:10:02.007147+00:00 · **Legacy report time:** 2026-12-10T11:10:42.863696+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 802.86 | 81.00 | +1.90% | 2.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AAVE/USD ⭐ | 93.5 | 73.93 | +0.37% | 9.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 25.847 | 66.04 | +0.39% | 0.16x | MODERATE 68/100 | VERY_HIGH 76/100 | Watch |
| 4 | XDC/USD ⭐ | 0.02443 | 53.41 | -0.20% | 11.22x | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |
| 5 | FET/USD ⭐ | 0.0879 | 45.56 | +0.00% | 1.54x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 6 | PEARL/USD | 1.4828 | 44.90 | +0.58% | 0.52x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 7 | DOT/USD | 0.5414 | 41.65 | +0.06% | 0.39x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.879 | 93.47 | +1.28% | 2.31x | 11296 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 802.38 | 63.33 | +2.17% | 2.80x | 30704 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | XDC/USD ⭐ | 0.02442 | 57.74 | +0.45% | 14.47x | 4045 | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 4 | AAVE/USD ⭐ | 93.6 | 56.15 | +0.28% | 19.43x | 7411 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 5 | FET/USD ⭐ | 0.0882 | 51.41 | +0.11% | 1.76x | 6635 | MODERATE 61/100 | HIGH 67/100 | Watch |
| 6 | TAO/USD | 150.4544 | 48.09 | +0.50% | 2.58x | 9510 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, AAVE/USD, VVV/USD, XDC/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
