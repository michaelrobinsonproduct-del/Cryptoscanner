# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T09:33:08.713765+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47790486023
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 85fc6de1a451c95099e0f346fc2167a63a3433c4 (atomic ledger/results publication)
**Ledger generation:** 3371 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 317.66 | 110.659 | 91.962 | +6.52% | +0.74% | 2.97x | 16.1 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1514.02 | 92.909 | 95.733 | +5.82% | +0.06% | 0.69x | 0.1 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0506173 | 90.809 | 78.051 | +3.31% | -0.21% | 2.38x | 0.2 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.81273 | 90.109 | 94.552 | +5.66% | +0.18% | 0.47x | 0.1 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 48363 | 86.233 | 84.827 | +4.26% | -0.55% | 1.42x | 0.0 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.763e-06 | 81.573 | 97.344 | +7.24% | -2.09% | 0.47x | 5.3 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | VVV/USD | 24.65 | 76.899 | 80.133 | +5.05% | +0.16% | 0.60x | 8.5 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6018 | 74.397 | 72.308 | +2.59% | -0.17% | 1.29x | 1.7 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 9 | BCH/USD | 185.76 | 72.628 | 62.429 | +2.98% | +0.52% | 1.76x | 2.7 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | PONS/USD | 0.1011 | 71.865 | 70.856 | +8.01% | -0.69% | 1.44x | 9.9 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | LINK/USD | 7.7467 | 69.491 | 70.868 | +2.67% | -0.21% | 0.97x | 5.7 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 12 | STX/USD | 0.2203 | 68.947 | 72.764 | +7.31% | -0.09% | 0.66x | 9.1 | 2026-12-07T09:33:00.033687+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 97.344 | 3.763e-06 | -2.09% | 0.47x |
| 2 | ETH/USD | 95.733 | 1514.02 | +0.06% | 0.69x |
| 3 | XRP/USD | 94.552 | 0.81273 | +0.18% | 0.47x |
| 4 | XMR/USD | 91.962 | 317.66 | +0.74% | 2.97x |
| 5 | XBT/USD | 84.827 | 48363 | -0.55% | 1.42x |
| 6 | VVV/USD | 80.133 | 24.65 | +0.16% | 0.60x |
| 7 | XDG/USD | 78.051 | 0.0506173 | -0.21% | 2.38x |
| 8 | STX/USD | 72.764 | 0.2203 | -0.09% | 0.66x |
| 9 | SUI/USD | 72.308 | 0.6018 | -0.17% | 1.29x |
| 10 | LINK/USD | 70.868 | 7.7467 | -0.21% | 0.97x |
| 11 | PONS/USD | 70.856 | 0.1011 | -0.69% | 1.44x |
| 12 | BCH/USD | 62.429 | 185.76 | +0.52% | 1.76x |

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

- Persisted scans: 3371; predictions: 31376; observations: 2044632.
- Matured sampled outcomes across 1/6/24/48h: 88925; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47790486023 · **Generation:** 3371 · **Legacy run:** 47790486023
**Main quote time:** 2026-12-07T09:33:08.713765+00:00 · **Legacy report time:** 2026-12-07T09:33:45.642028+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 317.66 | 110.66 | +0.74% | 2.97x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ETH/USD | 1514.02 | 92.91 | +0.06% | 0.69x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 3 | XDG/USD | 0.0506173 | 90.81 | -0.21% | 2.38x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.81273 | 90.11 | +0.18% | 0.47x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD | 48363 | 86.23 | -0.55% | 1.42x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | PEPE/USD | 3.763e-06 | 81.57 | -2.09% | 0.47x | MODERATE 46/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | VVV/USD | 24.65 | 76.90 | +0.16% | 0.60x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.6018 | 74.40 | -0.17% | 1.29x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 9 | BCH/USD | 185.76 | 72.63 | +0.52% | 1.76x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 10 | PONS/USD | 0.1011 | 71.86 | -0.69% | 1.44x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 11 | LINK/USD | 7.7467 | 69.49 | -0.21% | 0.97x | WEAK 40/100 | HIGH 68/100 | Watch |
| 12 | STX/USD | 0.2203 | 68.95 | -0.09% | 0.66x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 317.7 | 97.51 | +0.74% | 2.97x | 13224 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
