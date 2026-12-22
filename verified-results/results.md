# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T10:53:45.237188+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51038333420
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 23d556c6b37de90e1b99fd6d8dad5f907e2685cd (atomic ledger/results publication)
**Ledger generation:** 5007 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 578; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15656 | 92.616 | 92.616 | +6.01% | +0.55% | 0.73x | 9.0 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10163 | 86.864 | 89.602 | +5.44% | +0.60% | 0.43x | 6.9 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2598 | 85.669 | 77.255 | +8.66% | +1.17% | 1.26x | 11.6 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 42.33 | 78.589 | 59.056 | +1.61% | +0.91% | 4.87x | 4.7 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | HYPE/USD | 66.05 | 78.468 | 63.695 | +1.35% | -0.05% | 3.64x | 1.5 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 45568 | 72.885 | 63.859 | +1.27% | +0.29% | 1.76x | 0.0 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | TRX/USD | 0.27871 | 65.748 | 50.252 | +0.46% | +0.10% | 3.03x | 0.5 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | GEN/USD | 0.03366 | 63.212 | 59.657 | +10.07% | +1.59% | 0.56x | 44.7 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 92/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.72996 | 60.610 | 57.439 | +3.62% | +0.51% | 1.06x | 23.0 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | ZEC/USD | 616 | 55.888 | 62.281 | +1.11% | -0.15% | 0.43x | 1.0 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BCH/USD | 177.75 | 55.504 | 39.885 | +0.74% | +0.12% | 3.59x | 3.9 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 12 | CC/USD | 0.08354 | 55.222 | 63.261 | +4.09% | -1.61% | 1.00x | 6.0 | 2026-12-22T10:53:36.371279+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 72/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 92.616 | 0.15656 | +0.55% | 0.73x |
| 2 | ALGO/USD | 89.602 | 0.10163 | +0.60% | 0.43x |
| 3 | WLD/USD | 77.255 | 0.2598 | +1.17% | 1.26x |
| 4 | XBT/USD | 63.859 | 45568 | +0.29% | 1.76x |
| 5 | HYPE/USD | 63.695 | 66.05 | -0.05% | 3.64x |
| 6 | CC/USD | 63.261 | 0.08354 | -1.61% | 1.00x |
| 7 | ZEC/USD | 62.281 | 616 | -0.15% | 0.43x |
| 8 | GEN/USD | 59.657 | 0.03366 | +1.59% | 0.56x |
| 9 | LTC/USD | 59.056 | 42.33 | +0.91% | 4.87x |
| 10 | DGAI/USD | 57.439 | 0.72996 | +0.51% | 1.06x |
| 11 | TRX/USD | 50.252 | 0.27871 | +0.10% | 3.03x |
| 12 | BCH/USD | 39.885 | 177.75 | +0.12% | 3.59x |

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

- Persisted scans: 5007; predictions: 48739; observations: 3025251.
- Matured sampled outcomes across 1/6/24/48h: 142770; gap abstentions: 48812. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51038333420 · **Generation:** 5007 · **Legacy run:** 51038333420
**Main quote time:** 2026-12-22T10:53:45.237188+00:00 · **Legacy report time:** 2026-12-22T10:54:34.705137+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15656 | 92.62 | +0.55% | 0.73x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.10163 | 86.86 | +0.60% | 0.43x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 3 | WLD/USD ⭐ | 0.2598 | 85.67 | +1.17% | 1.26x | STRONG 83/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD ⭐ | 42.33 | 78.59 | +0.91% | 4.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | HYPE/USD | 66.05 | 78.47 | -0.05% | 3.64x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD ⭐ | 45568 | 72.89 | +0.29% | 1.76x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | TRX/USD ⭐ | 0.27871 | 65.75 | +0.10% | 3.03x | STRONG 88/100 | HIGH 55/100 | Watch |
| 8 | GEN/USD | 0.03366 | 63.21 | +1.59% | 0.56x | MODERATE 47/100 | EXTREME 92/100 | Do nothing |
| 9 | DGAI/USD ⭐ | 0.72996 | 60.61 | +0.51% | 1.06x | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |
| 10 | ZEC/USD | 616 | 55.89 | -0.15% | 0.43x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BCH/USD | 177.75 | 55.50 | +0.12% | 3.59x | STRONG 73/100 | HIGH 55/100 | Watch |
| 12 | CC/USD | 0.08354 | 55.22 | -1.61% | 1.00x | WEAK 38/100 | VERY_HIGH 72/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.73277 | 80.00 | +0.51% | 1.06x | 41925 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 2 | WLD/USD ⭐ | 0.26 | 79.37 | +1.17% | 1.26x | 5377 | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD ⭐ | 45580.8 | 71.41 | +0.29% | 1.76x | 159768 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 42.36 | 70.56 | +0.91% | 4.87x | 12143 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TRX/USD ⭐ | 0.278785 | 58.41 | +0.10% | 3.03x | 5821 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** WLD/USD, LTC/USD, XBT/USD, TRX/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
