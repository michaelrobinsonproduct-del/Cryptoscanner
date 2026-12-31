# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T13:11:31.988163+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52969714898
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b21f43deca1497a9c4681f14ee31625e6193420a (atomic ledger/results publication)
**Ledger generation:** 6053 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 71.44 | 112.414 | 99.300 | +7.96% | -0.38% | 4.71x | 1.4 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CC/USD | 0.10513 | 99.669 | 96.673 | +8.01% | +0.41% | 1.10x | 6.7 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.6934 | 99.129 | 89.981 | +5.66% | +0.51% | 1.66x | 9.3 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 1058.43 | 97.111 | 97.730 | +8.74% | +0.40% | 0.74x | 4.5 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.00384 | 86.364 | 93.895 | +10.28% | -0.78% | 0.64x | 7.8 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DASH/USD | 36.143 | 85.389 | 87.645 | +5.63% | +0.52% | 0.51x | 6.9 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0480719 | 85.097 | 69.619 | +2.21% | +0.10% | 6.08x | 0.5 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 62.42 | 78.873 | 78.209 | +3.43% | -0.32% | 1.23x | 1.6 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LTC/USD | 41.68 | 76.958 | 80.294 | +3.78% | +0.26% | 0.53x | 2.4 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1634.68 | 76.837 | 72.582 | +2.52% | -0.15% | 1.50x | 0.1 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 11 | SUI/USD | 0.575 | 75.873 | 78.833 | +3.53% | +0.37% | 0.52x | 1.7 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XBT/USD | 50846.4 | 70.203 | 67.588 | +1.80% | -0.10% | 1.31x | 0.0 | 2026-12-31T13:11:24.169687+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.300 | 71.44 | -0.38% | 4.71x |
| 2 | ZEC/USD | 97.730 | 1058.43 | +0.40% | 0.74x |
| 3 | CC/USD | 96.673 | 0.10513 | +0.41% | 1.10x |
| 4 | PUMP/USD | 93.895 | 0.00384 | -0.78% | 0.64x |
| 5 | NEAR/USD | 89.981 | 2.6934 | +0.51% | 1.66x |
| 6 | DASH/USD | 87.645 | 36.143 | +0.52% | 0.51x |
| 7 | LTC/USD | 80.294 | 41.68 | +0.26% | 0.53x |
| 8 | SUI/USD | 78.833 | 0.575 | +0.37% | 0.52x |
| 9 | SOL/USD | 78.209 | 62.42 | -0.32% | 1.23x |
| 10 | ETH/USD | 72.582 | 1634.68 | -0.15% | 1.50x |
| 11 | XDG/USD | 69.619 | 0.0480719 | +0.10% | 6.08x |
| 12 | XBT/USD | 67.588 | 50846.4 | -0.10% | 1.31x |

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

- Persisted scans: 6053; predictions: 58656; observations: 3655607.
- Matured sampled outcomes across 1/6/24/48h: 180465; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1256 (sampled only; not a success-rate estimate).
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

**Writer:** 52969714898 · **Generation:** 6053 · **Legacy run:** 52969714898
**Main quote time:** 2026-12-31T13:11:31.988163+00:00 · **Legacy report time:** 2026-12-31T13:12:20.754203+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 71.44 | 112.41 | -0.38% | 4.71x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | CC/USD ⭐ | 0.10513 | 99.67 | +0.41% | 1.10x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.6934 | 99.13 | +0.51% | 1.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD | 1058.43 | 97.11 | +0.40% | 0.74x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 5 | PUMP/USD | 0.00384 | 86.36 | -0.78% | 0.64x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 6 | DASH/USD | 36.143 | 85.39 | +0.52% | 0.51x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDG/USD ⭐ | 0.0480719 | 85.10 | +0.10% | 6.08x | STRONG 98/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 62.42 | 78.87 | -0.32% | 1.23x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 9 | LTC/USD | 41.68 | 76.96 | +0.26% | 0.53x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1634.68 | 76.84 | -0.15% | 1.50x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 11 | SUI/USD | 0.575 | 75.87 | +0.37% | 0.52x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 12 | XBT/USD | 50846.4 | 70.20 | -0.10% | 1.31x | MODERATE 55/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.08218 | 100.00 | +2.62% | 3.10x | 20842 | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.6935 | 89.17 | +0.51% | 1.66x | 27445 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.10523 | 86.61 | +0.41% | 1.10x | 17895 | STRONG 88/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0480594 | 82.70 | +0.10% | 6.08x | 7133 | STRONG 96/100 | HIGH 55/100 | Watch |

**Same-run overlap:** CC/USD, NEAR/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
