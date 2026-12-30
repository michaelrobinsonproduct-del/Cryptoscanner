# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T04:49:27.079546+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52681262252
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0fec86426be9c1014ca22172a1b0a8bc3d0ed982 (atomic ledger/results publication)
**Ledger generation:** 5897 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.003444 | 92.103 | 76.226 | +5.10% | +0.18% | 2.51x | 8.7 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.09352 | 82.861 | 82.734 | +4.40% | +0.32% | 0.85x | 1.1 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06176 | 79.494 | 77.638 | +5.25% | +0.02% | 1.18x | 11.3 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 4 | VVV/USD | 36.371 | 68.597 | 64.956 | +2.01% | -0.20% | 1.46x | 8.2 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.042 | 59.395 | 64.389 | +2.92% | +0.10% | 0.45x | 2.4 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZEC/USD | 877.54 | 58.210 | 62.483 | +1.47% | +0.31% | 0.42x | 5.6 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1541.04 | 56.010 | 57.178 | +0.32% | +0.06% | 0.85x | 0.1 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AVNT/USD | 0.04913 | 54.078 | 59.587 | +9.15% | -0.36% | 0.63x | 32.5 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | WEAK 22/100 | EXTREME 100/100 | Do nothing | WATCH |
| 9 | HYPE/USD | 65.09 | 51.646 | 57.581 | +0.48% | -0.11% | 0.46x | 1.5 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BASED/USD | 0.06289 | 49.779 | 50.854 | +4.42% | +1.25% | 0.27x | 25.4 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | ENSO/USD | 0.3237 | 47.151 | 46.112 | +2.63% | +0.31% | 0.95x | 6.2 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | UNI/USD | 4.5291 | 36.965 | 45.240 | +0.35% | -0.06% | 0.20x | 6.0 | 2026-12-30T04:49:20.119990+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 82.734 | 0.09352 | +0.32% | 0.85x |
| 2 | STRK/USD | 77.638 | 0.06176 | +0.02% | 1.18x |
| 3 | PENGU/USD | 76.226 | 0.003444 | +0.18% | 2.51x |
| 4 | VVV/USD | 64.956 | 36.371 | -0.20% | 1.46x |
| 5 | NIGHT/USD | 64.389 | 0.042 | +0.10% | 0.45x |
| 6 | ZEC/USD | 62.483 | 877.54 | +0.31% | 0.42x |
| 7 | AVNT/USD | 59.587 | 0.04913 | -0.36% | 0.63x |
| 8 | HYPE/USD | 57.581 | 65.09 | -0.11% | 0.46x |
| 9 | ETH/USD | 57.178 | 1541.04 | +0.06% | 0.85x |
| 10 | BASED/USD | 50.854 | 0.06289 | +1.25% | 0.27x |
| 11 | ENSO/USD | 46.112 | 0.3237 | +0.31% | 0.95x |
| 12 | UNI/USD | 45.240 | 4.5291 | -0.06% | 0.20x |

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

- Persisted scans: 5897; predictions: 56794; observations: 3561263.
- Matured sampled outcomes across 1/6/24/48h: 173066; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1161 (sampled only; not a success-rate estimate).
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

**Writer:** 52681262252 · **Generation:** 5897 · **Legacy run:** 52681262252
**Main quote time:** 2026-12-30T04:49:27.079546+00:00 · **Legacy report time:** 2026-12-30T04:50:10.329034+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003444 | 92.10 | +0.18% | 2.51x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.09352 | 82.86 | +0.32% | 0.85x | STRONG 71/100 | HIGH 62/100 | Watch |
| 3 | STRK/USD | 0.06176 | 79.49 | +0.02% | 1.18x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 4 | VVV/USD | 36.371 | 68.60 | -0.20% | 1.46x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD | 0.042 | 59.40 | +0.10% | 0.45x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZEC/USD | 877.54 | 58.21 | +0.31% | 0.42x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1541.04 | 56.01 | +0.06% | 0.85x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 8 | AVNT/USD | 0.04913 | 54.08 | -0.36% | 0.63x | WEAK 22/100 | EXTREME 100/100 | Do nothing |
| 9 | HYPE/USD | 65.09 | 51.65 | -0.11% | 0.46x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BASED/USD | 0.06289 | 49.78 | +1.25% | 0.27x | MODERATE 45/100 | EXTREME 87/100 | Do nothing |
| 11 | ENSO/USD | 0.3237 | 47.15 | +0.31% | 0.95x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |
| 12 | UNI/USD | 4.5291 | 36.96 | -0.06% | 0.20x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003434 | 94.99 | +0.67% | 2.22x | 9327 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
