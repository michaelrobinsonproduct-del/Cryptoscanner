# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T07:33:38.904104+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48252442276
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cb4d52979ca931724561c35d5ea953c6fac9a5fd (atomic ledger/results publication)
**Ledger generation:** 3515 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 60.49 | 85.321 | 67.152 | +1.97% | +0.63% | 3.01x | 3.3 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 48156 | 82.922 | 67.751 | +1.82% | +0.03% | 5.53x | 0.0 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.08692 | 80.873 | 68.691 | +9.72% | +2.44% | 1.00x | 25.3 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79747 | 79.243 | 62.766 | +1.14% | +0.30% | 14.68x | 0.4 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ZEC/USD | 774.35 | 76.874 | 59.146 | +0.60% | +0.55% | 6.89x | 0.1 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SOL/USD | 60.28 | 75.544 | 60.378 | +1.01% | +0.03% | 6.75x | 3.3 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1435.56 | 74.859 | 58.484 | +0.50% | +0.28% | 12.28x | 0.1 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ADA/USD | 0.128702 | 71.722 | 56.132 | +0.93% | +0.12% | 2.77x | 5.2 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XMR/USD | 349.68 | 71.606 | 55.460 | +0.82% | +0.23% | 3.32x | 10.6 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 10 | XDG/USD | 0.0488817 | 70.243 | 53.983 | +0.74% | +0.25% | 21.38x | 0.1 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | PEPE/USD | 3.723e-06 | 64.195 | 47.583 | +0.65% | +0.32% | 5.97x | 5.4 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 12 | APE/USD | 0.0426 | 63.552 | 63.627 | +5.79% | +0.40% | 0.79x | 18.8 | 2026-12-09T07:33:32.282209+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 68.691 | 0.08692 | +2.44% | 1.00x |
| 2 | XBT/USD | 67.751 | 48156 | +0.03% | 5.53x |
| 3 | HYPE/USD | 67.152 | 60.49 | +0.63% | 3.01x |
| 4 | APE/USD | 63.627 | 0.0426 | +0.40% | 0.79x |
| 5 | XRP/USD | 62.766 | 0.79747 | +0.30% | 14.68x |
| 6 | SOL/USD | 60.378 | 60.28 | +0.03% | 6.75x |
| 7 | ZEC/USD | 59.146 | 774.35 | +0.55% | 6.89x |
| 8 | ETH/USD | 58.484 | 1435.56 | +0.28% | 12.28x |
| 9 | ADA/USD | 56.132 | 0.128702 | +0.12% | 2.77x |
| 10 | XMR/USD | 55.460 | 349.68 | +0.23% | 3.32x |
| 11 | XDG/USD | 53.983 | 0.0488817 | +0.25% | 21.38x |
| 12 | PEPE/USD | 47.583 | 3.723e-06 | +0.32% | 5.97x |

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

- Persisted scans: 3515; predictions: 32908; observations: 2130624.
- Matured sampled outcomes across 1/6/24/48h: 93040; gap abstentions: 35641. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48252442276 · **Generation:** 3515 · **Legacy run:** 48252442276
**Main quote time:** 2026-12-09T07:33:38.904104+00:00 · **Legacy report time:** 2026-12-09T07:34:02.340908+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.49 | 85.32 | +0.63% | 3.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD | 48156 | 82.92 | +0.03% | 5.53x | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | USELESS/USD | 0.08692 | 80.87 | +2.44% | 1.00x | MODERATE 60/100 | VERY_HIGH 79/100 | Watch |
| 4 | XRP/USD ⭐ | 0.79747 | 79.24 | +0.30% | 14.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ZEC/USD ⭐ | 774.35 | 76.87 | +0.55% | 6.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 60.28 | 75.54 | +0.03% | 6.75x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD ⭐ | 1435.56 | 74.86 | +0.28% | 12.28x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ADA/USD ⭐ | 0.128702 | 71.72 | +0.12% | 2.77x | STRONG 91/100 | HIGH 55/100 | Watch |
| 9 | XMR/USD | 349.68 | 71.61 | +0.23% | 3.32x | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 10 | XDG/USD | 0.0488817 | 70.24 | +0.25% | 21.38x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 11 | PEPE/USD | 3.723e-06 | 64.19 | +0.32% | 5.97x | STRONG 87/100 | HIGH 55/100 | Watch |
| 12 | APE/USD | 0.0426 | 63.55 | +0.40% | 0.79x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 60.45 | 78.14 | +0.63% | 3.01x | 12630 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.79714 | 73.77 | +0.30% | 14.68x | 27528 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1435.37 | 66.56 | +0.28% | 12.28x | 45612 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 774 | 61.07 | +0.55% | 6.89x | 19408 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.128702 | 60.80 | +0.12% | 2.77x | 7628 | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | ICNT/USD | 0.2858 | 55.82 | +1.51% | 1.30x | 3593 | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** HYPE/USD, XRP/USD, ZEC/USD, ETH/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
