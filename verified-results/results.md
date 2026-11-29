# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T16:38:44.668885+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46284783434
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 1f8280618551e1a6213e4316a78eee7f13a1aaab (atomic ledger/results publication)
**Ledger generation:** 2326 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05536 | 96.913 | 89.987 | +5.13% | +1.16% | 1.11x | 1.8 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | STRONG 83/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 65.32 | 87.444 | 83.252 | +4.15% | +0.40% | 1.22x | 1.5 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SOL/USD | 72.12 | 81.512 | 70.595 | +2.33% | +0.17% | 2.01x | 1.4 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.511e-06 | 78.455 | 72.826 | +4.00% | +0.69% | 1.22x | 2.8 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZEC/USD | 735.72 | 70.598 | 70.981 | +2.29% | -0.63% | 1.27x | 0.1 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1661.87 | 69.302 | 61.693 | +0.96% | +0.29% | 1.61x | 0.1 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 59998.5 | 68.572 | 62.960 | +1.14% | +0.19% | 1.47x | 0.0 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0579403 | 64.114 | 62.416 | +2.18% | +0.16% | 1.09x | 1.2 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SUI/USD | 0.664 | 59.500 | 53.743 | +1.36% | +0.15% | 1.50x | 1.5 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LTC/USD | 44.19 | 58.113 | 54.950 | +0.96% | -0.11% | 1.37x | 2.3 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 11 | W/USD | 0.00914 | 57.363 | 62.803 | +5.30% | +0.11% | 0.40x | 10.9 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | WEAK 44/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | XRP/USD | 0.94629 | 54.825 | 59.983 | +0.75% | +0.11% | 0.43x | 0.5 | 2026-11-29T16:38:36.467865+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 89.987 | 0.05536 | +1.16% | 1.11x |
| 2 | HYPE/USD | 83.252 | 65.32 | +0.40% | 1.22x |
| 3 | PEPE/USD | 72.826 | 3.511e-06 | +0.69% | 1.22x |
| 4 | ZEC/USD | 70.981 | 735.72 | -0.63% | 1.27x |
| 5 | SOL/USD | 70.595 | 72.12 | +0.17% | 2.01x |
| 6 | XBT/USD | 62.960 | 59998.5 | +0.19% | 1.47x |
| 7 | W/USD | 62.803 | 0.00914 | +0.11% | 0.40x |
| 8 | XDG/USD | 62.416 | 0.0579403 | +0.16% | 1.09x |
| 9 | ETH/USD | 61.693 | 1661.87 | +0.29% | 1.61x |
| 10 | XRP/USD | 59.983 | 0.94629 | +0.11% | 0.43x |
| 11 | LTC/USD | 54.950 | 44.19 | -0.11% | 1.37x |
| 12 | SUI/USD | 53.743 | 0.664 | +0.15% | 1.50x |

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

- Persisted scans: 2326; predictions: 20325; observations: 1408948.
- Matured sampled outcomes across 1/6/24/48h: 51543; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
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

**Writer:** 46284783434 · **Generation:** 2326 · **Legacy run:** 46284783434
**Main quote time:** 2026-11-29T16:38:44.668885+00:00 · **Legacy report time:** 2026-11-29T16:39:30.389435+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05536 | 96.91 | +1.16% | 1.11x | STRONG 93/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 65.32 | 87.44 | +0.40% | 1.22x | STRONG 89/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD ⭐ | 72.12 | 81.51 | +0.17% | 2.01x | STRONG 96/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.511e-06 | 78.46 | +0.69% | 1.22x | STRONG 84/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD | 735.72 | 70.60 | -0.63% | 1.27x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD ⭐ | 1661.87 | 69.30 | +0.29% | 1.61x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 59998.5 | 68.57 | +0.19% | 1.47x | STRONG 79/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD ⭐ | 0.0579403 | 64.11 | +0.16% | 1.09x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 9 | SUI/USD | 0.664 | 59.50 | +0.15% | 1.50x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 10 | LTC/USD | 44.19 | 58.11 | -0.11% | 1.37x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 11 | W/USD | 0.00914 | 57.36 | +0.11% | 0.40x | WEAK 44/100 | EXTREME 88/100 | Do nothing |
| 12 | XRP/USD | 0.94629 | 54.83 | +0.11% | 0.43x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05522 | 100.00 | +1.16% | 1.11x | 20820 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 65.39 | 95.96 | +0.40% | 1.22x | 15153 | STRONG 93/100 | HIGH 62/100 | Watch |
| 3 | PEPE/USD ⭐ | 3.513e-06 | 92.00 | +0.69% | 1.22x | 6301 | STRONG 91/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD ⭐ | 72.14 | 82.02 | +0.17% | 2.01x | 35873 | STRONG 96/100 | HIGH 55/100 | Watch |
| 5 | LIGHTER/USD | 2.863 | 75.39 | +0.60% | 2.75x | 1988 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 6 | XBT/USD ⭐ | 60000 | 68.09 | +0.19% | 1.47x | 121141 | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0579402 | 67.13 | +0.16% | 1.09x | 6519 | MODERATE 69/100 | HIGH 62/100 | Watch |
| 8 | ETH/USD ⭐ | 1662.19 | 66.98 | +0.29% | 1.61x | 34477 | STRONG 88/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, HYPE/USD, SOL/USD, PEPE/USD, ETH/USD, XBT/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
