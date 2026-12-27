# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T07:06:04.255648+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52072103547
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5bd2a0269b64a8f212057817fe63584d71832a0a (atomic ledger/results publication)
**Ledger generation:** 5549 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1584.69 | 74.572 | 57.883 | +0.42% | +0.34% | 16.14x | 0.1 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.06691 | 73.917 | 78.451 | +9.67% | -0.21% | 0.65x | 9.0 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10883 | 70.262 | 54.663 | +2.52% | +0.12% | 3.78x | 7.3 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SOL/USD | 60.17 | 58.023 | 57.089 | +0.42% | +0.28% | 0.95x | 1.7 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZEC/USD | 810.88 | 57.558 | 60.443 | +0.90% | +0.25% | 0.59x | 1.7 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03933 | 57.383 | 52.331 | +2.58% | +0.67% | 1.17x | 10.2 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.70041 | 56.009 | 48.577 | +1.64% | +1.33% | 1.08x | 12.3 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ADA/USD | 0.12768 | 54.412 | 37.000 | +0.54% | +0.48% | 2.93x | 7.0 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | DOT/USD | 0.5434 | 52.061 | 35.959 | +0.46% | +0.37% | 2.43x | 1.8 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 10 | INJ/USD | 5.199 | 49.423 | 33.460 | +0.42% | +0.19% | 3.62x | 7.7 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 11 | RIVER/USD | 1.2478 | 47.018 | 49.755 | +3.12% | -0.09% | 0.77x | 8.8 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | UNI/USD | 4.5928 | 46.362 | 44.801 | +1.07% | +0.30% | 1.01x | 4.6 | 2026-12-27T07:05:58.164702+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 78.451 | 0.06691 | -0.21% | 0.65x |
| 2 | ZEC/USD | 60.443 | 810.88 | +0.25% | 0.59x |
| 3 | ETH/USD | 57.883 | 1584.69 | +0.34% | 16.14x |
| 4 | SOL/USD | 57.089 | 60.17 | +0.28% | 0.95x |
| 5 | ALGO/USD | 54.663 | 0.10883 | +0.12% | 3.78x |
| 6 | NIGHT/USD | 52.331 | 0.03933 | +0.67% | 1.17x |
| 7 | RIVER/USD | 49.755 | 1.2478 | -0.09% | 0.77x |
| 8 | DGAI/USD | 48.577 | 0.70041 | +1.33% | 1.08x |
| 9 | UNI/USD | 44.801 | 4.5928 | +0.30% | 1.01x |
| 10 | ADA/USD | 37.000 | 0.12768 | +0.48% | 2.93x |
| 11 | DOT/USD | 35.959 | 0.5434 | +0.37% | 2.43x |
| 12 | INJ/USD | 33.460 | 5.199 | +0.19% | 3.62x |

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

- Persisted scans: 5549; predictions: 53464; observations: 3350891.
- Matured sampled outcomes across 1/6/24/48h: 162152; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52072103547 · **Generation:** 5549 · **Legacy run:** 52072103547
**Main quote time:** 2026-12-27T07:06:04.255648+00:00 · **Legacy report time:** 2026-12-27T07:06:30.457731+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1584.69 | 74.57 | +0.34% | 16.14x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD | 0.06691 | 73.92 | -0.21% | 0.65x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10883 | 70.26 | +0.12% | 3.78x | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD | 60.17 | 58.02 | +0.28% | 0.95x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD | 810.88 | 57.56 | +0.25% | 0.59x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 6 | NIGHT/USD ⭐ | 0.03933 | 57.38 | +0.67% | 1.17x | MODERATE 69/100 | HIGH 68/100 | Watch |
| 7 | DGAI/USD ⭐ | 0.70041 | 56.01 | +1.33% | 1.08x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 8 | ADA/USD | 0.12768 | 54.41 | +0.48% | 2.93x | STRONG 82/100 | HIGH 55/100 | Watch |
| 9 | DOT/USD | 0.5434 | 52.06 | +0.37% | 2.43x | STRONG 81/100 | HIGH 60/100 | Watch |
| 10 | INJ/USD | 5.199 | 49.42 | +0.19% | 3.62x | STRONG 70/100 | HIGH 60/100 | Watch |
| 11 | RIVER/USD | 1.2478 | 47.02 | -0.09% | 0.77x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | UNI/USD ⭐ | 4.5928 | 46.36 | +0.30% | 1.01x | MODERATE 68/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10887 | 69.58 | +0.12% | 3.78x | 4494 | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1584.26 | 65.56 | +0.34% | 16.14x | 28657 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03926 | 63.89 | +0.67% | 1.17x | 24039 | STRONG 77/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD | 49370.4 | 62.49 | +0.26% | 5.89x | 109826 | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.70035 | 53.84 | +1.33% | 1.08x | 36459 | STRONG 72/100 | HIGH 62/100 | Watch |
| 6 | UNI/USD ⭐ | 4.5928 | 43.93 | +0.30% | 1.01x | 3797 | MODERATE 67/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD, ALGO/USD, NIGHT/USD, DGAI/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
