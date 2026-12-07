# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T01:42:48.180123+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47730442298
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6d985f37102a5c38530305b70406b1248383397b (atomic ledger/results publication)
**Ledger generation:** 3324 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04553 | 62.583 | 45.152 | +0.33% | +0.49% | 2.60x | 2.2 | 2026-12-07T01:42:42.228485+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ICNT/USD | 0.2835 | 57.794 | 42.096 | +2.98% | +1.18% | 1.98x | 24.7 | 2026-12-07T01:42:42.228485+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | XMR/USD | 299.48 | 53.150 | 53.589 | +0.42% | +0.45% | 0.73x | 8.7 | 2026-12-07T01:42:42.228485+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.52e-06 | 46.771 | 54.349 | +0.31% | +0.03% | 0.23x | 5.7 | 2026-12-07T01:42:42.228485+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LTC/USD | 34.85 | 45.404 | 55.561 | +0.49% | -0.80% | 0.38x | 5.7 | 2026-12-07T01:42:42.228485+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XPL/USD | 0.02367 | 45.128 | 39.783 | +1.07% | +0.81% | 1.13x | 4.2 | 2026-12-07T01:42:42.228485+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 7 | AVAX/USD | 5.676 | 40.727 | 42.011 | +0.32% | +0.35% | 0.69x | 5.3 | 2026-12-07T01:42:42.228485+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | W/USD | 0.007994 | 38.005 | 19.480 | +0.79% | +0.70% | 4.49x | 35.0 | 2026-12-07T01:42:42.228485+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | DCR/USD | 9.425 | 35.390 | 30.959 | +0.30% | -0.01% | 1.45x | 4.2 | 2026-12-07T01:42:42.228485+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | CAP/USD | 0.085509 | 23.201 | 32.182 | +0.61% | -0.19% | 0.19x | 6.1 | 2026-12-07T01:42:42.228485+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 55.561 | 34.85 | -0.80% | 0.38x |
| 2 | PEPE/USD | 54.349 | 3.52e-06 | +0.03% | 0.23x |
| 3 | XMR/USD | 53.589 | 299.48 | +0.45% | 0.73x |
| 4 | NIGHT/USD | 45.152 | 0.04553 | +0.49% | 2.60x |
| 5 | ICNT/USD | 42.096 | 0.2835 | +1.18% | 1.98x |
| 6 | AVAX/USD | 42.011 | 5.676 | +0.35% | 0.69x |
| 7 | XPL/USD | 39.783 | 0.02367 | +0.81% | 1.13x |
| 8 | CAP/USD | 32.182 | 0.085509 | -0.19% | 0.19x |
| 9 | DCR/USD | 30.959 | 9.425 | -0.01% | 1.45x |
| 10 | W/USD | 19.480 | 0.007994 | +0.70% | 4.49x |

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

- Persisted scans: 3324; predictions: 30819; observations: 2016056.
- Matured sampled outcomes across 1/6/24/48h: 86956; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 597 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47730442298 · **Generation:** 3324 · **Legacy run:** 47730442298
**Main quote time:** 2026-12-07T01:42:48.180123+00:00 · **Legacy report time:** 2026-12-07T01:43:27.994076+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04553 | 62.58 | +0.49% | 2.60x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | ICNT/USD ⭐ | 0.2835 | 57.79 | +1.18% | 1.98x | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 3 | XMR/USD | 299.48 | 53.15 | +0.45% | 0.73x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 4 | PEPE/USD | 3.52e-06 | 46.77 | +0.03% | 0.23x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 5 | LTC/USD | 34.85 | 45.40 | -0.80% | 0.38x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XPL/USD ⭐ | 0.02367 | 45.13 | +0.81% | 1.13x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 7 | AVAX/USD | 5.676 | 40.73 | +0.35% | 0.69x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | W/USD | 0.007994 | 38.00 | +0.70% | 4.49x | MODERATE 59/100 | VERY_HIGH 79/100 | Watch |
| 9 | DCR/USD | 9.425 | 35.39 | -0.01% | 1.45x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 10 | CAP/USD | 0.085509 | 23.20 | -0.19% | 0.19x | WEAK 17/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.2835 | 67.37 | +1.18% | 1.98x | 5786 | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.0456 | 44.15 | +0.49% | 2.60x | 23764 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | XPL/USD ⭐ | 0.02366 | 39.89 | +0.81% | 1.13x | 6025 | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** NIGHT/USD, ICNT/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
