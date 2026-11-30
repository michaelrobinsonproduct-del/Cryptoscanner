# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T04:29:14.890398+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46353067619
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** e1cb5d5c54a49371f924ef979cfe0eb847c58a2d (atomic ledger/results publication)
**Ledger generation:** 2397 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 138.82 | 73.136 | 52.920 | +2.04% | +1.04% | 2.76x | 0.7 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 764.26 | 64.758 | 66.209 | +1.84% | -0.63% | 1.17x | 3.4 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XMR/USD | 414.85 | 61.227 | 47.153 | +1.74% | +0.33% | 2.24x | 40.1 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.537e-06 | 57.044 | 56.455 | +1.90% | -0.31% | 1.21x | 2.8 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1671.26 | 56.288 | 62.044 | +1.01% | -0.23% | 0.54x | 0.1 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 66.58 | 55.890 | 61.686 | +1.06% | -0.36% | 0.60x | 1.5 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.9852 | 53.917 | 60.694 | +1.05% | -0.20% | 0.42x | 3.4 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XBT/USD | 60181.5 | 50.249 | 57.648 | +0.38% | -0.28% | 0.40x | 0.0 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XRP/USD | 0.94166 | 49.974 | 57.866 | +0.42% | -0.19% | 0.31x | 0.1 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SOL/USD | 71.76 | 49.810 | 58.622 | +0.62% | -0.19% | 0.22x | 1.4 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0576645 | 46.998 | 56.415 | +0.40% | -0.22% | 0.17x | 0.0 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AAVE/USD | 93.23 | 45.364 | 46.290 | +1.77% | -0.12% | 0.97x | 5.4 | 2026-11-30T04:29:06.909695+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 66.209 | 764.26 | -0.63% | 1.17x |
| 2 | ETH/USD | 62.044 | 1671.26 | -0.23% | 0.54x |
| 3 | HYPE/USD | 61.686 | 66.58 | -0.36% | 0.60x |
| 4 | NEAR/USD | 60.694 | 2.9852 | -0.20% | 0.42x |
| 5 | SOL/USD | 58.622 | 71.76 | -0.19% | 0.22x |
| 6 | XRP/USD | 57.866 | 0.94166 | -0.19% | 0.31x |
| 7 | XBT/USD | 57.648 | 60181.5 | -0.28% | 0.40x |
| 8 | PEPE/USD | 56.455 | 3.537e-06 | -0.31% | 1.21x |
| 9 | XDG/USD | 56.415 | 0.0576645 | -0.22% | 0.17x |
| 10 | QNT/USD | 52.920 | 138.82 | +1.04% | 2.76x |
| 11 | XMR/USD | 47.153 | 414.85 | +0.33% | 2.24x |
| 12 | AAVE/USD | 46.290 | 93.23 | -0.12% | 0.97x |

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

- Persisted scans: 2397; predictions: 21113; observations: 1452187.
- Matured sampled outcomes across 1/6/24/48h: 54284; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46353067619 · **Generation:** 2397 · **Legacy run:** 46353067619
**Main quote time:** 2026-11-30T04:29:14.890398+00:00 · **Legacy report time:** 2026-11-30T04:30:06.169617+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 138.82 | 73.14 | +1.04% | 2.76x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 764.26 | 64.76 | -0.63% | 1.17x | WEAK 42/100 | HIGH 68/100 | Watch |
| 3 | XMR/USD ⭐ | 414.85 | 61.23 | +0.33% | 2.24x | STRONG 81/100 | VERY_HIGH 77/100 | Watch |
| 4 | PEPE/USD | 3.537e-06 | 57.04 | -0.31% | 1.21x | WEAK 39/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1671.26 | 56.29 | -0.23% | 0.54x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | HYPE/USD | 66.58 | 55.89 | -0.36% | 0.60x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | NEAR/USD | 2.9852 | 53.92 | -0.20% | 0.42x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XBT/USD | 60181.5 | 50.25 | -0.28% | 0.40x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XRP/USD | 0.94166 | 49.97 | -0.19% | 0.31x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SOL/USD | 71.76 | 49.81 | -0.19% | 0.22x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD | 0.0576645 | 47.00 | -0.22% | 0.17x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AAVE/USD | 93.23 | 45.36 | -0.12% | 0.97x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 138.81 | 67.60 | +0.96% | 8.49x | 6836 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 414.2 | 62.77 | +1.90% | 1.27x | 11145 | MODERATE 66/100 | HIGH 67/100 | Watch |

**Same-run overlap:** QNT/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
