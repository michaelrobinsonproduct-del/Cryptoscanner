# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T04:46:18.699493+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52902854361
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 301895f86c399a2d3cb7267a54104e931593359f (atomic ledger/results publication)
**Ledger generation:** 6017 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.10605 | 99.518 | 96.699 | +8.96% | +0.57% | 1.00x | 6.6 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.00382 | 95.136 | 88.883 | +7.54% | +0.79% | 1.23x | 5.2 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | STRONG 83/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.12182 | 86.055 | 76.709 | +3.57% | +1.08% | 1.40x | 6.6 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1645.81 | 86.052 | 76.799 | +3.21% | +0.14% | 1.86x | 1.4 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | STRK/USD | 0.08181 | 85.603 | 87.142 | +11.17% | +0.37% | 0.66x | 25.7 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.4 | 84.734 | 87.728 | +4.88% | +0.27% | 0.56x | 2.9 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.003698 | 79.747 | 91.161 | +6.20% | -0.82% | 0.27x | 8.1 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | DASH/USD | 35.89 | 79.662 | 84.390 | +4.90% | +0.02% | 0.52x | 9.8 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0480697 | 69.711 | 69.563 | +2.21% | +0.19% | 0.92x | 1.8 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XBT/USD | 51239.4 | 69.564 | 73.096 | +2.59% | +0.23% | 0.53x | 0.0 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5731 | 68.529 | 76.437 | +3.19% | +0.14% | 0.14x | 1.7 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.76831 | 67.992 | 65.630 | +1.56% | +0.06% | 1.20x | 0.5 | 2026-12-31T04:46:10.819810+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 96.699 | 0.10605 | +0.57% | 1.00x |
| 2 | PUMP/USD | 91.161 | 0.003698 | -0.82% | 0.27x |
| 3 | PENGU/USD | 88.883 | 0.00382 | +0.79% | 1.23x |
| 4 | HYPE/USD | 87.728 | 69.4 | +0.27% | 0.56x |
| 5 | STRK/USD | 87.142 | 0.08181 | +0.37% | 0.66x |
| 6 | DASH/USD | 84.390 | 35.89 | +0.02% | 0.52x |
| 7 | ETH/USD | 76.799 | 1645.81 | +0.14% | 1.86x |
| 8 | ALGO/USD | 76.709 | 0.12182 | +1.08% | 1.40x |
| 9 | SUI/USD | 76.437 | 0.5731 | +0.14% | 0.14x |
| 10 | XBT/USD | 73.096 | 51239.4 | +0.23% | 0.53x |
| 11 | XDG/USD | 69.563 | 0.0480697 | +0.19% | 0.92x |
| 12 | XRP/USD | 65.630 | 0.76831 | +0.06% | 1.20x |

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

- Persisted scans: 6017; predictions: 58224; observations: 3633817.
- Matured sampled outcomes across 1/6/24/48h: 178456; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1193 (sampled only; not a success-rate estimate).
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

**Writer:** 52902854361 · **Generation:** 6017 · **Legacy run:** 52902854361
**Main quote time:** 2026-12-31T04:46:18.699493+00:00 · **Legacy report time:** 2026-12-31T04:47:07.157114+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.10605 | 99.52 | +0.57% | 1.00x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.00382 | 95.14 | +0.79% | 1.23x | STRONG 93/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.12182 | 86.06 | +1.08% | 1.40x | STRONG 98/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1645.81 | 86.05 | +0.14% | 1.86x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | STRK/USD | 0.08181 | 85.60 | +0.37% | 0.66x | MODERATE 63/100 | VERY_HIGH 82/100 | Watch |
| 6 | HYPE/USD | 69.4 | 84.73 | +0.27% | 0.56x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 7 | PUMP/USD | 0.003698 | 79.75 | -0.82% | 0.27x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 8 | DASH/USD | 35.89 | 79.66 | +0.02% | 0.52x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD | 0.0480697 | 69.71 | +0.19% | 0.92x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 10 | XBT/USD | 51239.4 | 69.56 | +0.23% | 0.53x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5731 | 68.53 | +0.14% | 0.14x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.76831 | 67.99 | +0.06% | 1.20x | MODERATE 59/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1645.31 | 92.09 | +0.14% | 1.86x | 50482 | STRONG 91/100 | HIGH 55/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.00382 | 83.19 | +0.79% | 1.23x | 8667 | STRONG 87/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.12134 | 79.93 | +1.08% | 1.40x | 13069 | STRONG 95/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PENGU/USD, ALGO/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
