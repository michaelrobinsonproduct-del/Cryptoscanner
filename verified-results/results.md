# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T06:12:24.813092+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47761597005
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 79816712ed99b255f07c886fcb9df377439a0d8f (atomic ledger/results publication)
**Ledger generation:** 3351 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 306.83 | 89.463 | 69.477 | +2.88% | +1.00% | 3.42x | 11.4 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 24.787 | 79.680 | 82.398 | +5.63% | +1.25% | 0.10x | 8.9 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1489.89 | 78.627 | 83.926 | +4.14% | +0.45% | 0.24x | 0.1 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XBT/USD | 48082.7 | 77.717 | 78.850 | +3.66% | +0.59% | 0.59x | 3.5 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | LTC/USD | 35.24 | 77.188 | 63.466 | +1.61% | -0.26% | 5.25x | 5.7 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78747 | 73.482 | 70.801 | +2.38% | +0.63% | 0.95x | 1.7 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.623e-06 | 72.722 | 74.981 | +3.25% | +0.95% | 0.30x | 5.5 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NIGHT/USD | 0.04682 | 66.031 | 64.380 | +3.17% | +0.32% | 1.00x | 6.4 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LINK/USD | 7.66046 | 60.267 | 63.300 | +1.53% | +0.02% | 0.69x | 4.8 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0499325 | 60.147 | 65.593 | +1.91% | +0.57% | 0.17x | 5.5 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 463.51 | 57.795 | 49.159 | +1.18% | +0.37% | 1.68x | 3.2 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 12 | TRX/USD | 0.265222 | 56.870 | 55.236 | +0.54% | +0.06% | 1.13x | 2.0 | 2026-12-07T06:12:17.313064+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 83.926 | 1489.89 | +0.45% | 0.24x |
| 2 | VVV/USD | 82.398 | 24.787 | +1.25% | 0.10x |
| 3 | XBT/USD | 78.850 | 48082.7 | +0.59% | 0.59x |
| 4 | PEPE/USD | 74.981 | 3.623e-06 | +0.95% | 0.30x |
| 5 | XRP/USD | 70.801 | 0.78747 | +0.63% | 0.95x |
| 6 | XMR/USD | 69.477 | 306.83 | +1.00% | 3.42x |
| 7 | XDG/USD | 65.593 | 0.0499325 | +0.57% | 0.17x |
| 8 | NIGHT/USD | 64.380 | 0.04682 | +0.32% | 1.00x |
| 9 | LTC/USD | 63.466 | 35.24 | -0.26% | 5.25x |
| 10 | LINK/USD | 63.300 | 7.66046 | +0.02% | 0.69x |
| 11 | TRX/USD | 55.236 | 0.265222 | +0.06% | 1.13x |
| 12 | BNB/USD | 49.159 | 463.51 | +0.37% | 1.68x |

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

- Persisted scans: 3351; predictions: 31136; observations: 2032472.
- Matured sampled outcomes across 1/6/24/48h: 88062; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47761597005 · **Generation:** 3351 · **Legacy run:** 47761597005
**Main quote time:** 2026-12-07T06:12:24.813092+00:00 · **Legacy report time:** 2026-12-07T06:12:52.288876+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 306.83 | 89.46 | +1.00% | 3.42x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD | 24.787 | 79.68 | +1.25% | 0.10x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD | 1489.89 | 78.63 | +0.45% | 0.24x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 4 | XBT/USD | 48082.7 | 77.72 | +0.59% | 0.59x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 5 | LTC/USD | 35.24 | 77.19 | -0.26% | 5.25x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.78747 | 73.48 | +0.63% | 0.95x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 7 | PEPE/USD | 3.623e-06 | 72.72 | +0.95% | 0.30x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | NIGHT/USD ⭐ | 0.04682 | 66.03 | +0.32% | 1.00x | STRONG 78/100 | HIGH 62/100 | Watch |
| 9 | LINK/USD | 7.66046 | 60.27 | +0.02% | 0.69x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0499325 | 60.15 | +0.57% | 0.17x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 463.51 | 57.80 | +0.37% | 1.68x | STRONG 74/100 | HIGH 55/100 | Watch |
| 12 | TRX/USD | 0.265222 | 56.87 | +0.06% | 1.13x | MODERATE 53/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 306.92 | 82.96 | +1.00% | 3.42x | 13752 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04676 | 75.13 | +0.32% | 1.00x | 22193 | STRONG 83/100 | HIGH 62/100 | Watch |
| 3 | RENDER/USD | 1.087 | 69.89 | +1.12% | 7.74x | 2799 | STRONG 85/100 | HIGH 66/100 | Watch |

**Same-run overlap:** XMR/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
