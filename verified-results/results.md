# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T21:39:40.007160+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49653022839
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 28dbc75da0b1abeba21eecf6d0d272dab30ca7c3 (atomic ledger/results publication)
**Ledger generation:** 4297 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 595; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.3 | 100.876 | 90.567 | +8.27% | +1.65% | 1.21x | 8.6 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09975 | 94.686 | 96.487 | +9.62% | +0.81% | 0.42x | 7.0 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | STRK/USD | 0.04502 | 82.163 | 78.517 | +6.35% | +0.67% | 1.03x | 20.0 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | LINK/USD | 7.04179 | 81.123 | 67.363 | +2.21% | -0.25% | 7.27x | 6.2 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.07305 | 77.794 | 66.941 | +4.43% | +0.49% | 1.84x | 8.2 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | HYPE/USD | 63.42 | 74.990 | 81.361 | +4.10% | -0.06% | 0.39x | 4.7 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | CRV/USD | 0.12342 | 71.304 | 71.075 | +5.86% | +0.08% | 0.98x | 13.0 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.6032 | 71.269 | 74.359 | +10.24% | -0.53% | 0.95x | 14.4 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | UNI/USD | 3.8822 | 70.613 | 56.371 | +2.36% | -0.15% | 12.90x | 4.1 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ETH/USD | 1402.48 | 67.560 | 64.537 | +1.37% | +0.19% | 1.21x | 0.1 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.3544 | 66.227 | 71.443 | +2.56% | -0.02% | 0.49x | 3.0 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | DRV/USD | 0.30743 | 61.501 | 69.572 | +7.83% | -0.19% | 0.29x | 14.7 | 2026-12-15T21:39:33.880562+00:00 | Not calibrated | WEAK 31/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.487 | 0.09975 | +0.81% | 0.42x |
| 2 | VVV/USD | 90.567 | 23.3 | +1.65% | 1.21x |
| 3 | HYPE/USD | 81.361 | 63.42 | -0.06% | 0.39x |
| 4 | STRK/USD | 78.517 | 0.04502 | +0.67% | 1.03x |
| 5 | PEARL/USD | 74.359 | 1.6032 | -0.53% | 0.95x |
| 6 | NEAR/USD | 71.443 | 2.3544 | -0.02% | 0.49x |
| 7 | CRV/USD | 71.075 | 0.12342 | +0.08% | 0.98x |
| 8 | DRV/USD | 69.572 | 0.30743 | -0.19% | 0.29x |
| 9 | LINK/USD | 67.363 | 7.04179 | -0.25% | 7.27x |
| 10 | CC/USD | 66.941 | 0.07305 | +0.49% | 1.84x |
| 11 | ETH/USD | 64.537 | 1402.48 | +0.19% | 1.21x |
| 12 | UNI/USD | 56.371 | 3.8822 | -0.15% | 12.90x |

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

- Persisted scans: 4297; predictions: 41476; observations: 2598441.
- Matured sampled outcomes across 1/6/24/48h: 122621; gap abstentions: 38437. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49653022839 · **Generation:** 4297 · **Legacy run:** 49653022839
**Main quote time:** 2026-12-15T21:39:40.007160+00:00 · **Legacy report time:** 2026-12-15T21:40:13.506306+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.3 | 100.88 | +1.65% | 1.21x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | ALGO/USD | 0.09975 | 94.69 | +0.81% | 0.42x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | STRK/USD ⭐ | 0.04502 | 82.16 | +0.67% | 1.03x | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 4 | LINK/USD | 7.04179 | 81.12 | -0.25% | 7.27x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | CC/USD | 0.07305 | 77.79 | +0.49% | 1.84x | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 6 | HYPE/USD | 63.42 | 74.99 | -0.06% | 0.39x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 7 | CRV/USD | 0.12342 | 71.30 | +0.08% | 0.98x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 8 | PEARL/USD | 1.6032 | 71.27 | -0.53% | 0.95x | WEAK 36/100 | VERY_HIGH 79/100 | Watch |
| 9 | UNI/USD | 3.8822 | 70.61 | -0.15% | 12.90x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | ETH/USD | 1402.48 | 67.56 | +0.19% | 1.21x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 11 | NEAR/USD | 2.3544 | 66.23 | -0.02% | 0.49x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 12 | DRV/USD | 0.30743 | 61.50 | -0.19% | 0.29x | WEAK 31/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.3 | 85.77 | +0.79% | 1.37x | 9553 | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04488 | 82.07 | +0.45% | 1.58x | 9676 | STRONG 86/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** VVV/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
