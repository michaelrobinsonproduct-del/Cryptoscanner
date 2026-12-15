# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T10:18:04.898793+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49516353937
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f371417b4ddb4107fdafa24ec49ba8fb66598dc1 (atomic ledger/results publication)
**Ledger generation:** 4231 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 148.0659 | 85.979 | 69.835 | +2.59% | +0.27% | 2.48x | 6.5 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03626 | 85.088 | 87.354 | +5.38% | +0.22% | 0.66x | 2.8 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | MON/USD | 0.00798 | 79.076 | 73.454 | +9.77% | +0.13% | 1.50x | 25.1 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 4 | QNT/USD | 113.41 | 71.023 | 54.605 | +2.00% | +0.28% | 3.98x | 7.9 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SAPIEN/USD | 0.04203 | 70.122 | 69.623 | +9.40% | +0.79% | 0.66x | 14.3 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09454 | 67.131 | 72.704 | +3.89% | -0.01% | 0.45x | 6.3 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.08247 | 60.423 | 62.436 | +9.52% | +0.38% | 0.61x | 36.4 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.07281 | 60.266 | 62.946 | +4.09% | +0.47% | 0.50x | 6.9 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XAUT/USD | 3693.1 | 60.026 | 44.565 | +1.26% | +0.09% | 3.96x | 0.3 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 10 | ADA/USD | 0.119918 | 55.446 | 55.993 | +1.88% | +0.16% | 0.87x | 7.2 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003032 | 55.062 | 40.890 | +1.64% | -0.17% | 3.52x | 6.6 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04596 | 54.676 | 38.035 | +0.46% | +0.33% | 5.46x | 2.2 | 2026-12-15T10:17:56.439084+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 87.354 | 0.03626 | +0.22% | 0.66x |
| 2 | MON/USD | 73.454 | 0.00798 | +0.13% | 1.50x |
| 3 | ALGO/USD | 72.704 | 0.09454 | -0.01% | 0.45x |
| 4 | TAO/USD | 69.835 | 148.0659 | +0.27% | 2.48x |
| 5 | SAPIEN/USD | 69.623 | 0.04203 | +0.79% | 0.66x |
| 6 | CC/USD | 62.946 | 0.07281 | +0.47% | 0.50x |
| 7 | USELESS/USD | 62.436 | 0.08247 | +0.38% | 0.61x |
| 8 | ADA/USD | 55.993 | 0.119918 | +0.16% | 0.87x |
| 9 | QNT/USD | 54.605 | 113.41 | +0.28% | 3.98x |
| 10 | XAUT/USD | 44.565 | 3693.1 | +0.09% | 3.96x |
| 11 | PENGU/USD | 40.890 | 0.003032 | -0.17% | 3.52x |
| 12 | HBAR/USD | 38.035 | 0.04596 | +0.33% | 5.46x |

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

- Persisted scans: 4231; predictions: 40684; observations: 2559407.
- Matured sampled outcomes across 1/6/24/48h: 121541; gap abstentions: 36823. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49516353937 · **Generation:** 4231 · **Legacy run:** 49516353937
**Main quote time:** 2026-12-15T10:18:04.898793+00:00 · **Legacy report time:** 2026-12-15T10:18:31.590571+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 148.0659 | 85.98 | +0.27% | 2.48x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03626 | 85.09 | +0.22% | 0.66x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 3 | MON/USD ⭐ | 0.00798 | 79.08 | +0.13% | 1.50x | STRONG 75/100 | HIGH 67/100 | Watch |
| 4 | QNT/USD ⭐ | 113.41 | 71.02 | +0.28% | 3.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SAPIEN/USD | 0.04203 | 70.12 | +0.79% | 0.66x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 6 | ALGO/USD | 0.09454 | 67.13 | -0.01% | 0.45x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | USELESS/USD | 0.08247 | 60.42 | +0.38% | 0.61x | MODERATE 45/100 | EXTREME 87/100 | Do nothing |
| 8 | CC/USD | 0.07281 | 60.27 | +0.47% | 0.50x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | XAUT/USD ⭐ | 3693.1 | 60.03 | +0.09% | 3.96x | STRONG 85/100 | HIGH 60/100 | Watch |
| 10 | ADA/USD | 0.119918 | 55.45 | +0.16% | 0.87x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 11 | PENGU/USD | 0.003032 | 55.06 | -0.17% | 3.52x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 12 | HBAR/USD | 0.04596 | 54.68 | +0.33% | 5.46x | STRONG 82/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00796 | 78.99 | +0.13% | 1.50x | 7173 | STRONG 74/100 | HIGH 67/100 | Watch |
| 2 | TAO/USD ⭐ | 148.0659 | 74.75 | +0.27% | 2.48x | 13709 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | QNT/USD ⭐ | 113.41 | 63.57 | +0.28% | 3.98x | 6561 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | XAUT/USD ⭐ | 3693.1 | 59.87 | +0.09% | 3.96x | 2215 | STRONG 85/100 | HIGH 60/100 | Watch |

**Same-run overlap:** TAO/USD, MON/USD, QNT/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
