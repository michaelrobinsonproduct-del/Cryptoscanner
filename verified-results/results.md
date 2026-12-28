# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T20:57:52.736480+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52383595630
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c4dc3e6ba9b43475856fd9d9fe5589d4b757031b (atomic ledger/results publication)
**Ledger generation:** 5709 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 35.86 | 93.819 | 94.975 | +11.41% | -0.83% | 1.30x | 10.0 | 2026-12-28T20:57:48.012359+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 2 | MON/USD | 0.00924 | 60.249 | 70.232 | +5.24% | -0.65% | 0.32x | 10.8 | 2026-12-28T20:57:48.012359+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | ZEC/USD | 810.06 | 59.910 | 65.471 | +1.88% | -0.33% | 0.61x | 5.4 | 2026-12-28T20:57:48.012359+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.3724 | 54.277 | 47.690 | +2.11% | +0.56% | 1.38x | 5.8 | 2026-12-28T20:57:48.012359+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10486 | 45.848 | 56.167 | +2.59% | -0.40% | 0.17x | 10.5 | 2026-12-28T20:57:48.012359+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.03946 | 40.574 | 46.903 | +0.71% | -0.10% | 0.42x | 2.5 | 2026-12-28T20:57:48.012359+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | DGAI/USD | 0.71502 | 32.031 | 31.554 | +0.30% | -0.23% | 1.16x | 27.7 | 2026-12-28T20:57:48.012359+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | GWEI/USD | 0.016617 | 28.862 | 25.599 | +0.62% | -0.33% | 1.49x | 21.1 | 2026-12-28T20:57:48.012359+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 78/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.975 | 35.86 | -0.83% | 1.30x |
| 2 | MON/USD | 70.232 | 0.00924 | -0.65% | 0.32x |
| 3 | ZEC/USD | 65.471 | 810.06 | -0.33% | 0.61x |
| 4 | ALGO/USD | 56.167 | 0.10486 | -0.40% | 0.17x |
| 5 | PEARL/USD | 47.690 | 1.3724 | +0.56% | 1.38x |
| 6 | NIGHT/USD | 46.903 | 0.03946 | -0.10% | 0.42x |
| 7 | DGAI/USD | 31.554 | 0.71502 | -0.23% | 1.16x |
| 8 | GWEI/USD | 25.599 | 0.016617 | -0.33% | 1.49x |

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

- Persisted scans: 5709; predictions: 54706; observations: 3447573.
- Matured sampled outcomes across 1/6/24/48h: 167080; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52383595630 · **Generation:** 5709 · **Legacy run:** 52383595630
**Main quote time:** 2026-12-28T20:57:52.736480+00:00 · **Legacy report time:** 2026-12-28T20:58:28.873179+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 35.86 | 93.82 | -0.83% | 1.30x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 2 | MON/USD | 0.00924 | 60.25 | -0.65% | 0.32x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | ZEC/USD | 810.06 | 59.91 | -0.33% | 0.61x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.3724 | 54.28 | +0.56% | 1.38x | STRONG 82/100 | HIGH 60/100 | Watch |
| 5 | ALGO/USD | 0.10486 | 45.85 | -0.40% | 0.17x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | NIGHT/USD | 0.03946 | 40.57 | -0.10% | 0.42x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | DGAI/USD | 0.71502 | 32.03 | -0.23% | 1.16x | WEAK 16/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | GWEI/USD | 0.016617 | 28.86 | -0.33% | 1.49x | WEAK 24/100 | VERY_HIGH 78/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD ⭐ | 1.3725 | 57.41 | +0.56% | 1.38x | 12125 | STRONG 84/100 | HIGH 60/100 | Watch |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
