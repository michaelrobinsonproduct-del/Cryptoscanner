# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T23:44:11.495102+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46324503146
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 68415d7b4925ae221a54c0a164843a58d03d0a05 (atomic ledger/results publication)
**Ledger generation:** 2369 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 64.93 | 102.471 | 78.895 | +3.52% | +1.72% | 3.05x | 1.5 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZRO/USD | 1.127 | 96.079 | 72.458 | +6.32% | +1.72% | 4.67x | 17.7 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 743.47 | 91.853 | 76.237 | +3.37% | +2.23% | 1.45x | 4.7 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 4 | DRV/USD | 0.36971 | 88.427 | 67.921 | +6.89% | +1.10% | 3.78x | 21.9 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1183 | 83.493 | 63.928 | +11.18% | +3.77% | 1.07x | 25.4 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | MODERATE 67/100 | EXTREME 96/100 | Do nothing | WATCH |
| 6 | PUMP/USD | 0.002645 | 82.430 | 63.504 | +4.17% | +1.62% | 2.08x | 3.8 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | STRONG 96/100 | HIGH 60/100 | Consider small entry | WATCH |
| 7 | PEPE/USD | 3.462e-06 | 81.197 | 61.173 | +2.55% | +1.59% | 2.21x | 2.9 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XDG/USD | 0.0571661 | 78.848 | 58.247 | +0.81% | +1.12% | 4.70x | 1.3 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | SOL/USD | 71.19 | 72.154 | 61.349 | +1.01% | +1.43% | 1.37x | 1.4 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XBT/USD | 59828.5 | 70.582 | 60.954 | +0.85% | +1.23% | 1.35x | 0.0 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.05378 | 68.656 | 68.958 | +2.13% | +1.05% | 0.45x | 1.9 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TAO/USD | 184.561 | 64.674 | 62.881 | +1.52% | +1.41% | 0.48x | 5.3 | 2026-11-29T23:44:05.246970+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 78.895 | 64.93 | +1.72% | 3.05x |
| 2 | ZEC/USD | 76.237 | 743.47 | +2.23% | 1.45x |
| 3 | ZRO/USD | 72.458 | 1.127 | +1.72% | 4.67x |
| 4 | NIGHT/USD | 68.958 | 0.05378 | +1.05% | 0.45x |
| 5 | DRV/USD | 67.921 | 0.36971 | +1.10% | 3.78x |
| 6 | PONS/USD | 63.928 | 0.1183 | +3.77% | 1.07x |
| 7 | PUMP/USD | 63.504 | 0.002645 | +1.62% | 2.08x |
| 8 | TAO/USD | 62.881 | 184.561 | +1.41% | 0.48x |
| 9 | SOL/USD | 61.349 | 71.19 | +1.43% | 1.37x |
| 10 | PEPE/USD | 61.173 | 3.462e-06 | +1.59% | 2.21x |
| 11 | XBT/USD | 60.954 | 59828.5 | +1.23% | 1.35x |
| 12 | XDG/USD | 58.247 | 0.0571661 | +1.12% | 4.70x |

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

- Persisted scans: 2369; predictions: 20810; observations: 1435135.
- Matured sampled outcomes across 1/6/24/48h: 53192; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 175 (sampled only; not a success-rate estimate).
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

**Writer:** 46324503146 · **Generation:** 2369 · **Legacy run:** 46324503146
**Main quote time:** 2026-11-29T23:44:11.495102+00:00 · **Legacy report time:** 2026-11-29T23:45:14.653988+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 64.93 | 102.47 | +1.72% | 3.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZRO/USD ⭐ | 1.127 | 96.08 | +1.72% | 4.67x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 743.47 | 91.85 | +2.23% | 1.45x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | DRV/USD | 0.36971 | 88.43 | +1.10% | 3.78x | STRONG 89/100 | VERY_HIGH 72/100 | Watch |
| 5 | PONS/USD | 0.1183 | 83.49 | +3.77% | 1.07x | MODERATE 67/100 | EXTREME 96/100 | Do nothing |
| 6 | PUMP/USD ⭐ | 0.002645 | 82.43 | +1.62% | 2.08x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 7 | PEPE/USD ⭐ | 3.462e-06 | 81.20 | +1.59% | 2.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XDG/USD | 0.0571661 | 78.85 | +1.12% | 4.70x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 9 | SOL/USD | 71.19 | 72.15 | +1.43% | 1.37x | STRONG 81/100 | HIGH 55/100 | Watch |
| 10 | XBT/USD ⭐ | 59828.5 | 70.58 | +1.23% | 1.35x | STRONG 90/100 | HIGH 55/100 | Watch |
| 11 | NIGHT/USD | 0.05378 | 68.66 | +1.05% | 0.45x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 12 | TAO/USD | 184.561 | 64.67 | +1.41% | 0.48x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 744.02 | 95.41 | +2.69% | 2.40x | 22304 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 65.38 | 92.37 | +2.37% | 1.06x | 19681 | STRONG 91/100 | HIGH 62/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.002646 | 84.83 | +1.77% | 2.45x | 3615 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 4 | ZRO/USD ⭐ | 1.131 | 81.90 | +2.17% | 4.38x | 1816 | STRONG 96/100 | HIGH 67/100 | Consider small entry |
| 5 | FUN/USD | 0.01142 | 81.21 | +1.24% | 2.49x | 5142 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 6 | PEPE/USD ⭐ | 3.462e-06 | 81.01 | +1.73% | 2.29x | 7616 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 59838.4 | 66.67 | +0.95% | 1.36x | 136797 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, ZRO/USD, ZEC/USD, PUMP/USD, PEPE/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
