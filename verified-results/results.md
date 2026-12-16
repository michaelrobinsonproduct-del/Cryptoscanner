# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T05:24:14.193352+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49725485016
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 997c86c65f8e12050e3dcd9355443ff3e80df175 (atomic ledger/results publication)
**Ledger generation:** 4341 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.79 | 92.855 | 91.409 | +5.37% | -0.16% | 1.23x | 2.3 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 2 | HYPE/USD | 63.73 | 88.795 | 72.616 | +2.74% | +0.24% | 7.62x | 3.1 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 631.34 | 86.455 | 68.575 | +2.32% | +0.58% | 2.60x | 5.4 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 151.4099 | 82.295 | 85.571 | +4.85% | -0.06% | 0.70x | 6.7 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.814 | 79.956 | 66.268 | +7.39% | +1.84% | 1.45x | 23.4 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | XBT/USD | 44999.2 | 76.974 | 67.022 | +1.72% | -0.29% | 2.14x | 0.0 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 55.96 | 75.674 | 68.663 | +2.08% | -0.20% | 1.80x | 1.8 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 8 | BNB/USD | 435.66 | 75.355 | 60.584 | +1.29% | -0.05% | 3.66x | 2.1 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 9 | VVV/USD | 24.114 | 74.606 | 77.380 | +4.76% | +0.33% | 0.56x | 9.5 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XMR/USD | 358.65 | 73.076 | 70.229 | +2.67% | -0.01% | 1.29x | 7.0 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1507 | 72.828 | 69.794 | +9.76% | -0.07% | 1.34x | 13.3 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 12 | ETH/USD | 1408.45 | 70.142 | 69.831 | +2.12% | -0.18% | 1.12x | 0.1 | 2026-12-16T05:24:05.970221+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 91.409 | 42.79 | -0.16% | 1.23x |
| 2 | TAO/USD | 85.571 | 151.4099 | -0.06% | 0.70x |
| 3 | VVV/USD | 77.380 | 24.114 | +0.33% | 0.56x |
| 4 | HYPE/USD | 72.616 | 63.73 | +0.24% | 7.62x |
| 5 | XMR/USD | 70.229 | 358.65 | -0.01% | 1.29x |
| 6 | ETH/USD | 69.831 | 1408.45 | -0.18% | 1.12x |
| 7 | PONS/USD | 69.794 | 0.1507 | -0.07% | 1.34x |
| 8 | SOL/USD | 68.663 | 55.96 | -0.20% | 1.80x |
| 9 | ZEC/USD | 68.575 | 631.34 | +0.58% | 2.60x |
| 10 | XBT/USD | 67.022 | 44999.2 | -0.29% | 2.14x |
| 11 | TRUMP/USD | 66.268 | 0.814 | +1.84% | 1.45x |
| 12 | BNB/USD | 60.584 | 435.66 | -0.05% | 3.66x |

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

- Persisted scans: 4341; predictions: 41986; observations: 2624676.
- Matured sampled outcomes across 1/6/24/48h: 123683; gap abstentions: 39169. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49725485016 · **Generation:** 4341 · **Legacy run:** 49725485016
**Main quote time:** 2026-12-16T05:24:14.193352+00:00 · **Legacy report time:** 2026-12-16T05:24:43.887931+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 42.79 | 92.85 | -0.16% | 1.23x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 2 | HYPE/USD ⭐ | 63.73 | 88.80 | +0.24% | 7.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 631.34 | 86.46 | +0.58% | 2.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD | 151.4099 | 82.30 | -0.06% | 0.70x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 5 | TRUMP/USD ⭐ | 0.814 | 79.96 | +1.84% | 1.45x | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 6 | XBT/USD | 44999.2 | 76.97 | -0.29% | 2.14x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 55.96 | 75.67 | -0.20% | 1.80x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 8 | BNB/USD | 435.66 | 75.35 | -0.05% | 3.66x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 9 | VVV/USD | 24.114 | 74.61 | +0.33% | 0.56x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 10 | XMR/USD | 358.65 | 73.08 | -0.01% | 1.29x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 11 | PONS/USD | 0.1507 | 72.83 | -0.07% | 1.34x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 12 | ETH/USD | 1408.45 | 70.14 | -0.18% | 1.12x | MODERATE 45/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.73 | 90.46 | +0.24% | 7.62x | 17530 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 631.34 | 79.13 | +0.58% | 2.60x | 34213 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TRUMP/USD ⭐ | 0.814 | 79.08 | +1.84% | 1.45x | 4389 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 4 | BASED/USD | 0.05139 | 74.59 | +0.59% | 1.06x | 4177 | MODERATE 62/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** HYPE/USD, ZEC/USD, TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
