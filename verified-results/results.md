# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T22:09:24.629134+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48416210971
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5b77772b6f0b1a13bc785f869d30c0767a551641 (atomic ledger/results publication)
**Ledger generation:** 3595 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 63.12 | 105.944 | 99.050 | +6.41% | -0.13% | 1.75x | 1.6 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 50152.8 | 101.467 | 97.306 | +6.05% | +0.23% | 1.30x | 0.0 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 24.251 | 97.512 | 80.001 | +5.45% | +0.50% | 3.95x | 8.3 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 61.96 | 94.566 | 80.936 | +3.82% | -0.27% | 2.89x | 1.6 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.81516 | 93.076 | 78.229 | +3.38% | -0.03% | 2.91x | 0.9 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1505.11 | 93.065 | 92.570 | +5.37% | +0.10% | 1.00x | 0.1 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LINK/USD | 7.45865 | 88.316 | 72.489 | +2.65% | +0.17% | 4.68x | 2.1 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | AAVE/USD | 91.23 | 84.034 | 68.760 | +3.07% | +0.05% | 5.31x | 4.4 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 9 | CAP/USD | 0.09295 | 81.986 | 81.317 | +11.48% | +0.00% | 1.07x | 4.6 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0490724 | 77.368 | 62.710 | +1.13% | -0.07% | 2.63x | 0.4 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TRUST/USD | 0.07718 | 71.779 | 79.368 | +9.71% | -0.77% | 0.63x | 19.4 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04863 | 71.288 | 55.051 | +2.23% | +0.25% | 12.61x | 2.1 | 2026-12-09T22:09:16.061273+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.050 | 63.12 | -0.13% | 1.75x |
| 2 | XBT/USD | 97.306 | 50152.8 | +0.23% | 1.30x |
| 3 | ETH/USD | 92.570 | 1505.11 | +0.10% | 1.00x |
| 4 | CAP/USD | 81.317 | 0.09295 | +0.00% | 1.07x |
| 5 | SOL/USD | 80.936 | 61.96 | -0.27% | 2.89x |
| 6 | VVV/USD | 80.001 | 24.251 | +0.50% | 3.95x |
| 7 | TRUST/USD | 79.368 | 0.07718 | -0.77% | 0.63x |
| 8 | XRP/USD | 78.229 | 0.81516 | -0.03% | 2.91x |
| 9 | LINK/USD | 72.489 | 7.45865 | +0.17% | 4.68x |
| 10 | AAVE/USD | 68.760 | 91.23 | +0.05% | 5.31x |
| 11 | XDG/USD | 62.710 | 0.0490724 | -0.07% | 2.63x |
| 12 | HBAR/USD | 55.051 | 0.04863 | +0.25% | 12.61x |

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

- Persisted scans: 3595; predictions: 33868; observations: 2178376.
- Matured sampled outcomes across 1/6/24/48h: 95044; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48416210971 · **Generation:** 3595 · **Legacy run:** 48416210971
**Main quote time:** 2026-12-09T22:09:24.629134+00:00 · **Legacy report time:** 2026-12-09T22:10:04.976638+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 63.12 | 105.94 | -0.13% | 1.75x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD ⭐ | 50152.8 | 101.47 | +0.23% | 1.30x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD ⭐ | 24.251 | 97.51 | +0.50% | 3.95x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 61.96 | 94.57 | -0.27% | 2.89x | STRONG 87/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.81516 | 93.08 | -0.03% | 2.91x | STRONG 77/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD ⭐ | 1505.11 | 93.07 | +0.10% | 1.00x | STRONG 82/100 | HIGH 62/100 | Watch |
| 7 | LINK/USD ⭐ | 7.45865 | 88.32 | +0.17% | 4.68x | STRONG 99/100 | HIGH 55/100 | Watch |
| 8 | AAVE/USD ⭐ | 91.23 | 84.03 | +0.05% | 5.31x | STRONG 97/100 | HIGH 55/100 | Watch |
| 9 | CAP/USD | 0.09295 | 81.99 | +0.00% | 1.07x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 10 | XDG/USD | 0.0490724 | 77.37 | -0.07% | 2.63x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 11 | TRUST/USD | 0.07718 | 71.78 | -0.77% | 0.63x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 12 | HBAR/USD | 0.04863 | 71.29 | +0.25% | 12.61x | STRONG 91/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 61.97 | 100.00 | +0.06% | 2.81x | 45610 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 50113.7 | 100.00 | +0.23% | 1.30x | 175960 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1503.99 | 97.37 | +0.10% | 1.00x | 56004 | STRONG 84/100 | HIGH 62/100 | Watch |
| 4 | VVV/USD ⭐ | 24.24 | 90.94 | +0.79% | 3.42x | 8280 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | LINK/USD ⭐ | 7.45928 | 89.51 | +0.12% | 4.67x | 8650 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | AAVE/USD ⭐ | 91.29 | 85.76 | +0.05% | 5.14x | 7121 | STRONG 98/100 | HIGH 55/100 | Watch |
| 7 | PEARL/USD | 1.4211 | 74.37 | +0.22% | 1.06x | 3231 | STRONG 72/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XBT/USD, VVV/USD, SOL/USD, ETH/USD, LINK/USD, AAVE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
