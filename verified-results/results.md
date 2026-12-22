# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T03:53:11.369031+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50966508595
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 051f8807de77bdd15dfb9c54a9c6cb900051002b (atomic ledger/results publication)
**Ledger generation:** 4966 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BCH/USD | 183.95 | 80.529 | 63.291 | +4.25% | +0.45% | 56.81x | 8.2 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1507.3 | 73.436 | 65.110 | +1.45% | -0.03% | 1.85x | 0.1 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 29.948 | 68.745 | 72.527 | +2.89% | -0.28% | 0.76x | 5.3 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XLM/USD | 0.11196 | 67.158 | 52.024 | +0.51% | +0.03% | 3.18x | 0.1 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 45820.3 | 64.848 | 67.784 | +1.83% | +0.34% | 0.54x | 0.0 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.15105 | 64.345 | 64.345 | +2.28% | -1.73% | 1.86x | 13.3 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 7 | DGAI/USD | 0.72467 | 60.612 | 55.429 | +2.87% | +0.99% | 1.02x | 16.0 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ZEC/USD | 618.94 | 54.462 | 64.609 | +1.59% | -0.43% | 0.20x | 3.1 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.75568 | 52.672 | 56.838 | +0.27% | -0.04% | 0.60x | 0.1 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | LTC/USD | 41.89 | 51.446 | 55.403 | +0.55% | -0.26% | 0.74x | 2.4 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | LINK/USD | 7.72669 | 50.955 | 44.790 | +0.46% | -0.17% | 1.70x | 2.3 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.09725 | 47.584 | 56.619 | +0.89% | -0.33% | 0.26x | 9.3 | 2026-12-22T03:53:04.216681+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 72.527 | 29.948 | -0.28% | 0.76x |
| 2 | XBT/USD | 67.784 | 45820.3 | +0.34% | 0.54x |
| 3 | ETH/USD | 65.110 | 1507.3 | -0.03% | 1.85x |
| 4 | ZEC/USD | 64.609 | 618.94 | -0.43% | 0.20x |
| 5 | ONDO/USD | 64.345 | 0.15105 | -1.73% | 1.86x |
| 6 | BCH/USD | 63.291 | 183.95 | +0.45% | 56.81x |
| 7 | XRP/USD | 56.838 | 0.75568 | -0.04% | 0.60x |
| 8 | ALGO/USD | 56.619 | 0.09725 | -0.33% | 0.26x |
| 9 | DGAI/USD | 55.429 | 0.72467 | +0.99% | 1.02x |
| 10 | LTC/USD | 55.403 | 41.89 | -0.26% | 0.74x |
| 11 | XLM/USD | 52.024 | 0.11196 | +0.03% | 3.18x |
| 12 | LINK/USD | 44.790 | 7.72669 | -0.17% | 1.70x |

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

- Persisted scans: 4966; predictions: 48307; observations: 3000580.
- Matured sampled outcomes across 1/6/24/48h: 141895; gap abstentions: 48596. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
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

**Writer:** 50966508595 · **Generation:** 4966 · **Legacy run:** 50966508595
**Main quote time:** 2026-12-22T03:53:11.369031+00:00 · **Legacy report time:** 2026-12-22T03:53:59.307003+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD ⭐ | 183.95 | 80.53 | +0.45% | 56.81x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1507.3 | 73.44 | -0.03% | 1.85x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 29.948 | 68.75 | -0.28% | 0.76x | WEAK 39/100 | HIGH 68/100 | Watch |
| 4 | XLM/USD | 0.11196 | 67.16 | +0.03% | 3.18x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD | 45820.3 | 64.85 | +0.34% | 0.54x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 6 | ONDO/USD | 0.15105 | 64.35 | -1.73% | 1.86x | MODERATE 47/100 | VERY_HIGH 71/100 | Do nothing |
| 7 | DGAI/USD ⭐ | 0.72467 | 60.61 | +0.99% | 1.02x | STRONG 70/100 | HIGH 68/100 | Watch |
| 8 | ZEC/USD | 618.94 | 54.46 | -0.43% | 0.20x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XRP/USD | 0.75568 | 52.67 | -0.04% | 0.60x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | LTC/USD | 41.89 | 51.45 | -0.26% | 0.74x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | LINK/USD | 7.72669 | 50.95 | -0.17% | 1.70x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 12 | ALGO/USD | 0.09725 | 47.58 | -0.33% | 0.26x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD ⭐ | 183.95 | 83.91 | +0.45% | 56.81x | 2657 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.72499 | 68.03 | +0.99% | 1.02x | 41681 | MODERATE 69/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** BCH/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
