# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T04:38:53.141810+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52679971226
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cfb0de719d18a83e76e0cb98cf4c1db291987256 (atomic ledger/results publication)
**Ledger generation:** 5896 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06215 | 94.423 | 83.178 | +5.91% | -0.75% | 6.85x | 9.7 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.0936 | 79.839 | 80.096 | +4.49% | +0.77% | 0.59x | 7.5 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003438 | 78.541 | 74.801 | +4.91% | -0.44% | 1.59x | 8.7 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.042 | 70.746 | 62.002 | +2.92% | +0.26% | 1.74x | 7.1 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | VVV/USD | 36.406 | 68.860 | 66.053 | +2.11% | +0.13% | 1.22x | 7.4 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1541.64 | 68.742 | 57.451 | +0.35% | -0.07% | 2.16x | 0.1 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 65.02 | 66.643 | 56.825 | +0.37% | +0.37% | 1.80x | 1.5 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ZEC/USD | 874.21 | 57.440 | 58.694 | +1.08% | +0.04% | 0.85x | 7.8 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 9 | BASED/USD | 0.06292 | 50.988 | 53.565 | +4.47% | +0.74% | 0.37x | 20.6 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | AKT/USD | 0.3545 | 50.413 | 34.829 | +1.37% | +1.00% | 2.06x | 11.3 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | AVNT/USD | 0.0489 | 46.428 | 72.773 | +8.64% | -4.29% | 0.51x | 6.1 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | WEAK 28/100 | EXTREME 92/100 | Do nothing | WATCH |
| 12 | ENSO/USD | 0.3237 | 44.419 | 41.469 | +2.63% | +1.19% | 0.70x | 15.5 | 2026-12-30T04:38:45.321600+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 83.178 | 0.06215 | -0.75% | 6.85x |
| 2 | CC/USD | 80.096 | 0.0936 | +0.77% | 0.59x |
| 3 | PENGU/USD | 74.801 | 0.003438 | -0.44% | 1.59x |
| 4 | AVNT/USD | 72.773 | 0.0489 | -4.29% | 0.51x |
| 5 | VVV/USD | 66.053 | 36.406 | +0.13% | 1.22x |
| 6 | NIGHT/USD | 62.002 | 0.042 | +0.26% | 1.74x |
| 7 | ZEC/USD | 58.694 | 874.21 | +0.04% | 0.85x |
| 8 | ETH/USD | 57.451 | 1541.64 | -0.07% | 2.16x |
| 9 | HYPE/USD | 56.825 | 65.02 | +0.37% | 1.80x |
| 10 | BASED/USD | 53.565 | 0.06292 | +0.74% | 0.37x |
| 11 | ENSO/USD | 41.469 | 0.3237 | +1.19% | 0.70x |
| 12 | AKT/USD | 34.829 | 0.3545 | +1.00% | 2.06x |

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

- Persisted scans: 5896; predictions: 56782; observations: 3560658.
- Matured sampled outcomes across 1/6/24/48h: 173029; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1161 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52679971226 · **Generation:** 5896 · **Legacy run:** 52679971226
**Main quote time:** 2026-12-30T04:38:53.141810+00:00 · **Legacy report time:** 2026-12-30T04:39:31.572926+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.06215 | 94.42 | -0.75% | 6.85x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | CC/USD | 0.0936 | 79.84 | +0.77% | 0.59x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | PENGU/USD | 0.003438 | 78.54 | -0.44% | 1.59x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.042 | 70.75 | +0.26% | 1.74x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 5 | VVV/USD ⭐ | 36.406 | 68.86 | +0.13% | 1.22x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD | 1541.64 | 68.74 | -0.07% | 2.16x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD ⭐ | 65.02 | 66.64 | +0.37% | 1.80x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 8 | ZEC/USD | 874.21 | 57.44 | +0.04% | 0.85x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 9 | BASED/USD | 0.06292 | 50.99 | +0.74% | 0.37x | MODERATE 45/100 | EXTREME 87/100 | Do nothing |
| 10 | AKT/USD | 0.3545 | 50.41 | +1.00% | 2.06x | STRONG 75/100 | VERY_HIGH 73/100 | Watch |
| 11 | AVNT/USD | 0.0489 | 46.43 | -4.29% | 0.51x | WEAK 28/100 | EXTREME 92/100 | Do nothing |
| 12 | ENSO/USD | 0.3237 | 44.42 | +1.19% | 0.70x | MODERATE 47/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.042 | 69.83 | +0.26% | 1.74x | 24203 | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 36.484 | 66.92 | +0.13% | 1.22x | 13928 | MODERATE 68/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD ⭐ | 65.02 | 54.59 | +0.37% | 1.80x | 19421 | STRONG 82/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, VVV/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
