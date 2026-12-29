# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T09:47:53.224120+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52493920324
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 297b79c0378821b85179a00043de93d3c6b0343b (atomic ledger/results publication)
**Ledger generation:** 5785 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.106 | 90.521 | 78.220 | +3.79% | -0.54% | 2.78x | 6.6 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 2 | AKE/USD | 0.00040415 | 79.933 | 54.715 | +8.70% | +2.04% | 3.08x | 44.7 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2194 | 70.014 | 57.839 | +0.60% | -0.56% | 2.84x | 2.7 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.3155 | 69.015 | 67.631 | +7.20% | -0.29% | 1.28x | 19.0 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | KMNO/USD | 0.01911 | 58.538 | 68.456 | +8.76% | -1.19% | 0.60x | 15.7 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | WEAK 29/100 | EXTREME 98/100 | Do nothing | WATCH |
| 6 | CC/USD | 0.09087 | 58.466 | 55.121 | +2.68% | +0.59% | 1.04x | 13.2 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 7 | LTC/USD | 39.93 | 56.019 | 55.681 | +0.28% | -0.20% | 1.13x | 2.5 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 8 | PENGU/USD | 0.00324 | 55.440 | 44.557 | +2.18% | -0.03% | 2.10x | 6.2 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 9 | HBAR/USD | 0.04577 | 55.045 | 42.114 | +0.73% | -0.41% | 4.44x | 4.4 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.10935 | 49.596 | 57.937 | +2.57% | -0.06% | 0.20x | 10.0 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5574 | 45.021 | 52.049 | +0.25% | -0.30% | 0.45x | 3.6 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.286254 | 43.808 | 41.954 | +0.69% | +0.01% | 1.18x | 0.8 | 2026-12-29T09:47:44.716808+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 78.220 | 38.106 | -0.54% | 2.78x |
| 2 | KMNO/USD | 68.456 | 0.01911 | -1.19% | 0.60x |
| 3 | GRASS/USD | 67.631 | 0.3155 | -0.29% | 1.28x |
| 4 | ALGO/USD | 57.937 | 0.10935 | -0.06% | 0.20x |
| 5 | NEAR/USD | 57.839 | 2.2194 | -0.56% | 2.84x |
| 6 | LTC/USD | 55.681 | 39.93 | -0.20% | 1.13x |
| 7 | CC/USD | 55.121 | 0.09087 | +0.59% | 1.04x |
| 8 | AKE/USD | 54.715 | 0.00040415 | +2.04% | 3.08x |
| 9 | SUI/USD | 52.049 | 0.5574 | -0.30% | 0.45x |
| 10 | PENGU/USD | 44.557 | 0.00324 | -0.03% | 2.10x |
| 11 | HBAR/USD | 42.114 | 0.04577 | -0.41% | 4.44x |
| 12 | TRX/USD | 41.954 | 0.286254 | +0.01% | 1.18x |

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

- Persisted scans: 5785; predictions: 55512; observations: 3493545.
- Matured sampled outcomes across 1/6/24/48h: 168992; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1145 (sampled only; not a success-rate estimate).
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

**Writer:** 52493920324 · **Generation:** 5785 · **Legacy run:** 52493920324
**Main quote time:** 2026-12-29T09:47:53.224120+00:00 · **Legacy report time:** 2026-12-29T09:48:30.821313+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 38.106 | 90.52 | -0.54% | 2.78x | STRONG 75/100 | HIGH 61/100 | Watch |
| 2 | AKE/USD ⭐ | 0.00040415 | 79.93 | +2.04% | 3.08x | STRONG 90/100 | VERY_HIGH 82/100 | Watch |
| 3 | NEAR/USD | 2.2194 | 70.01 | -0.56% | 2.84x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | GRASS/USD | 0.3155 | 69.02 | -0.29% | 1.28x | WEAK 40/100 | VERY_HIGH 72/100 | Watch |
| 5 | KMNO/USD | 0.01911 | 58.54 | -1.19% | 0.60x | WEAK 29/100 | EXTREME 98/100 | Do nothing |
| 6 | CC/USD ⭐ | 0.09087 | 58.47 | +0.59% | 1.04x | MODERATE 69/100 | HIGH 68/100 | Watch |
| 7 | LTC/USD | 39.93 | 56.02 | -0.20% | 1.13x | WEAK 38/100 | HIGH 68/100 | Watch |
| 8 | PENGU/USD | 0.00324 | 55.44 | -0.03% | 2.10x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 9 | HBAR/USD | 0.04577 | 55.05 | -0.41% | 4.44x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 10 | ALGO/USD | 0.10935 | 49.60 | -0.06% | 0.20x | WEAK 25/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | SUI/USD | 0.5574 | 45.02 | -0.30% | 0.45x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.286254 | 43.81 | +0.01% | 1.18x | MODERATE 47/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00040415 | 85.38 | +2.04% | 3.08x | 6114 | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 2 | CC/USD ⭐ | 0.09155 | 73.20 | +0.59% | 1.04x | 11014 | STRONG 77/100 | HIGH 68/100 | Watch |
| 3 | STBL/USD | 0.01386 | 64.20 | +0.31% | 1.34x | 1596 | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** AKE/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
