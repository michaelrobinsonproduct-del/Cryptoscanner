# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T17:35:34.242052+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47548136924
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 058d8b33556d1a7c1a6d8633c51edfea81c14238 (atomic ledger/results publication)
**Ledger generation:** 3149 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.089 | 111.170 | 82.329 | +4.71% | +2.77% | 3.03x | 11.2 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 2.975e-06 | 108.112 | 93.273 | +6.98% | +2.55% | 1.21x | 13.5 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | STRONG 80/100 | HIGH 68/100 | Watch | WATCH |
| 3 | VVV/USD | 24.043 | 107.311 | 95.423 | +11.21% | +2.61% | 0.88x | 9.2 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04605 | 101.716 | 85.112 | +4.61% | +1.52% | 1.90x | 4.3 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XLM/USD | 0.109621 | 100.435 | 90.383 | +5.67% | +2.07% | 0.97x | 8.6 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 6 | BILL/USD | 0.003396 | 95.081 | 73.064 | +6.79% | +1.40% | 3.40x | 8.8 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 7 | USELESS/USD | 0.07498 | 94.806 | 64.445 | +9.56% | +4.25% | 1.91x | 41.4 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | STRONG 77/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | TON/USD | 0.767 | 94.759 | 80.459 | +11.64% | +1.05% | 1.90x | 13.0 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 9 | TRUMP/USD | 0.7316 | 93.479 | 75.614 | +6.15% | +1.34% | 2.12x | 8.2 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 10 | PYTH/USD | 0.03976 | 90.650 | 63.906 | +5.38% | +3.19% | 2.08x | 12.6 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SKY/USD | 0.04269 | 82.627 | 75.028 | +6.72% | +1.74% | 0.89x | 11.7 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5611 | 80.103 | 61.166 | +1.14% | +2.46% | 1.66x | 3.6 | 2026-12-05T17:35:26.003556+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.423 | 24.043 | +2.61% | 0.88x |
| 2 | PEPE/USD | 93.273 | 2.975e-06 | +2.55% | 1.21x |
| 3 | XLM/USD | 90.383 | 0.109621 | +2.07% | 0.97x |
| 4 | HBAR/USD | 85.112 | 0.04605 | +1.52% | 1.90x |
| 5 | ENA/USD | 82.329 | 0.089 | +2.77% | 3.03x |
| 6 | TON/USD | 80.459 | 0.767 | +1.05% | 1.90x |
| 7 | TRUMP/USD | 75.614 | 0.7316 | +1.34% | 2.12x |
| 8 | SKY/USD | 75.028 | 0.04269 | +1.74% | 0.89x |
| 9 | BILL/USD | 73.064 | 0.003396 | +1.40% | 3.40x |
| 10 | USELESS/USD | 64.445 | 0.07498 | +4.25% | 1.91x |
| 11 | PYTH/USD | 63.906 | 0.03976 | +3.19% | 2.08x |
| 12 | SUI/USD | 61.166 | 0.5611 | +2.46% | 1.66x |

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

- Persisted scans: 3149; predictions: 28753; observations: 1909789.
- Matured sampled outcomes across 1/6/24/48h: 79812; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 423 (sampled only; not a success-rate estimate).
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

**Writer:** 47548136924 · **Generation:** 3149 · **Legacy run:** 47548136924
**Main quote time:** 2026-12-05T17:35:34.242052+00:00 · **Legacy report time:** 2026-12-05T17:36:01.948111+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.089 | 111.17 | +2.77% | 3.03x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 2.975e-06 | 108.11 | +2.55% | 1.21x | STRONG 90/100 | HIGH 68/100 | Watch |
| 3 | VVV/USD | 24.043 | 107.31 | +2.61% | 0.88x | STRONG 80/100 | HIGH 62/100 | Watch |
| 4 | HBAR/USD ⭐ | 0.04605 | 101.72 | +1.52% | 1.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XLM/USD | 0.109621 | 100.43 | +2.07% | 0.97x | STRONG 80/100 | HIGH 62/100 | Watch |
| 6 | BILL/USD ⭐ | 0.003396 | 95.08 | +1.40% | 3.40x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 7 | USELESS/USD ⭐ | 0.07498 | 94.81 | +4.25% | 1.91x | STRONG 87/100 | EXTREME 87/100 | Do nothing |
| 8 | TON/USD ⭐ | 0.767 | 94.76 | +1.05% | 1.90x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 9 | TRUMP/USD ⭐ | 0.7316 | 93.48 | +1.34% | 2.12x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 10 | PYTH/USD ⭐ | 0.03976 | 90.65 | +3.19% | 2.08x | STRONG 100/100 | VERY_HIGH 76/100 | Watch |
| 11 | SKY/USD | 0.04269 | 82.63 | +1.74% | 0.89x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 12 | SUI/USD | 0.5611 | 80.10 | +2.46% | 1.66x | STRONG 85/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.089 | 100.00 | +2.77% | 3.03x | 11697 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 2.975e-06 | 93.49 | +2.55% | 1.21x | 16901 | STRONG 87/100 | HIGH 68/100 | Watch |
| 3 | HBAR/USD ⭐ | 0.0464 | 93.16 | +1.52% | 1.90x | 36083 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | USELESS/USD ⭐ | 0.07498 | 87.72 | +4.25% | 1.91x | 6132 | STRONG 84/100 | EXTREME 87/100 | Do nothing |
| 5 | BILL/USD ⭐ | 0.003413 | 86.95 | +1.40% | 3.40x | 3505 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 6 | ASTER/USD | 0.38868 | 83.97 | +1.92% | 1.32x | 8742 | STRONG 82/100 | HIGH 61/100 | Watch |
| 7 | TON/USD ⭐ | 0.767 | 83.94 | +1.05% | 1.90x | 7865 | STRONG 82/100 | HIGH 67/100 | Consider small entry |
| 8 | PYTH/USD ⭐ | 0.0397 | 83.84 | +3.19% | 2.08x | 3698 | STRONG 97/100 | VERY_HIGH 82/100 | Watch |
| 9 | TRUMP/USD ⭐ | 0.7309 | 83.79 | +1.34% | 2.12x | 5126 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 10 | PONS/USD | 0.0828 | 80.37 | +3.00% | 1.38x | 3915 | STRONG 80/100 | VERY_HIGH 83/100 | Watch |
| 11 | CT/USD | 0.1382 | 78.53 | +1.84% | 1.46x | 2821 | MODERATE 69/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** ENA/USD, PEPE/USD, HBAR/USD, BILL/USD, USELESS/USD, TON/USD, TRUMP/USD, PYTH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
