# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T20:31:17.902887+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49159375169
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 138330cb4a3d46243b0677b11d99507341eac989 (atomic ledger/results publication)
**Ledger generation:** 4038 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 61.69 | 98.417 | 82.524 | +4.05% | +0.18% | 4.27x | 1.6 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 2 | SOL/USD | 57.91 | 76.187 | 64.191 | +1.44% | +0.40% | 2.00x | 1.7 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 731.25 | 70.337 | 69.870 | +2.42% | +0.55% | 0.77x | 4.1 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 4 | KAS/USD | 0.02434 | 69.820 | 64.638 | +9.25% | +0.04% | 1.50x | 32.9 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | ETH/USD | 1476.13 | 69.318 | 63.909 | +1.28% | +0.16% | 1.46x | 0.1 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 47941.2 | 63.985 | 59.967 | +0.71% | +0.15% | 1.33x | 0.0 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78926 | 63.549 | 65.500 | +1.55% | +0.11% | 0.75x | 0.8 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.5179 | 61.960 | 64.673 | +1.81% | +0.37% | 0.55x | 6.0 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TRX/USD | 0.276674 | 59.751 | 44.393 | +1.44% | +0.07% | 5.26x | 1.7 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 10 | LTC/USD | 40.38 | 56.041 | 62.623 | +1.36% | -0.30% | 0.49x | 2.5 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XDG/USD | 0.0481516 | 52.050 | 46.868 | +1.25% | +0.32% | 1.36x | 1.1 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5833 | 48.372 | 40.792 | +0.85% | +0.29% | 1.61x | 3.4 | 2026-12-13T20:31:12.402672+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 82.524 | 61.69 | +0.18% | 4.27x |
| 2 | ZEC/USD | 69.870 | 731.25 | +0.55% | 0.77x |
| 3 | XRP/USD | 65.500 | 0.78926 | +0.11% | 0.75x |
| 4 | NEAR/USD | 64.673 | 2.5179 | +0.37% | 0.55x |
| 5 | KAS/USD | 64.638 | 0.02434 | +0.04% | 1.50x |
| 6 | SOL/USD | 64.191 | 57.91 | +0.40% | 2.00x |
| 7 | ETH/USD | 63.909 | 1476.13 | +0.16% | 1.46x |
| 8 | LTC/USD | 62.623 | 40.38 | -0.30% | 0.49x |
| 9 | XBT/USD | 59.967 | 47941.2 | +0.15% | 1.33x |
| 10 | XDG/USD | 46.868 | 0.0481516 | +0.32% | 1.36x |
| 11 | TRX/USD | 44.393 | 0.276674 | +0.07% | 5.26x |
| 12 | SUI/USD | 40.792 | 0.5833 | +0.29% | 1.61x |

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

- Persisted scans: 4038; predictions: 38684; observations: 2443232.
- Matured sampled outcomes across 1/6/24/48h: 113935; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 969 (sampled only; not a success-rate estimate).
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

**Writer:** 49159375169 · **Generation:** 4038 · **Legacy run:** 49159375169
**Main quote time:** 2026-12-13T20:31:17.902887+00:00 · **Legacy report time:** 2026-12-13T20:32:13.495812+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.69 | 98.42 | +0.18% | 4.27x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD | 57.91 | 76.19 | +0.40% | 2.00x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 731.25 | 70.34 | +0.55% | 0.77x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 4 | KAS/USD | 0.02434 | 69.82 | +0.04% | 1.50x | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |
| 5 | ETH/USD ⭐ | 1476.13 | 69.32 | +0.16% | 1.46x | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 47941.2 | 63.99 | +0.15% | 1.33x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD | 0.78926 | 63.55 | +0.11% | 0.75x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD | 2.5179 | 61.96 | +0.37% | 0.55x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | TRX/USD | 0.276674 | 59.75 | +0.07% | 5.26x | STRONG 75/100 | HIGH 60/100 | Watch |
| 10 | LTC/USD | 40.38 | 56.04 | -0.30% | 0.49x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XDG/USD | 0.0481516 | 52.05 | +0.32% | 1.36x | STRONG 71/100 | HIGH 55/100 | Watch |
| 12 | SUI/USD | 0.5833 | 48.37 | +0.29% | 1.61x | MODERATE 69/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 61.69 | 100.00 | +0.18% | 4.27x | 7940 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD | 3.654e-06 | 77.12 | +0.08% | 52.28x | 2457 | STRONG 84/100 | HIGH 60/100 | Watch |
| 3 | DOT/USD | 0.5539 | 76.19 | +0.40% | 2.33x | 8631 | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1475.11 | 68.68 | +0.16% | 1.46x | 29163 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
