# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T19:16:10.820743+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52157502131
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e162cda3e9f80d0c7b8b9f8deed73b68a8d0cc75 (atomic ledger/results publication)
**Ledger generation:** 5599 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04068 | 92.687 | 84.776 | +6.10% | +1.73% | 0.93x | 2.5 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XMR/USD | 402.21 | 86.782 | 73.217 | +3.37% | +0.73% | 1.99x | 10.7 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 70.32 | 72.600 | 56.388 | +1.19% | +0.24% | 5.07x | 1.4 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LTC/USD | 42.71 | 72.436 | 56.028 | +1.26% | +0.28% | 11.43x | 2.3 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | PUMP/USD | 0.003422 | 70.942 | 74.743 | +9.36% | -0.67% | 0.95x | 14.6 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.72217 | 68.815 | 65.636 | +4.80% | -0.10% | 1.37x | 22.5 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | ZEC/USD | 828.56 | 68.242 | 74.956 | +3.10% | +0.32% | 0.17x | 3.5 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SOL/USD | 61.08 | 61.986 | 67.733 | +1.94% | -0.02% | 0.43x | 1.6 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XBT/USD | 50118.1 | 58.874 | 66.633 | +1.66% | -0.10% | 0.27x | 0.0 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ETH/USD | 1607.3 | 58.551 | 67.414 | +1.85% | +0.05% | 0.09x | 1.1 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 187 | 55.141 | 59.888 | +0.70% | +0.21% | 0.42x | 0.0 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRX/USD | 0.286523 | 50.638 | 35.441 | +0.28% | +0.04% | 4.17x | 1.5 | 2026-12-27T19:16:04.081904+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 84.776 | 0.04068 | +1.73% | 0.93x |
| 2 | ZEC/USD | 74.956 | 828.56 | +0.32% | 0.17x |
| 3 | PUMP/USD | 74.743 | 0.003422 | -0.67% | 0.95x |
| 4 | XMR/USD | 73.217 | 402.21 | +0.73% | 1.99x |
| 5 | SOL/USD | 67.733 | 61.08 | -0.02% | 0.43x |
| 6 | ETH/USD | 67.414 | 1607.3 | +0.05% | 0.09x |
| 7 | XBT/USD | 66.633 | 50118.1 | -0.10% | 0.27x |
| 8 | DGAI/USD | 65.636 | 0.72217 | -0.10% | 1.37x |
| 9 | TAO/USD | 59.888 | 187 | +0.21% | 0.42x |
| 10 | HYPE/USD | 56.388 | 70.32 | +0.24% | 5.07x |
| 11 | LTC/USD | 56.028 | 42.71 | +0.28% | 11.43x |
| 12 | TRX/USD | 35.441 | 0.286523 | +0.04% | 4.17x |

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

- Persisted scans: 5599; predictions: 54060; observations: 3381091.
- Matured sampled outcomes across 1/6/24/48h: 163989; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52157502131 · **Generation:** 5599 · **Legacy run:** 52157502131
**Main quote time:** 2026-12-27T19:16:10.820743+00:00 · **Legacy report time:** 2026-12-27T19:16:44.568870+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.04068 | 92.69 | +1.73% | 0.93x | STRONG 76/100 | HIGH 62/100 | Watch |
| 2 | XMR/USD ⭐ | 402.21 | 86.78 | +0.73% | 1.99x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 70.32 | 72.60 | +0.24% | 5.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD ⭐ | 42.71 | 72.44 | +0.28% | 11.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | PUMP/USD | 0.003422 | 70.94 | -0.67% | 0.95x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 6 | DGAI/USD | 0.72217 | 68.82 | -0.10% | 1.37x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 7 | ZEC/USD | 828.56 | 68.24 | +0.32% | 0.17x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 8 | SOL/USD | 61.08 | 61.99 | -0.02% | 0.43x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | XBT/USD | 50118.1 | 58.87 | -0.10% | 0.27x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ETH/USD | 1607.3 | 58.55 | +0.05% | 0.09x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 187 | 55.14 | +0.21% | 0.42x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRX/USD | 0.286523 | 50.64 | +0.04% | 4.17x | STRONG 70/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 402.29 | 84.38 | +0.73% | 1.99x | 9282 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 70.35 | 66.14 | +0.24% | 5.07x | 5325 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 42.7 | 62.31 | +0.28% | 11.43x | 9390 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD, HYPE/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
