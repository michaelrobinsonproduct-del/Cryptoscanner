# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T05:10:52.840550+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51514447903
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1302b9c8472898a58f79cf939bfdf4243fa81b4a (atomic ledger/results publication)
**Ledger generation:** 5238 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 169.7918 | 68.473 | 57.331 | +0.61% | -0.77% | 3.38x | 3.8 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XTEN/USD | 0.1757 | 60.220 | 42.358 | +4.52% | +0.57% | 15.62x | 40.0 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ETH/USD | 1529.85 | 55.832 | 57.401 | +0.35% | -0.20% | 0.94x | 0.1 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | HYPE/USD | 68.47 | 55.247 | 57.763 | +0.50% | -0.07% | 0.78x | 1.5 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | XRP/USD | 0.78032 | 54.224 | 60.085 | +0.78% | -0.06% | 0.44x | 0.8 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.08136 | 53.212 | 54.188 | +2.99% | +0.37% | 0.72x | 4.9 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | XBT/USD | 47155.3 | 52.278 | 57.234 | +0.32% | -0.17% | 0.59x | 0.0 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.0498887 | 49.818 | 56.931 | +0.30% | -0.24% | 0.41x | 0.4 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.285216 | 39.275 | 41.926 | +0.32% | +0.06% | 0.70x | 0.0 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ONDO/USD | 0.16243 | 34.364 | 38.402 | +0.52% | -0.75% | 0.97x | 8.6 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | WEAK 22/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | PEPE/USD | 3.901e-06 | 31.783 | 40.146 | +0.41% | +0.00% | 0.16x | 5.1 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | UNI/USD | 4.3712 | 28.046 | 35.256 | +0.30% | -0.26% | 0.41x | 4.6 | 2026-12-24T05:10:47.974816+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 60.085 | 0.78032 | -0.06% | 0.44x |
| 2 | HYPE/USD | 57.763 | 68.47 | -0.07% | 0.78x |
| 3 | ETH/USD | 57.401 | 1529.85 | -0.20% | 0.94x |
| 4 | TAO/USD | 57.331 | 169.7918 | -0.77% | 3.38x |
| 5 | XBT/USD | 57.234 | 47155.3 | -0.17% | 0.59x |
| 6 | XDG/USD | 56.931 | 0.0498887 | -0.24% | 0.41x |
| 7 | CC/USD | 54.188 | 0.08136 | +0.37% | 0.72x |
| 8 | XTEN/USD | 42.358 | 0.1757 | +0.57% | 15.62x |
| 9 | TRX/USD | 41.926 | 0.285216 | +0.06% | 0.70x |
| 10 | PEPE/USD | 40.146 | 3.901e-06 | +0.00% | 0.16x |
| 11 | ONDO/USD | 38.402 | 0.16243 | -0.75% | 0.97x |
| 12 | UNI/USD | 35.256 | 4.3712 | -0.26% | 0.41x |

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

- Persisted scans: 5238; predictions: 50598; observations: 3163327.
- Matured sampled outcomes across 1/6/24/48h: 149395; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1088 (sampled only; not a success-rate estimate).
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

**Writer:** 51514447903 · **Generation:** 5238 · **Legacy run:** 51514447903
**Main quote time:** 2026-12-24T05:10:52.840550+00:00 · **Legacy report time:** 2026-12-24T05:11:40.751560+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 169.7918 | 68.47 | -0.77% | 3.38x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 2 | XTEN/USD ⭐ | 0.1757 | 60.22 | +0.57% | 15.62x | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 3 | ETH/USD | 1529.85 | 55.83 | -0.20% | 0.94x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | HYPE/USD | 68.47 | 55.25 | -0.07% | 0.78x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 5 | XRP/USD | 0.78032 | 54.22 | -0.06% | 0.44x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | CC/USD | 0.08136 | 53.21 | +0.37% | 0.72x | MODERATE 57/100 | VERY_HIGH 75/100 | Watch |
| 7 | XBT/USD | 47155.3 | 52.28 | -0.17% | 0.59x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XDG/USD | 0.0498887 | 49.82 | -0.24% | 0.41x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.285216 | 39.27 | +0.06% | 0.70x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 10 | ONDO/USD | 0.16243 | 34.36 | -0.75% | 0.97x | WEAK 22/100 | HIGH 68/100 | Do nothing |
| 11 | PEPE/USD | 3.901e-06 | 31.78 | +0.00% | 0.16x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |
| 12 | UNI/USD | 4.3712 | 28.05 | -0.26% | 0.41x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD ⭐ | 0.1757 | 62.55 | +0.57% | 15.62x | 531 | STRONG 86/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** XTEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
