# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T01:32:25.824430+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52425504634
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 05d9f7e338ffdfe2a75913eb940deecae6f5c151 (atomic ledger/results publication)
**Ledger generation:** 5736 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.217 | 64.368 | 58.501 | +1.36% | +0.01% | 1.58x | 12.1 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.08939 | 62.485 | 45.014 | +1.01% | +0.49% | 2.68x | 10.1 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Watch | WATCH |
| 3 | UNI/USD | 4.6696 | 60.835 | 42.797 | +0.70% | +0.61% | 3.05x | 6.0 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.041 | 51.862 | 43.476 | +0.39% | +0.89% | 1.39x | 4.9 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 177.862 | 51.762 | 53.510 | +0.36% | +0.74% | 0.45x | 8.1 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.23 | 51.757 | 56.807 | +0.46% | -0.03% | 0.51x | 2.9 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | AKT/USD | 0.3503 | 49.908 | 31.890 | +0.52% | +0.60% | 10.76x | 8.6 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.003522 | 48.279 | 49.747 | +0.80% | -0.14% | 0.92x | 11.4 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.10805 | 45.504 | 49.054 | +1.35% | -0.08% | 0.69x | 5.6 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | DRV/USD | 0.32922 | 45.292 | 31.595 | +0.38% | -0.26% | 3.40x | 4.0 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | FARTCOIN/USD | 0.06856 | 43.192 | 40.350 | +0.51% | +0.84% | 0.87x | 5.8 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PENDLE/USD | 1.029 | 42.944 | 23.081 | +0.29% | +0.97% | 6.91x | 19.4 | 2026-12-29T01:32:20.001742+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 58.501 | 37.217 | +0.01% | 1.58x |
| 2 | HYPE/USD | 56.807 | 69.23 | -0.03% | 0.51x |
| 3 | TAO/USD | 53.510 | 177.862 | +0.74% | 0.45x |
| 4 | PUMP/USD | 49.747 | 0.003522 | -0.14% | 0.92x |
| 5 | ALGO/USD | 49.054 | 0.10805 | -0.08% | 0.69x |
| 6 | CC/USD | 45.014 | 0.08939 | +0.49% | 2.68x |
| 7 | NIGHT/USD | 43.476 | 0.041 | +0.89% | 1.39x |
| 8 | UNI/USD | 42.797 | 4.6696 | +0.61% | 3.05x |
| 9 | FARTCOIN/USD | 40.350 | 0.06856 | +0.84% | 0.87x |
| 10 | AKT/USD | 31.890 | 0.3503 | +0.60% | 10.76x |
| 11 | DRV/USD | 31.595 | 0.32922 | -0.26% | 3.40x |
| 12 | PENDLE/USD | 23.081 | 1.029 | +0.97% | 6.91x |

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

- Persisted scans: 5736; predictions: 54959; observations: 3463902.
- Matured sampled outcomes across 1/6/24/48h: 167731; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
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

**Writer:** 52425504634 · **Generation:** 5736 · **Legacy run:** 52425504634
**Main quote time:** 2026-12-29T01:32:25.824430+00:00 · **Legacy report time:** 2026-12-29T01:32:52.836879+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 37.217 | 64.37 | +0.01% | 1.58x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 2 | CC/USD ⭐ | 0.08939 | 62.48 | +0.49% | 2.68x | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 3 | UNI/USD | 4.6696 | 60.84 | +0.61% | 3.05x | STRONG 85/100 | HIGH 55/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.041 | 51.86 | +0.89% | 1.39x | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD | 177.862 | 51.76 | +0.74% | 0.45x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | HYPE/USD | 69.23 | 51.76 | -0.03% | 0.51x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | AKT/USD | 0.3503 | 49.91 | +0.60% | 10.76x | STRONG 80/100 | HIGH 60/100 | Watch |
| 8 | PUMP/USD | 0.003522 | 48.28 | -0.14% | 0.92x | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | ALGO/USD | 0.10805 | 45.50 | -0.08% | 0.69x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | DRV/USD | 0.32922 | 45.29 | -0.26% | 3.40x | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |
| 11 | FARTCOIN/USD | 0.06856 | 43.19 | +0.84% | 0.87x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 12 | PENDLE/USD | 1.029 | 42.94 | +0.97% | 6.91x | STRONG 71/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08939 | 53.89 | +0.49% | 2.68x | 10784 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 2 | XLM/USD | 0.111813 | 52.59 | +0.72% | 6.58x | 8356 | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04098 | 48.37 | +0.89% | 1.39x | 28692 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
