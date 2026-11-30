# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T16:24:41.424653+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46460574778
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** fee49976b7a1ed063f578c30bee395fbb13f9d01 (atomic ledger/results publication)
**Ledger generation:** 2466 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 785.59 | 104.956 | 84.306 | +4.69% | +1.13% | 2.69x | 7.0 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SKY/USD | 0.04976 | 86.880 | 75.564 | +6.21% | +0.81% | 1.73x | 8.0 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | USELESS/USD | 0.0795 | 81.876 | 71.211 | +10.02% | +1.41% | 1.36x | 18.9 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Watch | WATCH |
| 4 | 2Z/USD | 0.01721 | 78.263 | 61.813 | +9.76% | +0.29% | 4.39x | 29.0 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | STRONG 84/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.9743 | 77.639 | 56.930 | +0.68% | +1.14% | 2.60x | 5.7 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SYRUP/USD | 0.07205 | 65.037 | 55.676 | +4.86% | +0.66% | 1.61x | 19.4 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XNY/USD | 0.004919 | 63.588 | 59.616 | +9.92% | -0.43% | 1.61x | 32.5 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | WEAK 42/100 | EXTREME 85/100 | Do nothing | WATCH |
| 8 | XDG/USD | 0.05775 | 59.106 | 56.801 | +0.54% | +0.58% | 0.94x | 0.5 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | W/USD | 0.00894 | 52.178 | 32.663 | +0.90% | +0.90% | 5.16x | 10.1 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | DOT/USD | 0.644 | 51.030 | 46.497 | +2.11% | +1.08% | 0.91x | 1.6 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |
| 11 | AAVE/USD | 92.61 | 50.044 | 39.549 | +1.09% | +0.95% | 1.58x | 6.5 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 12 | AKT/USD | 0.4775 | 32.722 | 38.473 | +1.12% | +0.44% | 0.20x | 2.1 | 2026-11-30T16:24:35.205878+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 84.306 | 785.59 | +1.13% | 2.69x |
| 2 | SKY/USD | 75.564 | 0.04976 | +0.81% | 1.73x |
| 3 | USELESS/USD | 71.211 | 0.0795 | +1.41% | 1.36x |
| 4 | 2Z/USD | 61.813 | 0.01721 | +0.29% | 4.39x |
| 5 | XNY/USD | 59.616 | 0.004919 | -0.43% | 1.61x |
| 6 | NEAR/USD | 56.930 | 2.9743 | +1.14% | 2.60x |
| 7 | XDG/USD | 56.801 | 0.05775 | +0.58% | 0.94x |
| 8 | SYRUP/USD | 55.676 | 0.07205 | +0.66% | 1.61x |
| 9 | DOT/USD | 46.497 | 0.644 | +1.08% | 0.91x |
| 10 | AAVE/USD | 39.549 | 92.61 | +0.95% | 1.58x |
| 11 | AKT/USD | 38.473 | 0.4775 | +0.44% | 0.20x |
| 12 | W/USD | 32.663 | 0.00894 | +0.90% | 5.16x |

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

- Persisted scans: 2466; predictions: 21934; observations: 1494208.
- Matured sampled outcomes across 1/6/24/48h: 56861; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 192 (sampled only; not a success-rate estimate).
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

**Writer:** 46460574778 · **Generation:** 2466 · **Legacy run:** 46460574778
**Main quote time:** 2026-11-30T16:24:41.424653+00:00 · **Legacy report time:** 2026-11-30T16:25:46.184809+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 785.59 | 104.96 | +1.13% | 2.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04976 | 86.88 | +0.81% | 1.73x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 3 | USELESS/USD ⭐ | 0.0795 | 81.88 | +1.41% | 1.36x | STRONG 91/100 | HIGH 66/100 | Watch |
| 4 | 2Z/USD | 0.01721 | 78.26 | +0.29% | 4.39x | STRONG 84/100 | VERY_HIGH 79/100 | Watch |
| 5 | NEAR/USD | 2.9743 | 77.64 | +1.14% | 2.60x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | SYRUP/USD ⭐ | 0.07205 | 65.04 | +0.66% | 1.61x | STRONG 83/100 | VERY_HIGH 73/100 | Watch |
| 7 | XNY/USD ⭐ | 0.004919 | 63.59 | -0.43% | 1.61x | MODERATE 52/100 | EXTREME 85/100 | Do nothing |
| 8 | XDG/USD | 0.05775 | 59.11 | +0.58% | 0.94x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | W/USD | 0.00894 | 52.18 | +0.90% | 5.16x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 10 | DOT/USD | 0.644 | 51.03 | +1.08% | 0.91x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 11 | AAVE/USD | 92.61 | 50.04 | +0.95% | 1.58x | STRONG 70/100 | HIGH 60/100 | Watch |
| 12 | AKT/USD | 0.4775 | 32.72 | +0.44% | 0.20x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 789.97 | 99.39 | +2.76% | 2.60x | 25293 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.04967 | 81.81 | +0.95% | 1.60x | 6575 | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 3 | USELESS/USD ⭐ | 0.07958 | 78.10 | +1.09% | 1.72x | 2465 | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 4 | SYRUP/USD ⭐ | 0.07205 | 71.38 | +0.92% | 1.63x | 2071 | STRONG 81/100 | VERY_HIGH 79/100 | Watch |
| 5 | XNY/USD ⭐ | 0.004917 | 69.55 | +0.66% | 1.37x | 2109 | STRONG 80/100 | VERY_HIGH 79/100 | Watch |
| 6 | FUN/USD | 0.01168 | 68.02 | +0.86% | 1.10x | 5476 | MODERATE 69/100 | HIGH 67/100 | Watch |
| 7 | ATOM/USD | 1.1903 | 62.35 | +0.54% | 3.29x | 2769 | STRONG 81/100 | HIGH 66/100 | Watch |
| 8 | SENT/USD | 0.024469 | 56.88 | +1.05% | 1.11x | 3688 | MODERATE 58/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** ZEC/USD, SKY/USD, USELESS/USD, SYRUP/USD, XNY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
