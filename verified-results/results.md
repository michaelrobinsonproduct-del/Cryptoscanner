# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T06:23:42.137322+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47762856884
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9e511a47fc7a45f16e2f932bf0aff51d53834ecd (atomic ledger/results publication)
**Ledger generation:** 3352 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47988 | 92.663 | 79.168 | +3.45% | +0.26% | 2.22x | 0.0 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1487.05 | 84.174 | 82.537 | +3.94% | +0.18% | 1.07x | 0.1 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.622e-06 | 78.972 | 74.780 | +3.22% | +1.57% | 0.64x | 5.5 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | VVV/USD | 24.819 | 73.460 | 81.894 | +5.77% | -0.06% | 0.19x | 12.1 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78885 | 72.834 | 72.819 | +2.55% | +0.77% | 0.62x | 0.1 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XMR/USD | 306.53 | 71.001 | 60.745 | +2.78% | +0.95% | 1.55x | 27.5 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 7 | TRX/USD | 0.265009 | 70.515 | 55.100 | +0.45% | +0.08% | 3.74x | 1.4 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0499597 | 69.611 | 68.575 | +1.96% | +0.55% | 0.83x | 0.3 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SOL/USD | 61.79 | 68.084 | 60.707 | +1.05% | +0.62% | 1.43x | 3.2 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LINK/USD | 7.65228 | 66.869 | 61.155 | +1.42% | +0.39% | 1.38x | 7.6 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TAO/USD | 157.0458 | 66.518 | 61.118 | +1.21% | +0.32% | 1.38x | 4.7 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5952 | 60.781 | 63.582 | +1.47% | +0.51% | 0.47x | 3.4 | 2026-12-07T06:23:33.786648+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 82.537 | 1487.05 | +0.18% | 1.07x |
| 2 | VVV/USD | 81.894 | 24.819 | -0.06% | 0.19x |
| 3 | XBT/USD | 79.168 | 47988 | +0.26% | 2.22x |
| 4 | PEPE/USD | 74.780 | 3.622e-06 | +1.57% | 0.64x |
| 5 | XRP/USD | 72.819 | 0.78885 | +0.77% | 0.62x |
| 6 | XDG/USD | 68.575 | 0.0499597 | +0.55% | 0.83x |
| 7 | SUI/USD | 63.582 | 0.5952 | +0.51% | 0.47x |
| 8 | LINK/USD | 61.155 | 7.65228 | +0.39% | 1.38x |
| 9 | TAO/USD | 61.118 | 157.0458 | +0.32% | 1.38x |
| 10 | XMR/USD | 60.745 | 306.53 | +0.95% | 1.55x |
| 11 | SOL/USD | 60.707 | 61.79 | +0.62% | 1.43x |
| 12 | TRX/USD | 55.100 | 0.265009 | +0.08% | 3.74x |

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

- Persisted scans: 3352; predictions: 31148; observations: 2033080.
- Matured sampled outcomes across 1/6/24/48h: 88098; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47762856884 · **Generation:** 3352 · **Legacy run:** 47762856884
**Main quote time:** 2026-12-07T06:23:42.137322+00:00 · **Legacy report time:** 2026-12-07T06:24:12.593003+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47988 | 92.66 | +0.26% | 2.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1487.05 | 84.17 | +0.18% | 1.07x | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | PEPE/USD | 3.622e-06 | 78.97 | +1.57% | 0.64x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 4 | VVV/USD | 24.819 | 73.46 | -0.06% | 0.19x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 5 | XRP/USD | 0.78885 | 72.83 | +0.77% | 0.62x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | XMR/USD ⭐ | 306.53 | 71.00 | +0.95% | 1.55x | STRONG 81/100 | HIGH 67/100 | Consider small entry |
| 7 | TRX/USD | 0.265009 | 70.52 | +0.08% | 3.74x | STRONG 80/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD | 0.0499597 | 69.61 | +0.55% | 0.83x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 9 | SOL/USD | 61.79 | 68.08 | +0.62% | 1.43x | STRONG 79/100 | HIGH 55/100 | Watch |
| 10 | LINK/USD | 7.65228 | 66.87 | +0.39% | 1.38x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | TAO/USD | 157.0458 | 66.52 | +0.32% | 1.38x | STRONG 78/100 | HIGH 55/100 | Watch |
| 12 | SUI/USD | 0.5952 | 60.78 | +0.51% | 0.47x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1487.3 | 100.00 | +0.18% | 1.07x | 55067 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD ⭐ | 48009.6 | 99.62 | +0.26% | 2.22x | 191487 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | AKE/USD | 0.00050721 | 77.15 | +1.66% | 1.13x | 6940 | MODERATE 64/100 | VERY_HIGH 79/100 | Watch |
| 4 | XMR/USD ⭐ | 306.07 | 73.60 | +0.95% | 1.55x | 13794 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 5 | AERO/USD | 0.3356 | 71.05 | +0.39% | 4.20x | 2871 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** XBT/USD, ETH/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
