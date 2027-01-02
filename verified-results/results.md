# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T06:02:50.814544+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53256796467
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** aafdaffbb54cddc5c15dbdc89cd3241490b8dd99 (atomic ledger/results publication)
**Ledger generation:** 6222 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 146.1749 | 75.829 | 59.562 | +1.14% | +0.26% | 2.50x | 6.9 | 2027-01-02T06:02:47.107064+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.07464 | 65.375 | 57.468 | +2.25% | -0.30% | 1.94x | 24.1 | 2027-01-02T06:02:47.107064+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | MON/USD | 0.00903 | 46.087 | 46.663 | +2.50% | +0.44% | 0.72x | 11.1 | 2027-01-02T06:02:47.107064+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | US/USD | 0.002813 | 45.210 | 57.571 | +7.94% | -0.73% | 0.13x | 39.2 | 2027-01-02T06:02:47.107064+00:00 | Not calibrated | WEAK 13/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.088807 | 43.638 | 34.950 | +0.35% | +0.89% | 1.42x | 3.9 | 2027-01-02T06:02:47.107064+00:00 | Not calibrated | MODERATE 67/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 59.562 | 146.1749 | +0.26% | 2.50x |
| 2 | US/USD | 57.571 | 0.002813 | -0.73% | 0.13x |
| 3 | STRK/USD | 57.468 | 0.07464 | -0.30% | 1.94x |
| 4 | MON/USD | 46.663 | 0.00903 | +0.44% | 0.72x |
| 5 | CAP/USD | 34.950 | 0.088807 | +0.89% | 1.42x |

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

- Persisted scans: 6222; predictions: 60326; observations: 3757971.
- Matured sampled outcomes across 1/6/24/48h: 188698; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53256796467 · **Generation:** 6222 · **Legacy run:** 53256796467
**Main quote time:** 2027-01-02T06:02:50.814544+00:00 · **Legacy report time:** 2027-01-02T06:03:43.186762+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 146.1749 | 75.83 | +0.26% | 2.50x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD | 0.07464 | 65.38 | -0.30% | 1.94x | WEAK 43/100 | VERY_HIGH 73/100 | Watch |
| 3 | MON/USD | 0.00903 | 46.09 | +0.44% | 0.72x | MODERATE 48/100 | VERY_HIGH 81/100 | Watch |
| 4 | US/USD | 0.002813 | 45.21 | -0.73% | 0.13x | WEAK 13/100 | EXTREME 93/100 | Do nothing |
| 5 | CAP/USD ⭐ | 0.088807 | 43.64 | +0.89% | 1.42x | STRONG 77/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 146.1749 | 58.32 | +0.26% | 2.50x | 16520 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.088838 | 48.48 | +0.89% | 1.42x | 10865 | STRONG 79/100 | HIGH 60/100 | Watch |

**Same-run overlap:** TAO/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
