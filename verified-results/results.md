# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T03:25:48.425880+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49966659630
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c7576dab2867448d9cf55e638f15fe2d4bf36973 (atomic ledger/results publication)
**Ledger generation:** 4452 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.23913 | 94.629 | 74.350 | +4.07% | +1.06% | 5.98x | 6.6 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LIGHTER/USD | 2.475 | 83.189 | 71.080 | +6.64% | +1.10% | 1.66x | 16.2 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 66.52 | 80.064 | 86.326 | +4.69% | -0.33% | 0.54x | 3.0 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ETH/USD | 1391.42 | 77.653 | 71.763 | +2.40% | -0.09% | 1.63x | 0.1 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 55.24 | 72.299 | 68.185 | +2.01% | -0.09% | 1.46x | 1.8 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XBT/USD | 44793.1 | 69.926 | 67.916 | +1.85% | -0.10% | 1.25x | 0.0 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03367 | 68.554 | 67.773 | +3.57% | +0.18% | 0.99x | 8.9 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002517 | 63.331 | 60.803 | +3.92% | +0.76% | 0.87x | 7.9 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XMR/USD | 352.86 | 62.137 | 65.541 | +2.70% | -0.70% | 1.01x | 8.8 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 10 | TAO/USD | 153.9998 | 58.004 | 64.541 | +1.84% | +0.01% | 0.34x | 6.7 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0446963 | 57.615 | 54.104 | +1.53% | -0.01% | 1.36x | 0.0 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XRP/USD | 0.74001 | 56.744 | 61.752 | +0.99% | -0.13% | 0.56x | 0.4 | 2026-12-17T03:25:40.331409+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 86.326 | 66.52 | -0.33% | 0.54x |
| 2 | LINK/USD | 74.350 | 7.23913 | +1.06% | 5.98x |
| 3 | ETH/USD | 71.763 | 1391.42 | -0.09% | 1.63x |
| 4 | LIGHTER/USD | 71.080 | 2.475 | +1.10% | 1.66x |
| 5 | SOL/USD | 68.185 | 55.24 | -0.09% | 1.46x |
| 6 | XBT/USD | 67.916 | 44793.1 | -0.10% | 1.25x |
| 7 | NIGHT/USD | 67.773 | 0.03367 | +0.18% | 0.99x |
| 8 | XMR/USD | 65.541 | 352.86 | -0.70% | 1.01x |
| 9 | TAO/USD | 64.541 | 153.9998 | +0.01% | 0.34x |
| 10 | XRP/USD | 61.752 | 0.74001 | -0.13% | 0.56x |
| 11 | PUMP/USD | 60.803 | 0.002517 | +0.76% | 0.87x |
| 12 | XDG/USD | 54.104 | 0.0446963 | -0.01% | 1.36x |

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

- Persisted scans: 4452; predictions: 43296; observations: 2691305.
- Matured sampled outcomes across 1/6/24/48h: 127552; gap abstentions: 40630. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49966659630 · **Generation:** 4452 · **Legacy run:** 49966659630
**Main quote time:** 2026-12-17T03:25:48.425880+00:00 · **Legacy report time:** 2026-12-17T03:26:25.317125+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.23913 | 94.63 | +1.06% | 5.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LIGHTER/USD ⭐ | 2.475 | 83.19 | +1.10% | 1.66x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 3 | HYPE/USD | 66.52 | 80.06 | -0.33% | 0.54x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 4 | ETH/USD | 1391.42 | 77.65 | -0.09% | 1.63x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 55.24 | 72.30 | -0.09% | 1.46x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 6 | XBT/USD | 44793.1 | 69.93 | -0.10% | 1.25x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD | 0.03367 | 68.55 | +0.18% | 0.99x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | PUMP/USD | 0.002517 | 63.33 | +0.76% | 0.87x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 9 | XMR/USD | 352.86 | 62.14 | -0.70% | 1.01x | WEAK 41/100 | HIGH 68/100 | Watch |
| 10 | TAO/USD | 153.9998 | 58.00 | +0.01% | 0.34x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | XDG/USD | 0.0446963 | 57.62 | -0.01% | 1.36x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 12 | XRP/USD | 0.74001 | 56.74 | -0.13% | 0.56x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.2523 | 95.89 | +1.06% | 5.98x | 6421 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LIGHTER/USD ⭐ | 2.475 | 78.46 | +1.10% | 1.66x | 2757 | STRONG 94/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** LINK/USD, LIGHTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
