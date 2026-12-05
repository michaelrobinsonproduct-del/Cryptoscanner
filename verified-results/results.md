# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T09:00:05.168033+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47501477637
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 18a9dc4363888f536d5432610a2801c9d633360c (atomic ledger/results publication)
**Ledger generation:** 3106 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.7479 | 95.750 | 77.793 | +8.52% | +0.59% | 4.46x | 10.7 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.06816 | 86.479 | 83.152 | +5.59% | -2.33% | 25.29x | 1.5 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | STRONG 73/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | SUI/USD | 0.5691 | 84.167 | 71.285 | +2.58% | -0.05% | 2.31x | 3.5 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 22.593 | 83.919 | 82.099 | +4.51% | +0.38% | 0.99x | 8.9 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 5 | BNB/USD | 445.11 | 79.404 | 78.963 | +3.58% | +0.11% | 0.99x | 2.2 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ASTER/USD | 0.36007 | 72.275 | 73.510 | +5.76% | +0.16% | 0.80x | 12.2 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 7 | UNI/USD | 3.8318 | 71.965 | 73.678 | +3.04% | -0.10% | 0.88x | 5.2 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 8 | TON/USD | 0.734 | 71.951 | 78.192 | +6.84% | +0.27% | 0.24x | 13.6 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XLM/USD | 0.107153 | 71.917 | 76.476 | +3.29% | -0.17% | 0.63x | 3.1 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ENA/USD | 0.0884 | 70.712 | 77.344 | +4.00% | +0.00% | 0.34x | 11.3 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04528 | 70.700 | 72.827 | +2.86% | -0.02% | 0.80x | 4.4 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 12 | TAO/USD | 148.0999 | 70.529 | 75.803 | +3.36% | +0.22% | 0.36x | 5.4 | 2026-12-05T08:59:57.567682+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 83.152 | 0.06816 | -2.33% | 25.29x |
| 2 | VVV/USD | 82.099 | 22.593 | +0.38% | 0.99x |
| 3 | BNB/USD | 78.963 | 445.11 | +0.11% | 0.99x |
| 4 | TON/USD | 78.192 | 0.734 | +0.27% | 0.24x |
| 5 | TRUMP/USD | 77.793 | 0.7479 | +0.59% | 4.46x |
| 6 | ENA/USD | 77.344 | 0.0884 | +0.00% | 0.34x |
| 7 | XLM/USD | 76.476 | 0.107153 | -0.17% | 0.63x |
| 8 | TAO/USD | 75.803 | 148.0999 | +0.22% | 0.36x |
| 9 | UNI/USD | 73.678 | 3.8318 | -0.10% | 0.88x |
| 10 | ASTER/USD | 73.510 | 0.36007 | +0.16% | 0.80x |
| 11 | HBAR/USD | 72.827 | 0.04528 | -0.02% | 0.80x |
| 12 | SUI/USD | 71.285 | 0.5691 | -0.05% | 2.31x |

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

- Persisted scans: 3106; predictions: 28271; observations: 1883688.
- Matured sampled outcomes across 1/6/24/48h: 78048; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 417 (sampled only; not a success-rate estimate).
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

**Writer:** 47501477637 · **Generation:** 3106 · **Legacy run:** 47501477637
**Main quote time:** 2026-12-05T09:00:05.168033+00:00 · **Legacy report time:** 2026-12-05T09:00:31.441726+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7479 | 95.75 | +0.59% | 4.46x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | CC/USD | 0.06816 | 86.48 | -2.33% | 25.29x | STRONG 73/100 | HIGH 65/100 | Do nothing |
| 3 | SUI/USD | 0.5691 | 84.17 | -0.05% | 2.31x | STRONG 72/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD ⭐ | 22.593 | 83.92 | +0.38% | 0.99x | STRONG 82/100 | HIGH 62/100 | Watch |
| 5 | BNB/USD | 445.11 | 79.40 | +0.11% | 0.99x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 6 | ASTER/USD | 0.36007 | 72.27 | +0.16% | 0.80x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 7 | UNI/USD | 3.8318 | 71.96 | -0.10% | 0.88x | WEAK 41/100 | HIGH 68/100 | Watch |
| 8 | TON/USD ⭐ | 0.734 | 71.95 | +0.27% | 0.24x | STRONG 71/100 | VERY_HIGH 76/100 | Watch |
| 9 | XLM/USD | 0.107153 | 71.92 | -0.17% | 0.63x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 10 | ENA/USD | 0.0884 | 70.71 | +0.00% | 0.34x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 11 | HBAR/USD | 0.04528 | 70.70 | -0.02% | 0.80x | WEAK 40/100 | HIGH 68/100 | Watch |
| 12 | TAO/USD | 148.0999 | 70.53 | +0.22% | 0.36x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.7472 | 88.64 | +0.50% | 4.58x | 6191 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 22.506 | 86.40 | +0.08% | 1.29x | 13977 | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | TON/USD ⭐ | 0.734 | 79.24 | +0.41% | 1.50x | 6838 | STRONG 90/100 | HIGH 61/100 | Watch |

**Same-run overlap:** TRUMP/USD, VVV/USD, TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
