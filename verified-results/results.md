# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T06:46:32.806420+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46592789633
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9f9332cdf9ee66e107002163e7dcad8dd283df52 (atomic ledger/results publication)
**Ledger generation:** 2552 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.974 | 91.415 | 95.571 | +6.56% | +0.21% | 0.48x | 8.9 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2429 | 78.628 | 76.357 | +3.36% | +0.22% | 1.12x | 4.3 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 3 | LINK/USD | 9.31207 | 77.200 | 62.610 | +1.22% | -0.08% | 3.01x | 1.8 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1690.86 | 72.743 | 66.137 | +1.65% | -0.16% | 1.74x | 0.8 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 72.85 | 72.447 | 57.790 | +0.50% | -0.07% | 4.00x | 1.4 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 68.75 | 67.446 | 61.578 | +1.15% | -0.01% | 1.59x | 2.9 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002899 | 61.355 | 68.482 | +3.42% | -0.17% | 0.37x | 10.4 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | USELESS/USD | 0.08994 | 60.195 | 71.811 | +7.74% | -0.86% | 0.27x | 20.0 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | SENT/USD | 0.026181 | 58.947 | 60.475 | +4.79% | +0.36% | 0.67x | 7.6 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | XBT/USD | 60264.5 | 58.422 | 63.533 | +1.22% | -0.03% | 0.51x | 0.0 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.94858 | 57.140 | 59.550 | +0.71% | -0.01% | 0.77x | 0.8 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | ONDO/USD | 0.28226 | 56.915 | 41.756 | +0.98% | +0.03% | 51.29x | 0.4 | 2026-12-01T06:46:26.025735+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.571 | 25.974 | +0.21% | 0.48x |
| 2 | NEAR/USD | 76.357 | 3.2429 | +0.22% | 1.12x |
| 3 | USELESS/USD | 71.811 | 0.08994 | -0.86% | 0.27x |
| 4 | PUMP/USD | 68.482 | 0.002899 | -0.17% | 0.37x |
| 5 | ETH/USD | 66.137 | 1690.86 | -0.16% | 1.74x |
| 6 | XBT/USD | 63.533 | 60264.5 | -0.03% | 0.51x |
| 7 | LINK/USD | 62.610 | 9.31207 | -0.08% | 3.01x |
| 8 | HYPE/USD | 61.578 | 68.75 | -0.01% | 1.59x |
| 9 | SENT/USD | 60.475 | 0.026181 | +0.36% | 0.67x |
| 10 | XRP/USD | 59.550 | 0.94858 | -0.01% | 0.77x |
| 11 | SOL/USD | 57.790 | 72.85 | -0.07% | 4.00x |
| 12 | ONDO/USD | 41.756 | 0.28226 | +0.03% | 51.29x |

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

- Persisted scans: 2552; predictions: 22820; observations: 1546665.
- Matured sampled outcomes across 1/6/24/48h: 60191; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46592789633 · **Generation:** 2552 · **Legacy run:** 46592789633
**Main quote time:** 2026-12-01T06:46:32.806420+00:00 · **Legacy report time:** 2026-12-01T06:47:15.893023+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.974 | 91.42 | +0.21% | 0.48x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 2 | NEAR/USD ⭐ | 3.2429 | 78.63 | +0.22% | 1.12x | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | LINK/USD | 9.31207 | 77.20 | -0.08% | 3.01x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1690.86 | 72.74 | -0.16% | 1.74x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 72.85 | 72.45 | -0.07% | 4.00x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD | 68.75 | 67.45 | -0.01% | 1.59x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 7 | PUMP/USD | 0.002899 | 61.36 | -0.17% | 0.37x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | USELESS/USD | 0.08994 | 60.20 | -0.86% | 0.27x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 9 | SENT/USD | 0.026181 | 58.95 | +0.36% | 0.67x | MODERATE 59/100 | VERY_HIGH 82/100 | Watch |
| 10 | XBT/USD | 60264.5 | 58.42 | -0.03% | 0.51x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XRP/USD | 0.94858 | 57.14 | -0.01% | 0.77x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 12 | ONDO/USD | 0.28226 | 56.92 | +0.03% | 51.29x | STRONG 73/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2455 | 87.04 | +0.22% | 1.12x | 16381 | STRONG 89/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
