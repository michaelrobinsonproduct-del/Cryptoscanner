# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T18:10:41.514732+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51825218887
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bcdfc08f0698521b65c9695430e9dd0ade9a1645 (atomic ledger/results publication)
**Ledger generation:** 5399 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.7121 | 85.424 | 84.916 | +8.18% | +0.15% | 0.97x | 8.0 | 2026-12-25T18:10:33.683430+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 2 | CAP/USD | 0.103213 | 77.930 | 68.028 | +7.68% | +1.83% | 1.07x | 31.1 | 2026-12-25T18:10:33.683430+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03778 | 66.142 | 65.237 | +4.05% | -0.13% | 1.16x | 2.6 | 2026-12-25T18:10:33.683430+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XMR/USD | 393.16 | 64.363 | 68.855 | +2.34% | -0.13% | 0.61x | 5.1 | 2026-12-25T18:10:33.683430+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | CC/USD | 0.08577 | 61.330 | 65.948 | +3.96% | -0.09% | 0.58x | 1.2 | 2026-12-25T18:10:33.683430+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1570.91 | 59.786 | 59.678 | +0.67% | +0.13% | 0.95x | 0.1 | 2026-12-25T18:10:33.683430+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 49375.6 | 55.989 | 57.731 | +0.39% | +0.09% | 0.78x | 0.0 | 2026-12-25T18:10:33.683430+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 8 | BNB/USD | 465.22 | 37.685 | 37.248 | +0.39% | +0.14% | 0.97x | 1.7 | 2026-12-25T18:10:33.683430+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4543 | 31.779 | 38.398 | +0.61% | -0.20% | 0.44x | 4.8 | 2026-12-25T18:10:33.683430+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 84.916 | 0.7121 | +0.15% | 0.97x |
| 2 | XMR/USD | 68.855 | 393.16 | -0.13% | 0.61x |
| 3 | CAP/USD | 68.028 | 0.103213 | +1.83% | 1.07x |
| 4 | CC/USD | 65.948 | 0.08577 | -0.09% | 0.58x |
| 5 | NIGHT/USD | 65.237 | 0.03778 | -0.13% | 1.16x |
| 6 | ETH/USD | 59.678 | 1570.91 | +0.13% | 0.95x |
| 7 | XBT/USD | 57.731 | 49375.6 | +0.09% | 0.78x |
| 8 | PEARL/USD | 38.398 | 1.4543 | -0.20% | 0.44x |
| 9 | BNB/USD | 37.248 | 465.22 | +0.14% | 0.97x |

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

- Persisted scans: 5399; predictions: 52469; observations: 3260407.
- Matured sampled outcomes across 1/6/24/48h: 156430; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51825218887 · **Generation:** 5399 · **Legacy run:** 51825218887
**Main quote time:** 2026-12-25T18:10:41.514732+00:00 · **Legacy report time:** 2026-12-25T18:11:03.480535+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.7121 | 85.42 | +0.15% | 0.97x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 2 | CAP/USD ⭐ | 0.103213 | 77.93 | +1.83% | 1.07x | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 3 | NIGHT/USD | 0.03778 | 66.14 | -0.13% | 1.16x | WEAK 43/100 | HIGH 68/100 | Watch |
| 4 | XMR/USD | 393.16 | 64.36 | -0.13% | 0.61x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 5 | CC/USD | 0.08577 | 61.33 | -0.09% | 0.58x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1570.91 | 59.79 | +0.13% | 0.95x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD | 49375.6 | 55.99 | +0.09% | 0.78x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 8 | BNB/USD | 465.22 | 37.69 | +0.14% | 0.97x | WEAK 39/100 | HIGH 67/100 | Watch |
| 9 | PEARL/USD | 1.4543 | 31.78 | -0.20% | 0.44x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.102617 | 80.92 | +1.83% | 1.07x | 10313 | STRONG 80/100 | HIGH 68/100 | Watch |
| 2 | FIGHT/USD | 0.02262 | 75.01 | +1.98% | 32.84x | 2010 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
