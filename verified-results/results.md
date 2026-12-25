# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T16:11:47.970785+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51811613596
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5ab1cf8a817a367438630403d2893da58d9fcaad (atomic ledger/results publication)
**Ledger generation:** 5392 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 387.69 | 76.624 | 58.078 | +0.92% | +0.71% | 2.59x | 6.7 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DGAI/USD | 0.70461 | 70.675 | 74.690 | +7.05% | -1.04% | 1.12x | 27.7 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 84/100 | Watch | WATCH |
| 3 | CAP/USD | 0.102547 | 68.324 | 69.192 | +6.99% | +1.35% | 0.24x | 23.5 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | MODERATE 54/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1573.67 | 62.056 | 60.472 | +0.85% | +0.05% | 1.13x | 1.0 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CC/USD | 0.08457 | 58.641 | 55.859 | +2.51% | +0.38% | 1.09x | 1.2 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03765 | 55.113 | 62.800 | +3.69% | -0.13% | 0.30x | 2.7 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | XBT/USD | 49396 | 52.001 | 58.021 | +0.43% | +0.00% | 0.40x | 0.0 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BNB/USD | 465.36 | 44.002 | 37.230 | +0.42% | +0.12% | 1.62x | 2.8 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 9 | CRV/USD | 0.13746 | 36.060 | 42.486 | +2.21% | -1.11% | 0.91x | 11.6 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.938e-06 | 35.858 | 43.464 | +0.72% | +0.23% | 0.12x | 7.6 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ANTS/USD | 0.5085 | 30.219 | 43.997 | +2.38% | -2.83% | 1.04x | 15.7 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 83/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.5613 | 29.491 | 38.609 | +0.41% | -0.07% | 0.12x | 1.8 | 2026-12-25T16:11:39.784251+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 74.690 | 0.70461 | -1.04% | 1.12x |
| 2 | CAP/USD | 69.192 | 0.102547 | +1.35% | 0.24x |
| 3 | NIGHT/USD | 62.800 | 0.03765 | -0.13% | 0.30x |
| 4 | ETH/USD | 60.472 | 1573.67 | +0.05% | 1.13x |
| 5 | XMR/USD | 58.078 | 387.69 | +0.71% | 2.59x |
| 6 | XBT/USD | 58.021 | 49396 | +0.00% | 0.40x |
| 7 | CC/USD | 55.859 | 0.08457 | +0.38% | 1.09x |
| 8 | ANTS/USD | 43.997 | 0.5085 | -2.83% | 1.04x |
| 9 | PEPE/USD | 43.464 | 3.938e-06 | +0.23% | 0.12x |
| 10 | CRV/USD | 42.486 | 0.13746 | -1.11% | 0.91x |
| 11 | DOT/USD | 38.609 | 0.5613 | -0.07% | 0.12x |
| 12 | BNB/USD | 37.230 | 465.36 | +0.12% | 1.62x |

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

- Persisted scans: 5392; predictions: 52391; observations: 3256186.
- Matured sampled outcomes across 1/6/24/48h: 156095; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51811613596 · **Generation:** 5392 · **Legacy run:** 51811613596
**Main quote time:** 2026-12-25T16:11:47.970785+00:00 · **Legacy report time:** 2026-12-25T16:12:14.775425+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 387.69 | 76.62 | +0.71% | 2.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DGAI/USD | 0.70461 | 70.67 | -1.04% | 1.12x | WEAK 35/100 | VERY_HIGH 84/100 | Watch |
| 3 | CAP/USD | 0.102547 | 68.32 | +1.35% | 0.24x | MODERATE 54/100 | EXTREME 87/100 | Do nothing |
| 4 | ETH/USD ⭐ | 1573.67 | 62.06 | +0.05% | 1.13x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 5 | CC/USD ⭐ | 0.08457 | 58.64 | +0.38% | 1.09x | STRONG 74/100 | HIGH 62/100 | Watch |
| 6 | NIGHT/USD | 0.03765 | 55.11 | -0.13% | 0.30x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | XBT/USD | 49396 | 52.00 | +0.00% | 0.40x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 8 | BNB/USD | 465.36 | 44.00 | +0.12% | 1.62x | MODERATE 57/100 | HIGH 60/100 | Watch |
| 9 | CRV/USD | 0.13746 | 36.06 | -1.11% | 0.91x | WEAK 18/100 | VERY_HIGH 83/100 | Do nothing |
| 10 | PEPE/USD | 3.938e-06 | 35.86 | +0.23% | 0.12x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | ANTS/USD | 0.5085 | 30.22 | -2.83% | 1.04x | WEAK 20/100 | VERY_HIGH 83/100 | Do nothing |
| 12 | DOT/USD | 0.5613 | 29.49 | -0.07% | 0.12x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08463 | 72.45 | +0.38% | 1.09x | 8045 | STRONG 81/100 | HIGH 62/100 | Watch |
| 2 | XMR/USD ⭐ | 387.86 | 66.87 | +0.71% | 2.59x | 10750 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1573.37 | 58.84 | +0.05% | 1.13x | 50519 | MODERATE 64/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XMR/USD, ETH/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
