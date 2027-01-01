# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T20:17:03.385982+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53192854972
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 84fc36d0d3705c27b3f268374e3bfbe94197d8e2 (atomic ledger/results publication)
**Ledger generation:** 6182 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.6634 | 92.550 | 96.802 | +6.65% | -0.04% | 0.60x | 6.4 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | VVV/USD | 38.042 | 87.033 | 96.848 | +9.51% | -0.63% | 0.33x | 6.3 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1305 | 86.961 | 83.292 | +6.79% | -0.68% | 1.71x | 7.7 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 72.53 | 86.059 | 79.818 | +3.64% | -0.55% | 1.90x | 1.4 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04238 | 81.380 | 65.789 | +4.46% | +0.12% | 3.15x | 2.4 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 6 | USELESS/USD | 0.1043 | 78.715 | 79.616 | +7.40% | -0.34% | 1.08x | 9.6 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.76473 | 74.943 | 75.538 | +4.84% | -0.08% | 0.98x | 6.1 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XRP/USD | 0.7488 | 64.033 | 64.437 | +1.36% | -0.15% | 1.03x | 0.1 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5581 | 62.944 | 60.489 | +1.64% | -0.18% | 1.33x | 1.8 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.003789 | 58.666 | 65.614 | +3.19% | -0.60% | 0.61x | 5.3 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.126915 | 57.893 | 65.890 | +1.86% | -0.26% | 0.33x | 4.3 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SOL/USD | 60.56 | 57.532 | 63.901 | +1.39% | -0.10% | 0.41x | 1.7 | 2027-01-01T20:16:57.667389+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.848 | 38.042 | -0.63% | 0.33x |
| 2 | NEAR/USD | 96.802 | 2.6634 | -0.04% | 0.60x |
| 3 | ENA/USD | 83.292 | 0.1305 | -0.68% | 1.71x |
| 4 | HYPE/USD | 79.818 | 72.53 | -0.55% | 1.90x |
| 5 | USELESS/USD | 79.616 | 0.1043 | -0.34% | 1.08x |
| 6 | DGAI/USD | 75.538 | 0.76473 | -0.08% | 0.98x |
| 7 | ADA/USD | 65.890 | 0.126915 | -0.26% | 0.33x |
| 8 | NIGHT/USD | 65.789 | 0.04238 | +0.12% | 3.15x |
| 9 | PUMP/USD | 65.614 | 0.003789 | -0.60% | 0.61x |
| 10 | XRP/USD | 64.437 | 0.7488 | -0.15% | 1.03x |
| 11 | SOL/USD | 63.901 | 60.56 | -0.10% | 0.41x |
| 12 | SUI/USD | 60.489 | 0.5581 | -0.18% | 1.33x |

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

- Persisted scans: 6182; predictions: 60075; observations: 3733732.
- Matured sampled outcomes across 1/6/24/48h: 187011; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1407 (sampled only; not a success-rate estimate).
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

**Writer:** 53192854972 · **Generation:** 6182 · **Legacy run:** 53192854972
**Main quote time:** 2027-01-01T20:17:03.385982+00:00 · **Legacy report time:** 2027-01-01T20:17:39.267531+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.6634 | 92.55 | -0.04% | 0.60x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | VVV/USD | 38.042 | 87.03 | -0.63% | 0.33x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 3 | ENA/USD | 0.1305 | 86.96 | -0.68% | 1.71x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 72.53 | 86.06 | -0.55% | 1.90x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.04238 | 81.38 | +0.12% | 3.15x | STRONG 96/100 | HIGH 60/100 | Watch |
| 6 | USELESS/USD | 0.1043 | 78.72 | -0.34% | 1.08x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 7 | DGAI/USD | 0.76473 | 74.94 | -0.08% | 0.98x | WEAK 42/100 | HIGH 68/100 | Watch |
| 8 | XRP/USD | 0.7488 | 64.03 | -0.15% | 1.03x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | SUI/USD | 0.5581 | 62.94 | -0.18% | 1.33x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 10 | PUMP/USD | 0.003789 | 58.67 | -0.60% | 0.61x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ADA/USD | 0.126915 | 57.89 | -0.26% | 0.33x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SOL/USD | 60.56 | 57.53 | -0.10% | 0.41x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04238 | 92.08 | +0.12% | 3.15x | 5294 | STRONG 100/100 | HIGH 60/100 | Watch |
| 2 | QNT/USD | 130.55 | 81.74 | +0.35% | 1.01x | 5905 | STRONG 71/100 | HIGH 68/100 | Watch |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
