# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T04:36:15.076405+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52056938614
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8600f64aaccd5f6622ab12f06df26f6f68732dbf (atomic ledger/results publication)
**Ledger generation:** 5539 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03952 | 56.844 | 58.629 | +3.08% | +0.03% | 0.81x | 2.5 | 2026-12-27T04:36:09.552153+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 2 | CAP/USD | 0.108605 | 52.643 | 35.948 | +0.36% | +0.34% | 12.57x | 1.8 | 2026-12-27T04:36:09.552153+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 3 | ZEC/USD | 805.65 | 50.164 | 54.330 | +0.25% | -0.15% | 0.66x | 4.8 | 2026-12-27T04:36:09.552153+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | DGAI/USD | 0.69736 | 41.571 | 37.493 | +1.20% | +0.84% | 0.99x | 28.5 | 2026-12-27T04:36:09.552153+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | GWEI/USD | 0.016969 | 37.553 | 42.542 | +3.44% | -0.81% | 0.91x | 26.6 | 2026-12-27T04:36:09.552153+00:00 | Not calibrated | WEAK 14/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | STRK/USD | 0.06141 | 30.532 | 36.267 | +0.66% | +0.56% | 0.15x | 8.1 | 2026-12-27T04:36:09.552153+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 58.629 | 0.03952 | +0.03% | 0.81x |
| 2 | ZEC/USD | 54.330 | 805.65 | -0.15% | 0.66x |
| 3 | GWEI/USD | 42.542 | 0.016969 | -0.81% | 0.91x |
| 4 | DGAI/USD | 37.493 | 0.69736 | +0.84% | 0.99x |
| 5 | STRK/USD | 36.267 | 0.06141 | +0.56% | 0.15x |
| 6 | CAP/USD | 35.948 | 0.108605 | +0.34% | 12.57x |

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

- Persisted scans: 5539; predictions: 53387; observations: 3344852.
- Matured sampled outcomes across 1/6/24/48h: 161889; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 52056938614 · **Generation:** 5539 · **Legacy run:** 52056938614
**Main quote time:** 2026-12-27T04:36:15.076405+00:00 · **Legacy report time:** 2026-12-27T04:36:43.310073+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03952 | 56.84 | +0.03% | 0.81x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 2 | CAP/USD ⭐ | 0.108605 | 52.64 | +0.34% | 12.57x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 3 | ZEC/USD | 805.65 | 50.16 | -0.15% | 0.66x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | DGAI/USD | 0.69736 | 41.57 | +0.84% | 0.99x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 5 | GWEI/USD | 0.016969 | 37.55 | -0.81% | 0.91x | WEAK 14/100 | EXTREME 85/100 | Do nothing |
| 6 | STRK/USD | 0.06141 | 30.53 | +0.56% | 0.15x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.108605 | 40.78 | +0.34% | 12.57x | 4822 | STRONG 85/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
