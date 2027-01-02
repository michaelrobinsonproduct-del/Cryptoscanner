# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T11:00:35.636955+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53286985436
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a8c2c36e4652653065cb7ce805a02339c9c4a80b (atomic ledger/results publication)
**Ledger generation:** 6242 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.00356 | 65.122 | 54.571 | +0.99% | -0.53% | 2.32x | 5.6 | 2027-01-02T11:00:31.854044+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.07351 | 51.102 | 53.086 | +0.70% | -1.03% | 1.32x | 13.6 | 2027-01-02T11:00:31.854044+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 3 | CAP/USD | 0.089504 | 49.247 | 34.766 | +1.14% | -0.10% | 4.41x | 17.3 | 2027-01-02T11:00:31.854044+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.7574 | 40.242 | 39.104 | +0.93% | +0.09% | 1.07x | 24.2 | 2027-01-02T11:00:31.854044+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04134 | 36.001 | 45.372 | +1.42% | -0.05% | 0.09x | 2.4 | 2027-01-02T11:00:31.854044+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 54.571 | 0.00356 | -0.53% | 2.32x |
| 2 | STRK/USD | 53.086 | 0.07351 | -1.03% | 1.32x |
| 3 | NIGHT/USD | 45.372 | 0.04134 | -0.05% | 0.09x |
| 4 | DGAI/USD | 39.104 | 0.7574 | +0.09% | 1.07x |
| 5 | CAP/USD | 34.766 | 0.089504 | -0.10% | 4.41x |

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

- Persisted scans: 6242; predictions: 60441; observations: 3770091.
- Matured sampled outcomes across 1/6/24/48h: 189361; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53286985436 · **Generation:** 6242 · **Legacy run:** 53286985436
**Main quote time:** 2027-01-02T11:00:35.636955+00:00 · **Legacy report time:** 2027-01-02T11:01:18.132800+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.00356 | 65.12 | -0.53% | 2.32x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD | 0.07351 | 51.10 | -1.03% | 1.32x | WEAK 41/100 | VERY_HIGH 71/100 | Watch |
| 3 | CAP/USD | 0.089504 | 49.25 | -0.10% | 4.41x | MODERATE 50/100 | VERY_HIGH 72/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.7574 | 40.24 | +0.09% | 1.07x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 5 | NIGHT/USD | 0.04134 | 36.00 | -0.05% | 0.09x | WEAK 23/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.0168 | 66.61 | +1.15% | 1.17x | 1607 | MODERATE 53/100 | EXTREME 89/100 | Do nothing |
| 2 | XMR/USD | 388.86 | 46.57 | +0.77% | 4.80x | 6728 | STRONG 73/100 | HIGH 61/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.75742 | 42.58 | +0.09% | 1.07x | 40812 | MODERATE 51/100 | HIGH 68/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
