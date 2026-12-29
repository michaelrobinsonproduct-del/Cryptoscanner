# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T06:53:58.400788+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52467530917
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 13a9c624fecdb41a2ae976b81a0717c090039bb0 (atomic ledger/results publication)
**Ledger generation:** 5768 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 38.095 | 87.858 | 76.829 | +3.76% | +0.58% | 1.81x | 8.9 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.2355 | 77.373 | 62.059 | +1.33% | +0.06% | 6.65x | 4.5 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HBAR/USD | 0.04625 | 67.274 | 51.626 | +1.78% | +0.13% | 3.47x | 4.3 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZAMA/USD | 0.0298 | 64.304 | 50.145 | +2.97% | -0.17% | 14.63x | 3.4 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5615 | 54.668 | 58.631 | +0.99% | +0.04% | 0.59x | 1.8 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TAO/USD | 178.0459 | 54.538 | 55.402 | +0.47% | -0.05% | 0.94x | 5.7 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | ALGO/USD | 0.10947 | 52.887 | 60.604 | +2.68% | -0.24% | 0.35x | 6.4 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.286163 | 52.154 | 45.272 | +0.66% | +0.04% | 1.67x | 1.7 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ZEC/USD | 822.05 | 51.508 | 57.234 | +0.61% | -0.10% | 0.48x | 4.1 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRUST/USD | 0.09828 | 49.962 | 51.708 | +3.80% | -0.53% | 1.09x | 16.3 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 11 | BCH/USD | 185.65 | 49.955 | 45.530 | +1.03% | +0.05% | 1.42x | 1.6 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | MODERATE 60/100 | HIGH 55/100 | Watch | WATCH |
| 12 | LINK/USD | 7.65412 | 49.299 | 49.108 | +0.96% | -0.28% | 1.16x | 4.8 | 2026-12-29T06:53:50.064177+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 76.829 | 38.095 | +0.58% | 1.81x |
| 2 | NEAR/USD | 62.059 | 2.2355 | +0.06% | 6.65x |
| 3 | ALGO/USD | 60.604 | 0.10947 | -0.24% | 0.35x |
| 4 | SUI/USD | 58.631 | 0.5615 | +0.04% | 0.59x |
| 5 | ZEC/USD | 57.234 | 822.05 | -0.10% | 0.48x |
| 6 | TAO/USD | 55.402 | 178.0459 | -0.05% | 0.94x |
| 7 | TRUST/USD | 51.708 | 0.09828 | -0.53% | 1.09x |
| 8 | HBAR/USD | 51.626 | 0.04625 | +0.13% | 3.47x |
| 9 | ZAMA/USD | 50.145 | 0.0298 | -0.17% | 14.63x |
| 10 | LINK/USD | 49.108 | 7.65412 | -0.28% | 1.16x |
| 11 | BCH/USD | 45.530 | 185.65 | +0.05% | 1.42x |
| 12 | TRX/USD | 45.272 | 0.286163 | +0.04% | 1.67x |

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

- Persisted scans: 5768; predictions: 55325; observations: 3483260.
- Matured sampled outcomes across 1/6/24/48h: 168483; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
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

**Writer:** 52467530917 · **Generation:** 5768 · **Legacy run:** 52467530917
**Main quote time:** 2026-12-29T06:53:58.400788+00:00 · **Legacy report time:** 2026-12-29T06:54:35.940264+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.095 | 87.86 | +0.58% | 1.81x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.2355 | 77.37 | +0.06% | 6.65x | STRONG 94/100 | HIGH 55/100 | Watch |
| 3 | HBAR/USD ⭐ | 0.04625 | 67.27 | +0.13% | 3.47x | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | ZAMA/USD | 0.0298 | 64.30 | -0.17% | 14.63x | MODERATE 62/100 | VERY_HIGH 73/100 | Watch |
| 5 | SUI/USD | 0.5615 | 54.67 | +0.04% | 0.59x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | TAO/USD | 178.0459 | 54.54 | -0.05% | 0.94x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 7 | ALGO/USD | 0.10947 | 52.89 | -0.24% | 0.35x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRX/USD | 0.286163 | 52.15 | +0.04% | 1.67x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 9 | ZEC/USD | 822.05 | 51.51 | -0.10% | 0.48x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRUST/USD | 0.09828 | 49.96 | -0.53% | 1.09x | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing |
| 11 | BCH/USD | 185.65 | 49.96 | +0.05% | 1.42x | MODERATE 60/100 | HIGH 55/100 | Watch |
| 12 | LINK/USD | 7.65412 | 49.30 | -0.28% | 1.16x | WEAK 35/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 38.223 | 89.99 | +0.58% | 1.81x | 14848 | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.2355 | 67.18 | +0.06% | 6.65x | 12309 | STRONG 89/100 | HIGH 55/100 | Watch |
| 3 | HBAR/USD ⭐ | 0.04628 | 65.72 | +0.13% | 3.47x | 5674 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, NEAR/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
