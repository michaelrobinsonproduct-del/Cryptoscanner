# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T08:04:53.208258+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52707610366
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a7db47dd6627bf5670fee2cb6a6c649fe7d2ce48 (atomic ledger/results publication)
**Ledger generation:** 5915 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 947.42 | 112.475 | 97.728 | +9.55% | -0.05% | 4.18x | 4.5 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11938 | 102.767 | 85.748 | +5.05% | +0.40% | 3.92x | 9.2 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.09832 | 99.669 | 98.982 | +9.76% | +0.99% | 0.57x | 2.0 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04463 | 95.427 | 92.784 | +9.36% | +0.99% | 0.77x | 6.7 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 5 | STRK/USD | 0.06389 | 91.635 | 89.455 | +8.88% | -0.99% | 1.71x | 9.4 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.35 | 87.841 | 72.607 | +3.09% | +0.05% | 5.54x | 8.1 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PENGU/USD | 0.00364 | 83.368 | 90.059 | +11.08% | -2.04% | 1.35x | 11.0 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 8 | DASH/USD | 32.165 | 80.010 | 77.809 | +10.14% | +0.65% | 0.89x | 17.4 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | MODERATE 65/100 | HIGH 68/100 | Watch | WATCH |
| 9 | VVV/USD | 36.228 | 75.475 | 63.508 | +1.61% | -0.61% | 10.44x | 5.5 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.75563 | 70.582 | 60.480 | +0.80% | -0.03% | 2.02x | 0.3 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XBT/USD | 48558 | 67.436 | 62.788 | +1.11% | -0.11% | 1.52x | 0.0 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 12 | ETH/USD | 1573.06 | 67.258 | 70.656 | +2.40% | -0.10% | 0.71x | 2.3 | 2026-12-30T08:04:44.345897+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.982 | 0.09832 | +0.99% | 0.57x |
| 2 | ZEC/USD | 97.728 | 947.42 | -0.05% | 4.18x |
| 3 | NIGHT/USD | 92.784 | 0.04463 | +0.99% | 0.77x |
| 4 | PENGU/USD | 90.059 | 0.00364 | -2.04% | 1.35x |
| 5 | STRK/USD | 89.455 | 0.06389 | -0.99% | 1.71x |
| 6 | ALGO/USD | 85.748 | 0.11938 | +0.40% | 3.92x |
| 7 | DASH/USD | 77.809 | 32.165 | +0.65% | 0.89x |
| 8 | NEAR/USD | 72.607 | 2.35 | +0.05% | 5.54x |
| 9 | ETH/USD | 70.656 | 1573.06 | -0.10% | 0.71x |
| 10 | VVV/USD | 63.508 | 36.228 | -0.61% | 10.44x |
| 11 | XBT/USD | 62.788 | 48558 | -0.11% | 1.52x |
| 12 | XRP/USD | 60.480 | 0.75563 | -0.03% | 2.02x |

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

- Persisted scans: 5915; predictions: 57010; observations: 3572138.
- Matured sampled outcomes across 1/6/24/48h: 173768; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1167 (sampled only; not a success-rate estimate).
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

**Writer:** 52707610366 · **Generation:** 5915 · **Legacy run:** 52707610366
**Main quote time:** 2026-12-30T08:04:53.208258+00:00 · **Legacy report time:** 2026-12-30T08:05:42.227525+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 947.42 | 112.47 | -0.05% | 4.18x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.11938 | 102.77 | +0.40% | 3.92x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD | 0.09832 | 99.67 | +0.99% | 0.57x | STRONG 80/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD | 0.04463 | 95.43 | +0.99% | 0.77x | STRONG 78/100 | HIGH 62/100 | Watch |
| 5 | STRK/USD | 0.06389 | 91.63 | -0.99% | 1.71x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | NEAR/USD | 2.35 | 87.84 | +0.05% | 5.54x | STRONG 89/100 | HIGH 55/100 | Watch |
| 7 | PENGU/USD | 0.00364 | 83.37 | -2.04% | 1.35x | MODERATE 57/100 | VERY_HIGH 71/100 | Do nothing |
| 8 | DASH/USD | 32.165 | 80.01 | +0.65% | 0.89x | MODERATE 65/100 | HIGH 68/100 | Watch |
| 9 | VVV/USD | 36.228 | 75.48 | -0.61% | 10.44x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.75563 | 70.58 | -0.03% | 2.02x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 11 | XBT/USD | 48558 | 67.44 | -0.11% | 1.52x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 12 | ETH/USD | 1573.06 | 67.26 | -0.10% | 0.71x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 947.77 | 100.00 | +0.16% | 4.78x | 58456 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.11947 | 92.60 | +0.09% | 2.43x | 12607 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | TIA/USD | 0.2482 | 79.58 | +0.16% | 1.50x | 2581 | STRONG 75/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ZEC/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
