# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T12:31:27.050304+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46418347755
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** f404a0114ee451d0c6a28d68049a4184596e2078 (atomic ledger/results publication)
**Ledger generation:** 2444 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.01179 | 84.028 | 59.496 | +4.43% | +1.91% | 3.46x | 8.5 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | STRONG 97/100 | HIGH 60/100 | Consider small entry | WATCH |
| 2 | USELESS/USD | 0.08019 | 81.223 | 69.714 | +10.97% | +1.82% | 1.24x | 21.2 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | SKY/USD | 0.04912 | 79.453 | 64.860 | +4.85% | -0.08% | 5.95x | 6.1 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | STRONG 70/100 | HIGH 66/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0578915 | 75.473 | 60.527 | +0.79% | -0.01% | 3.90x | 0.0 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XCN/USD | 0.00319 | 73.129 | 67.275 | +8.50% | -1.83% | 7.71x | 31.5 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | ZEC/USD | 765.26 | 69.889 | 64.066 | +1.98% | +0.77% | 1.20x | 9.6 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SYRUP/USD | 0.07178 | 61.682 | 54.752 | +4.47% | -0.04% | 1.71x | 15.3 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.9698 | 61.140 | 56.530 | +0.53% | +0.41% | 1.25x | 4.4 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XLM/USD | 0.122479 | 56.357 | 48.268 | +0.38% | -0.11% | 1.86x | 0.1 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.485e-06 | 55.548 | 42.503 | +0.40% | +0.12% | 2.25x | 5.7 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 11 | AAVE/USD | 92.38 | 54.719 | 39.091 | +0.84% | +0.23% | 2.45x | 5.4 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 12 | DOT/USD | 0.639 | 44.645 | 41.043 | +1.32% | -0.14% | 1.43x | 1.6 | 2026-11-30T12:31:18.779664+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 69.714 | 0.08019 | +1.82% | 1.24x |
| 2 | XCN/USD | 67.275 | 0.00319 | -1.83% | 7.71x |
| 3 | SKY/USD | 64.860 | 0.04912 | -0.08% | 5.95x |
| 4 | ZEC/USD | 64.066 | 765.26 | +0.77% | 1.20x |
| 5 | XDG/USD | 60.527 | 0.0578915 | -0.01% | 3.90x |
| 6 | FUN/USD | 59.496 | 0.01179 | +1.91% | 3.46x |
| 7 | NEAR/USD | 56.530 | 2.9698 | +0.41% | 1.25x |
| 8 | SYRUP/USD | 54.752 | 0.07178 | -0.04% | 1.71x |
| 9 | XLM/USD | 48.268 | 0.122479 | -0.11% | 1.86x |
| 10 | PEPE/USD | 42.503 | 3.485e-06 | +0.12% | 2.25x |
| 11 | DOT/USD | 41.043 | 0.639 | -0.14% | 1.43x |
| 12 | AAVE/USD | 39.091 | 92.38 | +0.23% | 2.45x |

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

- Persisted scans: 2444; predictions: 21671; observations: 1480802.
- Matured sampled outcomes across 1/6/24/48h: 55948; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46418347755 · **Generation:** 2444 · **Legacy run:** 46418347755
**Main quote time:** 2026-11-30T12:31:27.050304+00:00 · **Legacy report time:** 2026-11-30T12:32:15.673716+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.01179 | 84.03 | +1.91% | 3.46x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | USELESS/USD ⭐ | 0.08019 | 81.22 | +1.82% | 1.24x | STRONG 76/100 | VERY_HIGH 79/100 | Watch |
| 3 | SKY/USD | 0.04912 | 79.45 | -0.08% | 5.95x | STRONG 70/100 | HIGH 66/100 | Watch |
| 4 | XDG/USD | 0.0578915 | 75.47 | -0.01% | 3.90x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 5 | XCN/USD | 0.00319 | 73.13 | -1.83% | 7.71x | MODERATE 57/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | ZEC/USD ⭐ | 765.26 | 69.89 | +0.77% | 1.20x | STRONG 80/100 | HIGH 62/100 | Watch |
| 7 | SYRUP/USD | 0.07178 | 61.68 | -0.04% | 1.71x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |
| 8 | NEAR/USD ⭐ | 2.9698 | 61.14 | +0.41% | 1.25x | STRONG 76/100 | HIGH 55/100 | Watch |
| 9 | XLM/USD | 0.122479 | 56.36 | -0.11% | 1.86x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 10 | PEPE/USD ⭐ | 3.485e-06 | 55.55 | +0.12% | 2.25x | STRONG 83/100 | HIGH 55/100 | Watch |
| 11 | AAVE/USD | 92.38 | 54.72 | +0.23% | 2.45x | STRONG 82/100 | HIGH 60/100 | Watch |
| 12 | DOT/USD | 0.639 | 44.64 | -0.14% | 1.43x | WEAK 42/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.01171 | 81.99 | +1.91% | 3.46x | 5481 | STRONG 96/100 | VERY_HIGH 72/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.08007 | 78.23 | +1.82% | 1.24x | 2474 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |
| 3 | ZEC/USD ⭐ | 764.16 | 67.12 | +0.77% | 1.20x | 24489 | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.9658 | 51.59 | +0.41% | 1.25x | 12120 | STRONG 71/100 | HIGH 55/100 | Watch |
| 5 | PEPE/USD ⭐ | 3.485e-06 | 48.91 | +0.12% | 2.25x | 7142 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** FUN/USD, USELESS/USD, ZEC/USD, NEAR/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
