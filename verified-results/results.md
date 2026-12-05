# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T17:50:07.449921+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47549595038
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 16924dba713f6f47842ecb5ab1f2ba9846a8aacd (atomic ledger/results publication)
**Ledger generation:** 3150 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 2.984e-06 | 111.498 | 94.970 | +7.30% | +1.01% | 2.15x | 10.1 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.0911 | 108.603 | 88.963 | +7.18% | +1.12% | 2.40x | 22.1 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | STRONG 95/100 | HIGH 67/100 | Consider small entry | WATCH |
| 3 | HBAR/USD | 0.04661 | 104.976 | 94.040 | +5.88% | +1.02% | 1.58x | 4.3 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TRUMP/USD | 0.7396 | 95.242 | 76.366 | +7.31% | +0.78% | 2.73x | 10.9 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | XLM/USD | 0.109905 | 91.028 | 94.445 | +5.94% | +0.04% | 0.64x | 4.3 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.07541 | 83.258 | 67.204 | +10.18% | +0.57% | 2.32x | 36.0 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | STRONG 82/100 | HIGH 67/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.5663 | 82.177 | 67.743 | +2.07% | +0.87% | 2.01x | 3.5 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SKY/USD | 0.04306 | 81.055 | 75.132 | +7.65% | +0.87% | 1.16x | 11.6 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | UNI/USD | 3.7884 | 78.136 | 64.157 | +1.87% | +0.81% | 1.99x | 7.9 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | BILL/USD | 0.003425 | 78.029 | 71.611 | +7.70% | +0.85% | 1.21x | 11.7 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003433 | 75.465 | 57.388 | +1.27% | +0.62% | 4.72x | 5.8 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | ADA/USD | 0.123124 | 73.030 | 62.714 | +1.44% | +0.86% | 1.60x | 4.7 | 2026-12-05T17:49:59.391837+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 94.970 | 2.984e-06 | +1.01% | 2.15x |
| 2 | XLM/USD | 94.445 | 0.109905 | +0.04% | 0.64x |
| 3 | HBAR/USD | 94.040 | 0.04661 | +1.02% | 1.58x |
| 4 | ENA/USD | 88.963 | 0.0911 | +1.12% | 2.40x |
| 5 | TRUMP/USD | 76.366 | 0.7396 | +0.78% | 2.73x |
| 6 | SKY/USD | 75.132 | 0.04306 | +0.87% | 1.16x |
| 7 | BILL/USD | 71.611 | 0.003425 | +0.85% | 1.21x |
| 8 | SUI/USD | 67.743 | 0.5663 | +0.87% | 2.01x |
| 9 | USELESS/USD | 67.204 | 0.07541 | +0.57% | 2.32x |
| 10 | UNI/USD | 64.157 | 3.7884 | +0.81% | 1.99x |
| 11 | ADA/USD | 62.714 | 0.123124 | +0.86% | 1.60x |
| 12 | PENGU/USD | 57.388 | 0.003433 | +0.62% | 4.72x |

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

- Persisted scans: 3150; predictions: 28765; observations: 1910396.
- Matured sampled outcomes across 1/6/24/48h: 79858; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 424 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47549595038 · **Generation:** 3150 · **Legacy run:** 47549595038
**Main quote time:** 2026-12-05T17:50:07.449921+00:00 · **Legacy report time:** 2026-12-05T17:50:32.071073+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 2.984e-06 | 111.50 | +1.01% | 2.15x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.0911 | 108.60 | +1.12% | 2.40x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 3 | HBAR/USD ⭐ | 0.04661 | 104.98 | +1.02% | 1.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TRUMP/USD ⭐ | 0.7396 | 95.24 | +0.78% | 2.73x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | XLM/USD | 0.109905 | 91.03 | +0.04% | 0.64x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | USELESS/USD ⭐ | 0.07541 | 83.26 | +0.57% | 2.32x | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 7 | SUI/USD | 0.5663 | 82.18 | +0.87% | 2.01x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 8 | SKY/USD ⭐ | 0.04306 | 81.06 | +0.87% | 1.16x | STRONG 81/100 | VERY_HIGH 73/100 | Watch |
| 9 | UNI/USD | 3.7884 | 78.14 | +0.81% | 1.99x | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 10 | BILL/USD ⭐ | 0.003425 | 78.03 | +0.85% | 1.21x | STRONG 79/100 | VERY_HIGH 73/100 | Watch |
| 11 | PENGU/USD | 0.003433 | 75.47 | +0.62% | 4.72x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 12 | ADA/USD | 0.123124 | 73.03 | +0.86% | 1.60x | STRONG 82/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.449 | 100.00 | +1.41% | 1.53x | 20035 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.0904 | 94.89 | +1.57% | 2.29x | 11793 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | HBAR/USD ⭐ | 0.04653 | 92.50 | +1.02% | 1.58x | 36472 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD ⭐ | 2.984e-06 | 90.23 | +0.30% | 1.69x | 17076 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUMP/USD ⭐ | 0.737 | 83.48 | +1.02% | 2.23x | 5174 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | USELESS/USD ⭐ | 0.07495 | 83.09 | +0.57% | 2.32x | 6157 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 7 | TRIA/USD | 0.00183 | 77.00 | +0.94% | 1.95x | 3985 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |
| 8 | SKY/USD ⭐ | 0.04306 | 76.81 | +0.87% | 1.16x | 7034 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 9 | BILL/USD ⭐ | 0.003425 | 74.91 | +0.85% | 1.21x | 3490 | STRONG 82/100 | HIGH 67/100 | Watch |

**Same-run overlap:** PEPE/USD, ENA/USD, HBAR/USD, TRUMP/USD, USELESS/USD, SKY/USD, BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
