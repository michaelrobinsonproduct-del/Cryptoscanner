# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T20:59:25.119230+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51167382272
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a4c4114f419a4674538df7567e5d46dda6d9325c (atomic ledger/results publication)
**Ledger generation:** 5066 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0501128 | 111.117 | 90.269 | +5.07% | +1.17% | 4.24x | 0.0 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 46911.9 | 105.716 | 84.766 | +4.25% | +1.19% | 5.31x | 0.0 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 67.51 | 93.465 | 78.653 | +3.59% | +0.15% | 2.41x | 3.0 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 4 | VVV/USD | 30.244 | 93.337 | 73.992 | +3.90% | +0.87% | 5.38x | 9.6 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ANTS/USD | 0.3338 | 91.460 | 71.468 | +9.16% | +1.00% | 5.79x | 9.0 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | STRONG 100/100 | HIGH 67/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1519.55 | 90.744 | 70.125 | +2.27% | +1.12% | 7.08x | 1.6 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ONDO/USD | 0.15659 | 87.929 | 90.852 | +6.03% | -0.59% | 1.00x | 12.8 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.10572 | 87.654 | 95.261 | +9.68% | -0.31% | 0.39x | 9.5 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | GEN/USD | 0.0339 | 86.305 | 79.489 | +10.86% | -0.99% | 2.18x | 8.8 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 10 | STRK/USD | 0.05306 | 79.293 | 74.906 | +8.98% | +1.43% | 0.72x | 20.7 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | LTC/USD | 42.83 | 78.199 | 70.197 | +2.81% | +1.15% | 1.23x | 2.3 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 12 | BNB/USD | 454.38 | 75.893 | 56.953 | +3.04% | +0.79% | 11.17x | 3.3 | 2026-12-22T20:59:16.216161+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.261 | 0.10572 | -0.31% | 0.39x |
| 2 | ONDO/USD | 90.852 | 0.15659 | -0.59% | 1.00x |
| 3 | XDG/USD | 90.269 | 0.0501128 | +1.17% | 4.24x |
| 4 | XBT/USD | 84.766 | 46911.9 | +1.19% | 5.31x |
| 5 | GEN/USD | 79.489 | 0.0339 | -0.99% | 2.18x |
| 6 | HYPE/USD | 78.653 | 67.51 | +0.15% | 2.41x |
| 7 | STRK/USD | 74.906 | 0.05306 | +1.43% | 0.72x |
| 8 | VVV/USD | 73.992 | 30.244 | +0.87% | 5.38x |
| 9 | ANTS/USD | 71.468 | 0.3338 | +1.00% | 5.79x |
| 10 | LTC/USD | 70.197 | 42.83 | +1.15% | 1.23x |
| 11 | ETH/USD | 70.125 | 1519.55 | +1.12% | 7.08x |
| 12 | BNB/USD | 56.953 | 454.38 | +0.79% | 11.17x |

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

- Persisted scans: 5066; predictions: 49417; observations: 3060026.
- Matured sampled outcomes across 1/6/24/48h: 144405; gap abstentions: 49248. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1010 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51167382272 · **Generation:** 5066 · **Legacy run:** 51167382272
**Main quote time:** 2026-12-22T20:59:25.119230+00:00 · **Legacy report time:** 2026-12-22T21:00:18.845957+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0501128 | 111.12 | +1.17% | 4.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 46911.9 | 105.72 | +1.19% | 5.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 67.51 | 93.46 | +0.15% | 2.41x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | VVV/USD | 30.244 | 93.34 | +0.87% | 5.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ANTS/USD | 0.3338 | 91.46 | +1.00% | 5.79x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1519.55 | 90.74 | +1.12% | 7.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ONDO/USD | 0.15659 | 87.93 | -0.59% | 1.00x | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 8 | ALGO/USD | 0.10572 | 87.65 | -0.31% | 0.39x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 9 | GEN/USD | 0.0339 | 86.31 | -0.99% | 2.18x | STRONG 73/100 | HIGH 61/100 | Watch |
| 10 | STRK/USD | 0.05306 | 79.29 | +1.43% | 0.72x | MODERATE 60/100 | VERY_HIGH 82/100 | Watch |
| 11 | LTC/USD | 42.83 | 78.20 | +1.15% | 1.23x | STRONG 74/100 | HIGH 62/100 | Watch |
| 12 | BNB/USD | 454.38 | 75.89 | +0.79% | 11.17x | STRONG 93/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 46943.3 | 100.00 | +0.68% | 1.54x | 160534 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0501925 | 100.00 | +0.92% | 3.38x | 7326 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 67.59 | 99.16 | +0.70% | 1.86x | 10446 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1521.95 | 81.64 | +0.49% | 1.85x | 46242 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XDG/USD, XBT/USD, HYPE/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
