# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T11:32:03.064281+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49275998808
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f3d3ef53d4e54ee3ee4eb711a73933807c173c4c (atomic ledger/results publication)
**Ledger generation:** 4102 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.0073 | 74.725 | 76.789 | +7.99% | -1.22% | 1.40x | 13.7 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | HYPE/USD | 61.74 | 73.139 | 56.683 | +0.47% | +0.29% | 7.38x | 3.2 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | MOG/USD | 5.996e-08 | 73.136 | 56.003 | +8.58% | +0.43% | 3.00x | 43.3 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04009 | 56.219 | 58.308 | +4.37% | +0.77% | 0.40x | 20.0 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | CRO/USD | 0.03491 | 53.759 | 61.029 | +5.88% | -1.52% | 1.03x | 25.8 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | WEAK 27/100 | EXTREME 89/100 | Do nothing | WATCH |
| 6 | UNI/USD | 4.017 | 51.103 | 47.506 | +1.55% | +0.32% | 1.20x | 4.5 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5586 | 49.063 | 34.510 | +0.41% | -0.09% | 3.26x | 1.8 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |
| 8 | TAO/USD | 150.3944 | 47.982 | 53.827 | +1.43% | +0.09% | 0.37x | 5.5 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CC/USD | 0.07201 | 46.184 | 49.848 | +2.68% | -0.39% | 0.83x | 4.2 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.04758 | 44.687 | 34.865 | +0.78% | -0.36% | 2.16x | 6.3 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 11 | TRX/USD | 0.277608 | 40.560 | 38.743 | +0.51% | +0.05% | 1.16x | 0.0 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | MODERATE 45/100 | HIGH 67/100 | Watch | WATCH |
| 12 | PIEVERSE/USD | 4.9314 | 29.087 | 35.797 | +1.01% | -0.52% | 0.59x | 8.1 | 2026-12-14T11:31:56.364996+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.789 | 0.0073 | -1.22% | 1.40x |
| 2 | CRO/USD | 61.029 | 0.03491 | -1.52% | 1.03x |
| 3 | STRK/USD | 58.308 | 0.04009 | +0.77% | 0.40x |
| 4 | HYPE/USD | 56.683 | 61.74 | +0.29% | 7.38x |
| 5 | MOG/USD | 56.003 | 5.996e-08 | +0.43% | 3.00x |
| 6 | TAO/USD | 53.827 | 150.3944 | +0.09% | 0.37x |
| 7 | CC/USD | 49.848 | 0.07201 | -0.39% | 0.83x |
| 8 | UNI/USD | 47.506 | 4.017 | +0.32% | 1.20x |
| 9 | TRX/USD | 38.743 | 0.277608 | +0.05% | 1.16x |
| 10 | PIEVERSE/USD | 35.797 | 4.9314 | -0.52% | 0.59x |
| 11 | HBAR/USD | 34.865 | 0.04758 | -0.36% | 2.16x |
| 12 | DOT/USD | 34.510 | 0.5586 | -0.09% | 3.26x |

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

- Persisted scans: 4102; predictions: 39400; observations: 2481760.
- Matured sampled outcomes across 1/6/24/48h: 116897; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49275998808 · **Generation:** 4102 · **Legacy run:** 49275998808
**Main quote time:** 2026-12-14T11:32:03.064281+00:00 · **Legacy report time:** 2026-12-14T11:32:52.756496+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.0073 | 74.73 | -1.22% | 1.40x | MODERATE 52/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | HYPE/USD | 61.74 | 73.14 | +0.29% | 7.38x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | MOG/USD ⭐ | 5.996e-08 | 73.14 | +0.43% | 3.00x | STRONG 87/100 | VERY_HIGH 82/100 | Watch |
| 4 | STRK/USD | 0.04009 | 56.22 | +0.77% | 0.40x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 5 | CRO/USD | 0.03491 | 53.76 | -1.52% | 1.03x | WEAK 27/100 | EXTREME 89/100 | Do nothing |
| 6 | UNI/USD | 4.017 | 51.10 | +0.32% | 1.20x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 7 | DOT/USD | 0.5586 | 49.06 | -0.09% | 3.26x | MODERATE 55/100 | HIGH 66/100 | Watch |
| 8 | TAO/USD | 150.3944 | 47.98 | +0.09% | 0.37x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 9 | CC/USD | 0.07201 | 46.18 | -0.39% | 0.83x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | HBAR/USD | 0.04758 | 44.69 | -0.36% | 2.16x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 11 | TRX/USD | 0.277608 | 40.56 | +0.05% | 1.16x | MODERATE 45/100 | HIGH 67/100 | Watch |
| 12 | PIEVERSE/USD | 4.9314 | 29.09 | -0.52% | 0.59x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MOG/USD ⭐ | 5.996e-08 | 80.13 | +0.43% | 3.00x | 2551 | STRONG 95/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** MOG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
