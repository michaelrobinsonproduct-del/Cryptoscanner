# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T21:50:48.863428+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49030113922
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 245efe7428d4722a737c71aeba04136224bc4b81 (atomic ledger/results publication)
**Ledger generation:** 3941 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DGAI/USD | 0.82075 | 84.792 | 81.984 | +6.87% | +0.15% | 1.20x | 14.4 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | MODERATE 62/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XBT/USD | 47993.2 | 80.553 | 70.807 | +2.26% | +0.26% | 1.85x | 0.0 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 39.92 | 80.292 | 76.561 | +3.26% | +0.55% | 1.10x | 2.5 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ZEC/USD | 725.11 | 78.980 | 62.494 | +1.14% | +0.30% | 23.49x | 1.0 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | AAVE/USD | 91.38 | 78.556 | 58.356 | +3.31% | +1.04% | 2.97x | 5.5 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ETH/USD | 1467.13 | 72.792 | 63.822 | +1.27% | +0.22% | 1.79x | 0.1 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | BAT/USD | 0.05874 | 65.169 | 61.218 | +5.53% | +0.93% | 0.93x | 17.1 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | TRX/USD | 0.272876 | 63.134 | 48.562 | +1.95% | -0.09% | 9.67x | 1.5 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 9 | XRP/USD | 0.78226 | 61.096 | 62.260 | +1.06% | +0.14% | 0.81x | 0.3 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 57.58 | 58.877 | 56.807 | +0.51% | +0.28% | 1.07x | 3.5 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TNSR/USD | 0.01584 | 52.441 | 63.286 | +7.10% | -0.81% | 0.32x | 25.3 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | WEAK 21/100 | EXTREME 100/100 | Do nothing | WATCH |
| 12 | SENT/USD | 0.02644 | 46.868 | 47.087 | +2.35% | +0.49% | 0.73x | 0.4 | 2026-12-12T21:50:41.654260+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 81.984 | 0.82075 | +0.15% | 1.20x |
| 2 | LTC/USD | 76.561 | 39.92 | +0.55% | 1.10x |
| 3 | XBT/USD | 70.807 | 47993.2 | +0.26% | 1.85x |
| 4 | ETH/USD | 63.822 | 1467.13 | +0.22% | 1.79x |
| 5 | TNSR/USD | 63.286 | 0.01584 | -0.81% | 0.32x |
| 6 | ZEC/USD | 62.494 | 725.11 | +0.30% | 23.49x |
| 7 | XRP/USD | 62.260 | 0.78226 | +0.14% | 0.81x |
| 8 | BAT/USD | 61.218 | 0.05874 | +0.93% | 0.93x |
| 9 | AAVE/USD | 58.356 | 91.38 | +1.04% | 2.97x |
| 10 | SOL/USD | 56.807 | 57.58 | +0.28% | 1.07x |
| 11 | TRX/USD | 48.562 | 0.272876 | -0.09% | 9.67x |
| 12 | SENT/USD | 47.087 | 0.02644 | +0.49% | 0.73x |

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

- Persisted scans: 3941; predictions: 37529; observations: 2384838.
- Matured sampled outcomes across 1/6/24/48h: 109250; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 873 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49030113922 · **Generation:** 3941 · **Legacy run:** 49030113922
**Main quote time:** 2026-12-12T21:50:48.863428+00:00 · **Legacy report time:** 2026-12-12T21:51:33.607018+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.82075 | 84.79 | +0.15% | 1.20x | STRONG 72/100 | HIGH 68/100 | Watch |
| 2 | XBT/USD ⭐ | 47993.2 | 80.55 | +0.26% | 1.85x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 39.92 | 80.29 | +0.55% | 1.10x | STRONG 85/100 | HIGH 62/100 | Watch |
| 4 | ZEC/USD | 725.11 | 78.98 | +0.30% | 23.49x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | AAVE/USD ⭐ | 91.38 | 78.56 | +1.04% | 2.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ETH/USD ⭐ | 1467.13 | 72.79 | +0.22% | 1.79x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | BAT/USD | 0.05874 | 65.17 | +0.93% | 0.93x | MODERATE 58/100 | VERY_HIGH 80/100 | Watch |
| 8 | TRX/USD | 0.272876 | 63.13 | -0.09% | 9.67x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 9 | XRP/USD | 0.78226 | 61.10 | +0.14% | 0.81x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 57.58 | 58.88 | +0.28% | 1.07x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 11 | TNSR/USD | 0.01584 | 52.44 | -0.81% | 0.32x | WEAK 21/100 | EXTREME 100/100 | Do nothing |
| 12 | SENT/USD | 0.02644 | 46.87 | +0.49% | 0.73x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 39.9 | 87.52 | +0.55% | 1.10x | 16150 | STRONG 89/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD ⭐ | 47980.6 | 82.91 | +0.26% | 1.85x | 117074 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | DGAI/USD ⭐ | 0.81995 | 79.78 | +0.15% | 1.20x | 37214 | MODERATE 60/100 | VERY_HIGH 84/100 | Watch |
| 4 | AAVE/USD ⭐ | 91.35 | 77.08 | +1.04% | 2.97x | 2884 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1466.64 | 70.45 | +0.22% | 1.79x | 25457 | STRONG 90/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** DGAI/USD, XBT/USD, LTC/USD, AAVE/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
