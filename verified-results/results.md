# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T18:08:21.124504+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49610343149
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 41195e1ffea0eed99d19fe2f95d22720858885a8 (atomic ledger/results publication)
**Ledger generation:** 4277 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.44 | 100.064 | 80.806 | +4.14% | +0.85% | 24.10x | 6.3 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.0981 | 98.494 | 94.899 | +7.80% | -0.43% | 1.58x | 10.2 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | MODERATE 64/100 | HIGH 67/100 | Watch | WATCH |
| 3 | LINK/USD | 7.11748 | 92.088 | 74.069 | +3.30% | +0.60% | 9.06x | 8.1 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1417.51 | 86.605 | 68.650 | +2.45% | +0.59% | 3.73x | 7.1 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | QNT/USD | 115.47 | 85.961 | 71.048 | +3.85% | -0.02% | 3.67x | 7.8 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 6 | UNI/USD | 3.9315 | 82.809 | 64.512 | +3.66% | +0.66% | 6.11x | 7.7 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XRP/USD | 0.75829 | 80.970 | 66.662 | +1.73% | +0.61% | 2.12x | 0.9 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | SOL/USD | 56.33 | 76.400 | 59.242 | +0.86% | +0.43% | 6.44x | 3.5 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | CC/USD | 0.07327 | 65.234 | 66.134 | +4.75% | -0.37% | 1.09x | 12.3 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | XAUT/USD | 3707 | 63.742 | 46.859 | +1.65% | +0.38% | 4.00x | 0.3 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 11 | ADA/USD | 0.122494 | 62.270 | 68.094 | +4.07% | -0.03% | 0.43x | 14.6 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | TAO/USD | 146.7067 | 59.543 | 62.357 | +1.64% | +0.35% | 0.54x | 8.3 | 2026-12-15T18:08:14.255216+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.899 | 0.0981 | -0.43% | 1.58x |
| 2 | HYPE/USD | 80.806 | 63.44 | +0.85% | 24.10x |
| 3 | LINK/USD | 74.069 | 7.11748 | +0.60% | 9.06x |
| 4 | QNT/USD | 71.048 | 115.47 | -0.02% | 3.67x |
| 5 | ETH/USD | 68.650 | 1417.51 | +0.59% | 3.73x |
| 6 | ADA/USD | 68.094 | 0.122494 | -0.03% | 0.43x |
| 7 | XRP/USD | 66.662 | 0.75829 | +0.61% | 2.12x |
| 8 | CC/USD | 66.134 | 0.07327 | -0.37% | 1.09x |
| 9 | UNI/USD | 64.512 | 3.9315 | +0.66% | 6.11x |
| 10 | TAO/USD | 62.357 | 146.7067 | +0.35% | 0.54x |
| 11 | SOL/USD | 59.242 | 56.33 | +0.43% | 6.44x |
| 12 | XAUT/USD | 46.859 | 3707 | +0.38% | 4.00x |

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

- Persisted scans: 4277; predictions: 41236; observations: 2586559.
- Matured sampled outcomes across 1/6/24/48h: 122117; gap abstentions: 38075. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49610343149 · **Generation:** 4277 · **Legacy run:** 49610343149
**Main quote time:** 2026-12-15T18:08:21.124504+00:00 · **Legacy report time:** 2026-12-15T18:08:49.418178+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.44 | 100.06 | +0.85% | 24.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD | 0.0981 | 98.49 | -0.43% | 1.58x | MODERATE 64/100 | HIGH 67/100 | Watch |
| 3 | LINK/USD ⭐ | 7.11748 | 92.09 | +0.60% | 9.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1417.51 | 86.60 | +0.59% | 3.73x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | QNT/USD | 115.47 | 85.96 | -0.02% | 3.67x | STRONG 73/100 | HIGH 61/100 | Watch |
| 6 | UNI/USD | 3.9315 | 82.81 | +0.66% | 6.11x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD | 0.75829 | 80.97 | +0.61% | 2.12x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 8 | SOL/USD | 56.33 | 76.40 | +0.43% | 6.44x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 9 | CC/USD | 0.07327 | 65.23 | -0.37% | 1.09x | WEAK 38/100 | VERY_HIGH 74/100 | Watch |
| 10 | XAUT/USD | 3707 | 63.74 | +0.38% | 4.00x | STRONG 87/100 | HIGH 60/100 | Watch |
| 11 | ADA/USD | 0.122494 | 62.27 | -0.03% | 0.43x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | TAO/USD | 146.7067 | 59.54 | +0.35% | 0.54x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 63.48 | 100.00 | +0.85% | 24.10x | 16389 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD ⭐ | 7.11748 | 86.46 | +0.60% | 9.06x | 8495 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | STRK/USD | 0.0442 | 83.85 | +1.05% | 1.20x | 10810 | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 4 | INJ/USD | 4.782 | 81.10 | +0.19% | 3.40x | 5824 | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | CRV/USD | 0.12109 | 72.80 | +0.22% | 1.30x | 4336 | STRONG 81/100 | HIGH 60/100 | Watch |

**Same-run overlap:** HYPE/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
