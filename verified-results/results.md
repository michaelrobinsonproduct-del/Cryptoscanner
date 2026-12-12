# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T22:20:34.982330+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49033099242
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6d96c101221c4cb55c574ae2a054682fa3876fd5 (atomic ledger/results publication)
**Ledger generation:** 3943 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.82851 | 76.534 | 74.537 | +7.88% | +0.32% | 1.04x | 29.6 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | QNT/USD | 124.39 | 75.689 | 85.619 | +9.24% | -1.56% | 0.79x | 9.6 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 3 | LTC/USD | 39.77 | 75.258 | 73.841 | +2.87% | +0.23% | 1.03x | 2.5 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XBT/USD | 48046.5 | 72.227 | 71.602 | +2.37% | +0.09% | 1.02x | 0.0 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 5 | MON/USD | 0.00717 | 69.915 | 72.218 | +10.31% | -0.28% | 0.91x | 27.9 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1467.74 | 60.358 | 64.117 | +1.31% | +0.04% | 0.60x | 0.1 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | AVAX/USD | 5.74 | 60.274 | 45.448 | +1.06% | -0.03% | 4.26x | 3.5 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78272 | 58.606 | 62.485 | +1.11% | +0.12% | 0.55x | 0.6 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | UNI/USD | 3.8096 | 56.022 | 41.690 | +1.01% | -0.13% | 4.52x | 3.9 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 10 | SOL/USD | 57.59 | 55.715 | 57.797 | +0.52% | +0.03% | 0.77x | 1.7 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TNSR/USD | 0.01588 | 55.546 | 63.347 | +7.37% | -0.13% | 0.28x | 25.2 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | WEAK 23/100 | EXTREME 100/100 | Do nothing | WATCH |
| 12 | ZEC/USD | 725.51 | 54.393 | 61.783 | +1.20% | +0.16% | 0.18x | 3.2 | 2026-12-12T22:20:27.462523+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 85.619 | 124.39 | -1.56% | 0.79x |
| 2 | DGAI/USD | 74.537 | 0.82851 | +0.32% | 1.04x |
| 3 | LTC/USD | 73.841 | 39.77 | +0.23% | 1.03x |
| 4 | MON/USD | 72.218 | 0.00717 | -0.28% | 0.91x |
| 5 | XBT/USD | 71.602 | 48046.5 | +0.09% | 1.02x |
| 6 | ETH/USD | 64.117 | 1467.74 | +0.04% | 0.60x |
| 7 | TNSR/USD | 63.347 | 0.01588 | -0.13% | 0.28x |
| 8 | XRP/USD | 62.485 | 0.78272 | +0.12% | 0.55x |
| 9 | ZEC/USD | 61.783 | 725.51 | +0.16% | 0.18x |
| 10 | SOL/USD | 57.797 | 57.59 | +0.03% | 0.77x |
| 11 | AVAX/USD | 45.448 | 5.74 | -0.03% | 4.26x |
| 12 | UNI/USD | 41.690 | 3.8096 | -0.13% | 4.52x |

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

- Persisted scans: 3943; predictions: 37553; observations: 2386042.
- Matured sampled outcomes across 1/6/24/48h: 109360; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 877 (sampled only; not a success-rate estimate).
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

**Writer:** 49033099242 · **Generation:** 3943 · **Legacy run:** 49033099242
**Main quote time:** 2026-12-12T22:20:34.982330+00:00 · **Legacy report time:** 2026-12-12T22:21:18.772595+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.82851 | 76.53 | +0.32% | 1.04x | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 2 | QNT/USD | 124.39 | 75.69 | -1.56% | 0.79x | WEAK 43/100 | VERY_HIGH 72/100 | Do nothing |
| 3 | LTC/USD ⭐ | 39.77 | 75.26 | +0.23% | 1.03x | STRONG 83/100 | HIGH 62/100 | Watch |
| 4 | XBT/USD ⭐ | 48046.5 | 72.23 | +0.09% | 1.02x | STRONG 71/100 | HIGH 62/100 | Watch |
| 5 | MON/USD | 0.00717 | 69.92 | -0.28% | 0.91x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | ETH/USD | 1467.74 | 60.36 | +0.04% | 0.60x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | AVAX/USD | 5.74 | 60.27 | -0.03% | 4.26x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.78272 | 58.61 | +0.12% | 0.55x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | UNI/USD | 3.8096 | 56.02 | -0.13% | 4.52x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 10 | SOL/USD | 57.59 | 55.72 | +0.03% | 0.77x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 11 | TNSR/USD | 0.01588 | 55.55 | -0.13% | 0.28x | WEAK 23/100 | EXTREME 100/100 | Do nothing |
| 12 | ZEC/USD | 725.51 | 54.39 | +0.16% | 0.18x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.78 | 82.53 | +0.23% | 1.03x | 15891 | STRONG 86/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD ⭐ | 48057.6 | 81.06 | +0.09% | 1.02x | 117041 | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.8251 | 79.70 | +0.32% | 1.04x | 37296 | STRONG 70/100 | VERY_HIGH 84/100 | Watch |

**Same-run overlap:** DGAI/USD, LTC/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
