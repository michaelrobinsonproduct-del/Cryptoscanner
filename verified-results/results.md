# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T06:14:27.051048+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52462030627
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ad322abc488930a6685180ba0298ff169302282e (atomic ledger/results publication)
**Ledger generation:** 5764 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.521 | 80.253 | 65.279 | +2.19% | -0.01% | 3.64x | 10.1 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ZEC/USD | 827.02 | 67.064 | 61.564 | +1.22% | +0.32% | 1.39x | 4.0 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0475856 | 65.364 | 53.887 | +0.27% | -0.18% | 2.24x | 0.5 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2445 | 57.377 | 65.147 | +1.74% | +0.18% | 0.13x | 4.0 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5604 | 55.964 | 58.432 | +0.79% | -0.02% | 0.76x | 1.8 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | LINK/USD | 7.69085 | 54.817 | 53.101 | +1.45% | +0.17% | 1.09x | 3.5 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.11016 | 53.942 | 62.211 | +3.33% | -0.47% | 0.41x | 11.8 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | GRASS/USD | 0.308 | 50.276 | 57.564 | +4.66% | -0.29% | 0.42x | 13.0 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | WEAK 25/100 | EXTREME 94/100 | Do nothing | WATCH |
| 9 | HBAR/USD | 0.04631 | 45.353 | 52.337 | +1.91% | -0.28% | 0.44x | 4.3 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BCH/USD | 185.39 | 42.062 | 43.511 | +0.89% | +0.02% | 0.85x | 3.2 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRX/USD | 0.286474 | 40.135 | 45.621 | +0.77% | +0.08% | 0.41x | 1.9 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ZAMA/USD | 0.02954 | 35.823 | 43.798 | +2.07% | +0.17% | 0.12x | 3.4 | 2026-12-29T06:14:18.541010+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 65.279 | 37.521 | -0.01% | 3.64x |
| 2 | NEAR/USD | 65.147 | 2.2445 | +0.18% | 0.13x |
| 3 | ALGO/USD | 62.211 | 0.11016 | -0.47% | 0.41x |
| 4 | ZEC/USD | 61.564 | 827.02 | +0.32% | 1.39x |
| 5 | SUI/USD | 58.432 | 0.5604 | -0.02% | 0.76x |
| 6 | GRASS/USD | 57.564 | 0.308 | -0.29% | 0.42x |
| 7 | XDG/USD | 53.887 | 0.0475856 | -0.18% | 2.24x |
| 8 | LINK/USD | 53.101 | 7.69085 | +0.17% | 1.09x |
| 9 | HBAR/USD | 52.337 | 0.04631 | -0.28% | 0.44x |
| 10 | TRX/USD | 45.621 | 0.286474 | +0.08% | 0.41x |
| 11 | ZAMA/USD | 43.798 | 0.02954 | +0.17% | 0.12x |
| 12 | BCH/USD | 43.511 | 185.39 | +0.02% | 0.85x |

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

- Persisted scans: 5764; predictions: 55277; observations: 3480840.
- Matured sampled outcomes across 1/6/24/48h: 168372; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52462030627 · **Generation:** 5764 · **Legacy run:** 52462030627
**Main quote time:** 2026-12-29T06:14:27.051048+00:00 · **Legacy report time:** 2026-12-29T06:14:57.259300+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 37.521 | 80.25 | -0.01% | 3.64x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 2 | ZEC/USD ⭐ | 827.02 | 67.06 | +0.32% | 1.39x | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD | 0.0475856 | 65.36 | -0.18% | 2.24x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | NEAR/USD | 2.2445 | 57.38 | +0.18% | 0.13x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 5 | SUI/USD | 0.5604 | 55.96 | -0.02% | 0.76x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 6 | LINK/USD | 7.69085 | 54.82 | +0.17% | 1.09x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 7 | ALGO/USD | 0.11016 | 53.94 | -0.47% | 0.41x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | GRASS/USD | 0.308 | 50.28 | -0.29% | 0.42x | WEAK 25/100 | EXTREME 94/100 | Do nothing |
| 9 | HBAR/USD | 0.04631 | 45.35 | -0.28% | 0.44x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BCH/USD | 185.39 | 42.06 | +0.02% | 0.85x | WEAK 41/100 | HIGH 62/100 | Watch |
| 11 | TRX/USD | 0.286474 | 40.13 | +0.08% | 0.41x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 12 | ZAMA/USD | 0.02954 | 35.82 | +0.17% | 0.12x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD | 0.09969 | 75.65 | +0.21% | 1.75x | 6532 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 2 | ZEC/USD ⭐ | 826.99 | 60.43 | +0.32% | 1.39x | 22700 | STRONG 85/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
