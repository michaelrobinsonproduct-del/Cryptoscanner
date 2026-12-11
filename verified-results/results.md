# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T23:26:20.525591+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48896860449
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 90628b926809ba6effeed950be4adf1a5fa4a80f (atomic ledger/results publication)
**Ledger generation:** 3843 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.57 | 94.915 | 97.407 | +7.05% | -0.67% | 1.09x | 5.2 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XLM/USD | 0.123541 | 89.097 | 89.429 | +5.33% | +0.52% | 0.71x | 3.5 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5758 | 75.883 | 59.752 | +0.98% | +0.23% | 3.44x | 1.7 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ALGO/USD | 0.10122 | 73.864 | 84.340 | +4.83% | -0.58% | 0.24x | 8.9 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | TON/USD | 0.782 | 72.415 | 62.200 | +5.25% | +0.13% | 1.96x | 12.8 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 6 | SENT/USD | 0.025621 | 68.624 | 72.287 | +10.39% | -0.22% | 0.74x | 7.4 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | WEAK 39/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | BCH/USD | 188.66 | 68.306 | 61.923 | +3.81% | -0.35% | 1.81x | 3.7 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XPL/USD | 0.025 | 63.616 | 68.578 | +6.20% | -1.76% | 1.39x | 16.0 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0472222 | 63.010 | 53.475 | +0.70% | -0.01% | 1.96x | 0.5 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ADA/USD | 0.124809 | 62.518 | 46.704 | +0.42% | +0.16% | 3.28x | 3.8 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LINK/USD | 7.21042 | 60.908 | 57.368 | +0.52% | +0.20% | 1.26x | 2.5 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 12 | TAO/USD | 145.5347 | 58.087 | 55.873 | +0.60% | +0.31% | 1.06x | 1.4 | 2026-12-11T23:26:13.667689+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.407 | 38.57 | -0.67% | 1.09x |
| 2 | XLM/USD | 89.429 | 0.123541 | +0.52% | 0.71x |
| 3 | ALGO/USD | 84.340 | 0.10122 | -0.58% | 0.24x |
| 4 | SENT/USD | 72.287 | 0.025621 | -0.22% | 0.74x |
| 5 | XPL/USD | 68.578 | 0.025 | -1.76% | 1.39x |
| 6 | TON/USD | 62.200 | 0.782 | +0.13% | 1.96x |
| 7 | BCH/USD | 61.923 | 188.66 | -0.35% | 1.81x |
| 8 | SUI/USD | 59.752 | 0.5758 | +0.23% | 3.44x |
| 9 | LINK/USD | 57.368 | 7.21042 | +0.20% | 1.26x |
| 10 | TAO/USD | 55.873 | 145.5347 | +0.31% | 1.06x |
| 11 | XDG/USD | 53.475 | 0.0472222 | -0.01% | 1.96x |
| 12 | ADA/USD | 46.704 | 0.124809 | +0.16% | 3.28x |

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

- Persisted scans: 3843; predictions: 36367; observations: 2325928.
- Matured sampled outcomes across 1/6/24/48h: 104630; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 756 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48896860449 · **Generation:** 3843 · **Legacy run:** 48896860449
**Main quote time:** 2026-12-11T23:26:20.525591+00:00 · **Legacy report time:** 2026-12-11T23:27:07.300728+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.57 | 94.91 | -0.67% | 1.09x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 2 | XLM/USD | 0.123541 | 89.10 | +0.52% | 0.71x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 3 | SUI/USD | 0.5758 | 75.88 | +0.23% | 3.44x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | ALGO/USD | 0.10122 | 73.86 | -0.58% | 0.24x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 5 | TON/USD ⭐ | 0.782 | 72.41 | +0.13% | 1.96x | STRONG 76/100 | HIGH 66/100 | Watch |
| 6 | SENT/USD | 0.025621 | 68.62 | -0.22% | 0.74x | WEAK 39/100 | EXTREME 88/100 | Do nothing |
| 7 | BCH/USD | 188.66 | 68.31 | -0.35% | 1.81x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 8 | XPL/USD | 0.025 | 63.62 | -1.76% | 1.39x | MODERATE 47/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XDG/USD | 0.0472222 | 63.01 | -0.01% | 1.96x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 10 | ADA/USD | 0.124809 | 62.52 | +0.16% | 3.28x | STRONG 76/100 | HIGH 55/100 | Watch |
| 11 | LINK/USD | 7.21042 | 60.91 | +0.20% | 1.26x | MODERATE 55/100 | HIGH 55/100 | Watch |
| 12 | TAO/USD | 145.5347 | 58.09 | +0.31% | 1.06x | MODERATE 64/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD ⭐ | 0.782 | 66.96 | +0.13% | 1.96x | 1635 | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** TON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
