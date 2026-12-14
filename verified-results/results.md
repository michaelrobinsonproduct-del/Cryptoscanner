# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T06:15:33.745517+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49224820537
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cae765358bb371818f20cd77b047613b7312d89c (atomic ledger/results publication)
**Ledger generation:** 4077 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00746 | 98.550 | 67.644 | +10.36% | +3.18% | 2.73x | 26.8 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | STRONG 94/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | SOL/USD | 58.2 | 81.030 | 63.526 | +1.34% | +0.50% | 3.91x | 1.7 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1485.84 | 80.630 | 62.923 | +1.14% | +0.54% | 4.03x | 0.1 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XDC/USD | 0.02498 | 77.066 | 53.936 | +4.39% | +1.63% | 48.46x | 16.0 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78936 | 76.521 | 58.816 | +0.55% | +0.54% | 3.12x | 0.1 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | HBAR/USD | 0.04847 | 67.254 | 49.248 | +2.67% | +0.60% | 3.35x | 4.1 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 7 | SUI/USD | 0.584 | 63.233 | 45.388 | +1.18% | +0.57% | 3.76x | 1.7 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.08012 | 62.324 | 67.802 | +6.22% | -0.31% | 0.61x | 13.7 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0484 | 62.248 | 45.341 | +1.12% | +0.38% | 3.97x | 0.2 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.5351 | 61.912 | 61.325 | +1.16% | +0.72% | 0.70x | 3.6 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.0389 | 53.589 | 54.886 | +2.26% | +0.91% | 0.42x | 2.6 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRX/USD | 0.277254 | 50.505 | 35.766 | +0.38% | -0.05% | 4.14x | 2.8 | 2026-12-14T06:15:26.140072+00:00 | Not calibrated | MODERATE 55/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 67.802 | 0.08012 | -0.31% | 0.61x |
| 2 | MON/USD | 67.644 | 0.00746 | +3.18% | 2.73x |
| 3 | SOL/USD | 63.526 | 58.2 | +0.50% | 3.91x |
| 4 | ETH/USD | 62.923 | 1485.84 | +0.54% | 4.03x |
| 5 | NEAR/USD | 61.325 | 2.5351 | +0.72% | 0.70x |
| 6 | XRP/USD | 58.816 | 0.78936 | +0.54% | 3.12x |
| 7 | NIGHT/USD | 54.886 | 0.0389 | +0.91% | 0.42x |
| 8 | XDC/USD | 53.936 | 0.02498 | +1.63% | 48.46x |
| 9 | HBAR/USD | 49.248 | 0.04847 | +0.60% | 3.35x |
| 10 | SUI/USD | 45.388 | 0.584 | +0.57% | 3.76x |
| 11 | XDG/USD | 45.341 | 0.0484 | +0.38% | 3.97x |
| 12 | TRX/USD | 35.766 | 0.277254 | -0.05% | 4.14x |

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

- Persisted scans: 4077; predictions: 39122; observations: 2466710.
- Matured sampled outcomes across 1/6/24/48h: 115862; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49224820537 · **Generation:** 4077 · **Legacy run:** 49224820537
**Main quote time:** 2026-12-14T06:15:33.745517+00:00 · **Legacy report time:** 2026-12-14T06:16:12.941186+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00746 | 98.55 | +3.18% | 2.73x | STRONG 100/100 | VERY_HIGH 82/100 | Watch |
| 2 | SOL/USD ⭐ | 58.2 | 81.03 | +0.50% | 3.91x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1485.84 | 80.63 | +0.54% | 4.03x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XDC/USD ⭐ | 0.02498 | 77.07 | +1.63% | 48.46x | STRONG 99/100 | VERY_HIGH 73/100 | Watch |
| 5 | XRP/USD ⭐ | 0.78936 | 76.52 | +0.54% | 3.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | HBAR/USD ⭐ | 0.04847 | 67.25 | +0.60% | 3.35x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 7 | SUI/USD | 0.584 | 63.23 | +0.57% | 3.76x | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | TRUST/USD | 0.08012 | 62.32 | -0.31% | 0.61x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 9 | XDG/USD | 0.0484 | 62.25 | +0.38% | 3.97x | STRONG 86/100 | HIGH 55/100 | Watch |
| 10 | NEAR/USD | 2.5351 | 61.91 | +0.72% | 0.70x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 11 | NIGHT/USD | 0.0389 | 53.59 | +0.91% | 0.42x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRX/USD | 0.277254 | 50.51 | -0.05% | 4.14x | MODERATE 55/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.0075 | 88.57 | +3.18% | 2.73x | 3273 | STRONG 100/100 | VERY_HIGH 76/100 | Watch |
| 2 | XDC/USD ⭐ | 0.02498 | 77.29 | +1.63% | 48.46x | 1880 | STRONG 99/100 | VERY_HIGH 73/100 | Watch |
| 3 | ETH/USD ⭐ | 1485.83 | 75.12 | +0.54% | 4.03x | 28782 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 58.21 | 74.36 | +0.50% | 3.91x | 25690 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XPL/USD | 0.02715 | 72.60 | +0.86% | 2.76x | 4571 | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 6 | HBAR/USD ⭐ | 0.04852 | 67.35 | +0.60% | 3.35x | 2402 | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.78861 | 66.87 | +0.54% | 3.12x | 14775 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 8 | ADA/USD | 0.126309 | 60.28 | +0.58% | 1.38x | 3653 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** MON/USD, SOL/USD, ETH/USD, XDC/USD, XRP/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
