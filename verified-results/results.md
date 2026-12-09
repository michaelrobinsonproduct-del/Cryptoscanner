# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T12:44:10.665758+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48303864617
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0bf6c4d05d45c4422783bfb377e59682ae63d43e (atomic ledger/results publication)
**Ledger generation:** 3545 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 62.87 | 117.289 | 94.505 | +5.98% | +1.56% | 5.88x | 4.8 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 49379.4 | 104.168 | 83.205 | +4.41% | +1.19% | 3.08x | 5.3 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 61.88 | 99.262 | 79.188 | +3.69% | +1.01% | 7.99x | 3.2 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1464.41 | 91.133 | 70.232 | +2.52% | +1.18% | 2.95x | 4.9 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | TRUST/USD | 0.07549 | 89.127 | 89.890 | +7.31% | -2.08% | 1.96x | 5.3 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | MODERATE 65/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 787.52 | 87.843 | 66.553 | +2.31% | +1.26% | 2.62x | 9.3 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XRP/USD | 0.80527 | 87.317 | 68.139 | +2.13% | +0.84% | 2.78x | 3.5 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ANTS/USD | 0.3232 | 86.441 | 73.725 | +7.23% | +0.99% | 1.78x | 12.4 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Consider small entry | WATCH |
| 9 | LINK/USD | 7.41949 | 79.287 | 66.338 | +2.11% | +1.26% | 1.66x | 6.9 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | LTC/USD | 35.79 | 72.582 | 70.631 | +2.43% | +0.62% | 0.89x | 2.8 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 11 | AAVE/USD | 90.29 | 70.498 | 52.593 | +2.01% | +0.58% | 3.22x | 5.6 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | SUI/USD | 0.5956 | 69.328 | 49.320 | +0.85% | +1.00% | 8.08x | 5.0 | 2026-12-09T12:44:04.548712+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 94.505 | 62.87 | +1.56% | 5.88x |
| 2 | TRUST/USD | 89.890 | 0.07549 | -2.08% | 1.96x |
| 3 | XBT/USD | 83.205 | 49379.4 | +1.19% | 3.08x |
| 4 | SOL/USD | 79.188 | 61.88 | +1.01% | 7.99x |
| 5 | ANTS/USD | 73.725 | 0.3232 | +0.99% | 1.78x |
| 6 | LTC/USD | 70.631 | 35.79 | +0.62% | 0.89x |
| 7 | ETH/USD | 70.232 | 1464.41 | +1.18% | 2.95x |
| 8 | XRP/USD | 68.139 | 0.80527 | +0.84% | 2.78x |
| 9 | ZEC/USD | 66.553 | 787.52 | +1.26% | 2.62x |
| 10 | LINK/USD | 66.338 | 7.41949 | +1.26% | 1.66x |
| 11 | AAVE/USD | 52.593 | 90.29 | +0.58% | 3.22x |
| 12 | SUI/USD | 49.320 | 0.5956 | +1.00% | 8.08x |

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

- Persisted scans: 3545; predictions: 33268; observations: 2148502.
- Matured sampled outcomes across 1/6/24/48h: 93583; gap abstentions: 36001. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48303864617 · **Generation:** 3545 · **Legacy run:** 48303864617
**Main quote time:** 2026-12-09T12:44:10.665758+00:00 · **Legacy report time:** 2026-12-09T12:44:48.343867+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.87 | 117.29 | +1.56% | 5.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 49379.4 | 104.17 | +1.19% | 3.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 61.88 | 99.26 | +1.01% | 7.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1464.41 | 91.13 | +1.18% | 2.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUST/USD | 0.07549 | 89.13 | -2.08% | 1.96x | MODERATE 65/100 | HIGH 65/100 | Do nothing |
| 6 | ZEC/USD | 787.52 | 87.84 | +1.26% | 2.62x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | XRP/USD ⭐ | 0.80527 | 87.32 | +0.84% | 2.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ANTS/USD ⭐ | 0.3232 | 86.44 | +0.99% | 1.78x | STRONG 93/100 | HIGH 66/100 | Consider small entry |
| 9 | LINK/USD | 7.41949 | 79.29 | +1.26% | 1.66x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 10 | LTC/USD | 35.79 | 72.58 | +0.62% | 0.89x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 11 | AAVE/USD | 90.29 | 70.50 | +0.58% | 3.22x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 12 | SUI/USD | 0.5956 | 69.33 | +1.00% | 8.08x | STRONG 90/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 62.85 | 100.00 | +1.56% | 5.88x | 12907 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 62.01 | 100.00 | +1.01% | 7.99x | 42446 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 49441.3 | 100.00 | +1.19% | 3.08x | 140114 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1465.75 | 94.60 | +1.18% | 2.95x | 46762 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.806 | 87.26 | +0.84% | 2.78x | 27687 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | DRV/USD | 0.31908 | 82.00 | +1.61% | 2.03x | 2686 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 7 | ANTS/USD ⭐ | 0.3232 | 79.03 | +0.99% | 1.78x | 14940 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 8 | SYRUP/USD | 0.08049 | 68.45 | +0.30% | 1.11x | 2165 | MODERATE 59/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** HYPE/USD, XBT/USD, SOL/USD, ETH/USD, XRP/USD, ANTS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
