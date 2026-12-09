# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T17:29:25.300121+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48361266527
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0e37b979a3338d9ffd082e6522baaaa92833df23 (atomic ledger/results publication)
**Ledger generation:** 3570 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.27 | 108.923 | 99.210 | +6.66% | -0.35% | 2.14x | 1.6 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 50692.5 | 99.821 | 99.990 | +7.19% | -0.05% | 1.01x | 0.0 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 3 | VVV/USD | 24.194 | 94.590 | 75.715 | +5.21% | +2.41% | 1.68x | 11.6 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 61.77 | 92.496 | 78.704 | +3.50% | -0.24% | 4.60x | 1.6 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.07467 | 87.493 | 73.908 | +6.14% | +0.33% | 2.19x | 30.9 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | STRONG 89/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1499.95 | 83.613 | 90.041 | +5.01% | -0.39% | 0.55x | 0.1 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | AAVE/USD | 91.82 | 81.818 | 72.160 | +3.74% | -1.07% | 11.15x | 4.4 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | STRONG 71/100 | HIGH 65/100 | Watch | WATCH |
| 8 | LTC/USD | 35.97 | 70.955 | 72.433 | +2.95% | -0.61% | 1.16x | 5.6 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XRP/USD | 0.80776 | 70.243 | 72.027 | +2.44% | -0.29% | 0.97x | 0.1 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ADA/USD | 0.130304 | 64.467 | 69.657 | +2.18% | -0.16% | 0.56x | 1.2 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0491618 | 63.451 | 63.838 | +1.31% | -0.56% | 1.24x | 0.7 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 12 | LINK/USD | 7.46623 | 60.905 | 71.488 | +2.76% | -0.39% | 0.14x | 5.6 | 2026-12-09T17:29:18.183749+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.990 | 50692.5 | -0.05% | 1.01x |
| 2 | HYPE/USD | 99.210 | 63.27 | -0.35% | 2.14x |
| 3 | ETH/USD | 90.041 | 1499.95 | -0.39% | 0.55x |
| 4 | SOL/USD | 78.704 | 61.77 | -0.24% | 4.60x |
| 5 | VVV/USD | 75.715 | 24.194 | +2.41% | 1.68x |
| 6 | TRUST/USD | 73.908 | 0.07467 | +0.33% | 2.19x |
| 7 | LTC/USD | 72.433 | 35.97 | -0.61% | 1.16x |
| 8 | AAVE/USD | 72.160 | 91.82 | -1.07% | 11.15x |
| 9 | XRP/USD | 72.027 | 0.80776 | -0.29% | 0.97x |
| 10 | LINK/USD | 71.488 | 7.46623 | -0.39% | 0.14x |
| 11 | ADA/USD | 69.657 | 0.130304 | -0.16% | 0.56x |
| 12 | XDG/USD | 63.838 | 0.0491618 | -0.56% | 1.24x |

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

- Persisted scans: 3570; predictions: 33568; observations: 2163426.
- Matured sampled outcomes across 1/6/24/48h: 94159; gap abstentions: 36361. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48361266527 · **Generation:** 3570 · **Legacy run:** 48361266527
**Main quote time:** 2026-12-09T17:29:25.300121+00:00 · **Legacy report time:** 2026-12-09T17:30:02.976682+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.27 | 108.92 | -0.35% | 2.14x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 50692.5 | 99.82 | -0.05% | 1.01x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 3 | VVV/USD ⭐ | 24.194 | 94.59 | +2.41% | 1.68x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 4 | SOL/USD | 61.77 | 92.50 | -0.24% | 4.60x | STRONG 76/100 | HIGH 61/100 | Watch |
| 5 | TRUST/USD ⭐ | 0.07467 | 87.49 | +0.33% | 2.19x | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 6 | ETH/USD | 1499.95 | 83.61 | -0.39% | 0.55x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 7 | AAVE/USD | 91.82 | 81.82 | -1.07% | 11.15x | STRONG 71/100 | HIGH 65/100 | Watch |
| 8 | LTC/USD | 35.97 | 70.96 | -0.61% | 1.16x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 9 | XRP/USD | 0.80776 | 70.24 | -0.29% | 0.97x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | ADA/USD | 0.130304 | 64.47 | -0.16% | 0.56x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | XDG/USD | 0.0491618 | 63.45 | -0.56% | 1.24x | WEAK 42/100 | HIGH 68/100 | Watch |
| 12 | LINK/USD | 7.46623 | 60.91 | -0.39% | 0.14x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.07441 | 85.54 | +0.33% | 2.19x | 17548 | STRONG 98/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.213 | 84.09 | +0.43% | 1.94x | 7785 | STRONG 97/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, TRUST/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
