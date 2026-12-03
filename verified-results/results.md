# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T18:03:31.116551+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47168674733
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** da4442e900cc96f4dfc3a38e2b4a6e302b52251f (atomic ledger/results publication)
**Ledger generation:** 2892 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3876 | 92.428 | 99.115 | +7.83% | -0.60% | 0.63x | 1.8 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05006 | 80.073 | 87.386 | +4.99% | -0.73% | 0.63x | 2.0 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | PAXG/USD | 3731.76 | 78.103 | 74.080 | +2.82% | +0.13% | 1.34x | 1.3 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.832 | 77.056 | 83.380 | +7.27% | -0.81% | 0.77x | 4.8 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XAUT/USD | 3730.2 | 76.038 | 61.331 | +2.70% | +0.06% | 2.44x | 0.3 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | INJ/USD | 6.197 | 75.717 | 70.803 | +2.87% | +0.15% | 1.42x | 6.5 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SHX/USD | 0.003408 | 71.085 | 74.001 | +6.50% | -0.38% | 0.90x | 5.9 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | MORPHO/USD | 1.61196 | 70.737 | 57.523 | +4.41% | -0.36% | 5.74x | 18.6 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | TRIA/USD | 0.002556 | 69.898 | 70.507 | +6.23% | -0.20% | 1.04x | 7.8 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 10 | HYPE/USD | 64.88 | 54.464 | 60.983 | +1.07% | -0.60% | 0.65x | 3.1 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XPL/USD | 0.04689 | 49.865 | 52.661 | +3.17% | -0.63% | 1.04x | 6.4 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | OP/USD | 0.07305 | 47.060 | 45.046 | +1.93% | -0.19% | 1.30x | 4.1 | 2026-12-03T18:03:22.482486+00:00 | Not calibrated | WEAK 34/100 | HIGH 66/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 99.115 | 3.3876 | -0.60% | 0.63x |
| 2 | NIGHT/USD | 87.386 | 0.05006 | -0.73% | 0.63x |
| 3 | TRUMP/USD | 83.380 | 0.832 | -0.81% | 0.77x |
| 4 | PAXG/USD | 74.080 | 3731.76 | +0.13% | 1.34x |
| 5 | SHX/USD | 74.001 | 0.003408 | -0.38% | 0.90x |
| 6 | INJ/USD | 70.803 | 6.197 | +0.15% | 1.42x |
| 7 | TRIA/USD | 70.507 | 0.002556 | -0.20% | 1.04x |
| 8 | XAUT/USD | 61.331 | 3730.2 | +0.06% | 2.44x |
| 9 | HYPE/USD | 60.983 | 64.88 | -0.60% | 0.65x |
| 10 | MORPHO/USD | 57.523 | 1.61196 | -0.36% | 5.74x |
| 11 | XPL/USD | 52.661 | 0.04689 | -0.63% | 1.04x |
| 12 | OP/USD | 45.046 | 0.07305 | -0.19% | 1.30x |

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

- Persisted scans: 2892; predictions: 26407; observations: 1754189.
- Matured sampled outcomes across 1/6/24/48h: 73073; gap abstentions: 27915. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47168674733 · **Generation:** 2892 · **Legacy run:** 47168674733
**Main quote time:** 2026-12-03T18:03:31.116551+00:00 · **Legacy report time:** 2026-12-03T18:04:13.290728+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.3876 | 92.43 | -0.60% | 0.63x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | NIGHT/USD | 0.05006 | 80.07 | -0.73% | 0.63x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 3 | PAXG/USD ⭐ | 3731.76 | 78.10 | +0.13% | 1.34x | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | TRUMP/USD | 0.832 | 77.06 | -0.81% | 0.77x | WEAK 44/100 | HIGH 68/100 | Watch |
| 5 | XAUT/USD ⭐ | 3730.2 | 76.04 | +0.06% | 2.44x | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | INJ/USD ⭐ | 6.197 | 75.72 | +0.15% | 1.42x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | SHX/USD | 0.003408 | 71.08 | -0.38% | 0.90x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 8 | MORPHO/USD | 1.61196 | 70.74 | -0.36% | 5.74x | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |
| 9 | TRIA/USD | 0.002556 | 69.90 | -0.20% | 1.04x | MODERATE 45/100 | VERY_HIGH 80/100 | Watch |
| 10 | HYPE/USD | 64.88 | 54.46 | -0.60% | 0.65x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XPL/USD | 0.04689 | 49.87 | -0.63% | 1.04x | WEAK 35/100 | VERY_HIGH 73/100 | Watch |
| 12 | OP/USD | 0.07305 | 47.06 | -0.19% | 1.30x | WEAK 34/100 | HIGH 66/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3731.76 | 85.19 | +0.13% | 1.34x | 6845 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | XAUT/USD ⭐ | 3731.1 | 82.65 | +0.06% | 2.44x | 5399 | STRONG 96/100 | HIGH 55/100 | Watch |
| 3 | INJ/USD ⭐ | 6.204 | 79.67 | +0.15% | 1.42x | 13593 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PAXG/USD, XAUT/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
