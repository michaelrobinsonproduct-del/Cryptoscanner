# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T10:47:02.596947+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50477323827
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4babc0be4478aadfcac3917c4e6512190cd0726c (atomic ledger/results publication)
**Ledger generation:** 4673 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 4.246e-06 | 102.249 | 95.697 | +7.25% | +0.52% | 1.39x | 4.7 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TAO/USD | 179.3682 | 99.004 | 96.510 | +9.22% | +0.06% | 1.22x | 7.0 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0502718 | 97.983 | 82.103 | +4.98% | +0.18% | 6.15x | 0.5 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1565.74 | 94.603 | 78.603 | +3.38% | +0.20% | 3.83x | 0.1 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03966 | 85.506 | 92.782 | +10.54% | -0.43% | 0.49x | 10.1 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.4178 | 84.707 | 72.524 | +2.71% | +0.20% | 2.12x | 2.9 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.6167 | 84.459 | 84.312 | +4.42% | +0.26% | 0.88x | 3.2 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 8 | WLD/USD | 0.257 | 84.035 | 81.512 | +9.55% | -0.23% | 1.37x | 7.8 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 59.99 | 82.412 | 82.074 | +3.99% | +0.30% | 0.88x | 1.7 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LTC/USD | 43.56 | 80.162 | 83.675 | +4.26% | +0.14% | 0.58x | 2.3 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.79593 | 80.078 | 78.149 | +3.36% | +0.27% | 1.06x | 0.8 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XBT/USD | 47021.8 | 74.618 | 75.234 | +2.89% | +0.27% | 0.81x | 0.0 | 2026-12-19T10:46:56.107326+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.510 | 179.3682 | +0.06% | 1.22x |
| 2 | PEPE/USD | 95.697 | 4.246e-06 | +0.52% | 1.39x |
| 3 | NIGHT/USD | 92.782 | 0.03966 | -0.43% | 0.49x |
| 4 | SUI/USD | 84.312 | 0.6167 | +0.26% | 0.88x |
| 5 | LTC/USD | 83.675 | 43.56 | +0.14% | 0.58x |
| 6 | XDG/USD | 82.103 | 0.0502718 | +0.18% | 6.15x |
| 7 | SOL/USD | 82.074 | 59.99 | +0.30% | 0.88x |
| 8 | WLD/USD | 81.512 | 0.257 | -0.23% | 1.37x |
| 9 | ETH/USD | 78.603 | 1565.74 | +0.20% | 3.83x |
| 10 | XRP/USD | 78.149 | 0.79593 | +0.27% | 1.06x |
| 11 | XBT/USD | 75.234 | 47021.8 | +0.27% | 0.81x |
| 12 | NEAR/USD | 72.524 | 2.4178 | +0.20% | 2.12x |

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

- Persisted scans: 4673; predictions: 45940; observations: 2823885.
- Matured sampled outcomes across 1/6/24/48h: 135850; gap abstentions: 44047. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50477323827 · **Generation:** 4673 · **Legacy run:** 50477323827
**Main quote time:** 2026-12-19T10:47:02.596947+00:00 · **Legacy report time:** 2026-12-19T10:47:34.218728+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.246e-06 | 102.25 | +0.52% | 1.39x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 179.3682 | 99.00 | +0.06% | 1.22x | STRONG 85/100 | HIGH 62/100 | Watch |
| 3 | XDG/USD ⭐ | 0.0502718 | 97.98 | +0.18% | 6.15x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1565.74 | 94.60 | +0.20% | 3.83x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | NIGHT/USD | 0.03966 | 85.51 | -0.43% | 0.49x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.4178 | 84.71 | +0.20% | 2.12x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD | 0.6167 | 84.46 | +0.26% | 0.88x | STRONG 72/100 | HIGH 62/100 | Watch |
| 8 | WLD/USD | 0.257 | 84.04 | -0.23% | 1.37x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 59.99 | 82.41 | +0.30% | 0.88x | STRONG 71/100 | HIGH 62/100 | Watch |
| 10 | LTC/USD | 43.56 | 80.16 | +0.14% | 0.58x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD ⭐ | 0.79593 | 80.08 | +0.27% | 1.06x | STRONG 85/100 | HIGH 62/100 | Watch |
| 12 | XBT/USD | 47021.8 | 74.62 | +0.27% | 0.81x | MODERATE 67/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1565.2 | 100.00 | +0.20% | 3.83x | 58323 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XDG/USD ⭐ | 0.0502307 | 100.00 | +0.18% | 6.15x | 8415 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | PEPE/USD ⭐ | 4.246e-06 | 97.25 | +0.52% | 1.39x | 10209 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD ⭐ | 179.1652 | 92.29 | +0.06% | 1.22x | 12983 | STRONG 81/100 | HIGH 62/100 | Watch |
| 5 | XRP/USD ⭐ | 0.79566 | 92.19 | +0.27% | 1.06x | 44800 | STRONG 91/100 | HIGH 62/100 | Watch |
| 6 | NEAR/USD ⭐ | 2.4132 | 81.45 | +0.20% | 2.12x | 13881 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD, TAO/USD, XDG/USD, ETH/USD, NEAR/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
