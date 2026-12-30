# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T21:23:31.446058+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52841234039
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9d870ed25fcc1c1251c1bd5a27f3d8411dcd69c2 (atomic ledger/results publication)
**Ledger generation:** 5984 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 947.58 | 102.722 | 97.415 | +9.57% | -0.91% | 1.99x | 5.2 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.09527 | 97.736 | 98.414 | +6.35% | +0.46% | 0.70x | 2.1 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | UNI/USD | 4.7656 | 94.090 | 90.910 | +5.59% | +0.71% | 0.97x | 6.5 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5104 | 92.421 | 96.215 | +10.13% | +0.02% | 0.61x | 7.6 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04206 | 71.400 | 75.254 | +3.06% | +0.21% | 0.51x | 2.4 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1558.48 | 71.197 | 65.125 | +1.45% | +0.22% | 1.50x | 0.1 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | LIGHTER/USD | 2.347 | 70.616 | 80.347 | +6.73% | -0.55% | 0.30x | 12.8 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | XBT/USD | 48441.9 | 60.321 | 61.096 | +0.87% | +0.38% | 0.73x | 0.0 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.818e-06 | 59.410 | 45.566 | +1.33% | +0.05% | 2.36x | 5.2 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 10 | TON/USD | 0.69 | 48.988 | 31.077 | +0.88% | +0.58% | 3.41x | 14.5 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | STRONG 74/100 | HIGH 66/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5233 | 45.795 | 40.390 | +0.96% | +0.36% | 1.36x | 5.7 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 12 | PEARL/USD | 1.428 | 44.109 | 46.281 | +1.95% | +0.19% | 0.69x | 5.6 | 2026-12-30T21:23:23.127291+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.414 | 0.09527 | +0.46% | 0.70x |
| 2 | ZEC/USD | 97.415 | 947.58 | -0.91% | 1.99x |
| 3 | NEAR/USD | 96.215 | 2.5104 | +0.02% | 0.61x |
| 4 | UNI/USD | 90.910 | 4.7656 | +0.71% | 0.97x |
| 5 | LIGHTER/USD | 80.347 | 2.347 | -0.55% | 0.30x |
| 6 | NIGHT/USD | 75.254 | 0.04206 | +0.21% | 0.51x |
| 7 | ETH/USD | 65.125 | 1558.48 | +0.22% | 1.50x |
| 8 | XBT/USD | 61.096 | 48441.9 | +0.38% | 0.73x |
| 9 | PEARL/USD | 46.281 | 1.428 | +0.19% | 0.69x |
| 10 | PEPE/USD | 45.566 | 3.818e-06 | +0.05% | 2.36x |
| 11 | DOT/USD | 40.390 | 0.5233 | +0.36% | 1.36x |
| 12 | TON/USD | 31.077 | 0.69 | +0.58% | 3.41x |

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

- Persisted scans: 5984; predictions: 57834; observations: 3613841.
- Matured sampled outcomes across 1/6/24/48h: 176721; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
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

**Writer:** 52841234039 · **Generation:** 5984 · **Legacy run:** 52841234039
**Main quote time:** 2026-12-30T21:23:31.446058+00:00 · **Legacy report time:** 2026-12-30T21:24:04.716654+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 947.58 | 102.72 | -0.91% | 1.99x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | CC/USD | 0.09527 | 97.74 | +0.46% | 0.70x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 3 | UNI/USD | 4.7656 | 94.09 | +0.71% | 0.97x | STRONG 77/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD | 2.5104 | 92.42 | +0.02% | 0.61x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 5 | NIGHT/USD | 0.04206 | 71.40 | +0.21% | 0.51x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD ⭐ | 1558.48 | 71.20 | +0.22% | 1.50x | STRONG 91/100 | HIGH 55/100 | Watch |
| 7 | LIGHTER/USD | 2.347 | 70.62 | -0.55% | 0.30x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 8 | XBT/USD | 48441.9 | 60.32 | +0.38% | 0.73x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 3.818e-06 | 59.41 | +0.05% | 2.36x | STRONG 75/100 | HIGH 55/100 | Watch |
| 10 | TON/USD | 0.69 | 48.99 | +0.58% | 3.41x | STRONG 74/100 | HIGH 66/100 | Watch |
| 11 | DOT/USD | 0.5233 | 45.80 | +0.36% | 1.36x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 12 | PEARL/USD | 1.428 | 44.11 | +0.19% | 0.69x | WEAK 42/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1219 | 77.94 | +0.16% | 1.50x | 4231 | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD ⭐ | 1559.26 | 70.24 | +0.22% | 1.50x | 39757 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
