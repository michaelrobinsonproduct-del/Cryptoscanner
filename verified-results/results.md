# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T01:59:03.571030+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47247433289
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2296e823bebc1fce7cb725706f4d979bae3de832 (atomic ledger/results publication)
**Ledger generation:** 2936 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09882 | 79.078 | 85.551 | +5.16% | +0.10% | 0.30x | 11.2 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.498 | 77.116 | 56.142 | +0.37% | +1.19% | 3.07x | 2.9 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ADA/USD | 0.142231 | 72.977 | 59.642 | +1.15% | +0.23% | 2.22x | 6.8 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ZEC/USD | 958.01 | 72.964 | 64.038 | +1.56% | +0.57% | 1.61x | 3.8 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XDG/USD | 0.056976 | 72.706 | 62.788 | +1.13% | +0.24% | 1.87x | 0.3 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | PUMP/USD | 0.002661 | 68.297 | 68.718 | +2.50% | +1.45% | 0.23x | 7.5 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | INJ/USD | 6.345 | 66.573 | 57.972 | +0.87% | +1.41% | 1.15x | 6.3 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SUI/USD | 0.661 | 65.304 | 66.090 | +1.69% | +0.40% | 0.72x | 1.5 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LTC/USD | 40.3 | 62.916 | 57.601 | +0.55% | -0.05% | 1.56x | 2.5 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 10 | DASH/USD | 32.602 | 59.835 | 61.094 | +1.44% | -0.06% | 0.90x | 8.0 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 11 | LINK/USD | 8.66183 | 59.028 | 59.581 | +0.89% | +0.13% | 0.88x | 3.3 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.344e-06 | 58.620 | 59.629 | +0.87% | +0.69% | 0.55x | 3.0 | 2026-12-04T01:58:55.019263+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 85.551 | 0.09882 | +0.10% | 0.30x |
| 2 | PUMP/USD | 68.718 | 0.002661 | +1.45% | 0.23x |
| 3 | SUI/USD | 66.090 | 0.661 | +0.40% | 0.72x |
| 4 | ZEC/USD | 64.038 | 958.01 | +0.57% | 1.61x |
| 5 | XDG/USD | 62.788 | 0.056976 | +0.24% | 1.87x |
| 6 | DASH/USD | 61.094 | 32.602 | -0.06% | 0.90x |
| 7 | ADA/USD | 59.642 | 0.142231 | +0.23% | 2.22x |
| 8 | PEPE/USD | 59.629 | 3.344e-06 | +0.69% | 0.55x |
| 9 | LINK/USD | 59.581 | 8.66183 | +0.13% | 0.88x |
| 10 | INJ/USD | 57.972 | 6.345 | +1.41% | 1.15x |
| 11 | LTC/USD | 57.601 | 40.3 | -0.05% | 1.56x |
| 12 | NEAR/USD | 56.142 | 3.498 | +1.19% | 3.07x |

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

- Persisted scans: 2936; predictions: 26909; observations: 1780985.
- Matured sampled outcomes across 1/6/24/48h: 74043; gap abstentions: 28953. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47247433289 · **Generation:** 2936 · **Legacy run:** 47247433289
**Main quote time:** 2026-12-04T01:59:03.571030+00:00 · **Legacy report time:** 2026-12-04T01:59:54.816923+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09882 | 79.08 | +0.10% | 0.30x | MODERATE 55/100 | VERY_HIGH 76/100 | Watch |
| 2 | NEAR/USD | 3.498 | 77.12 | +1.19% | 3.07x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | ADA/USD ⭐ | 0.142231 | 72.98 | +0.23% | 2.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEC/USD ⭐ | 958.01 | 72.96 | +0.57% | 1.61x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.056976 | 72.71 | +0.24% | 1.87x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 6 | PUMP/USD | 0.002661 | 68.30 | +1.45% | 0.23x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 7 | INJ/USD | 6.345 | 66.57 | +1.41% | 1.15x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 8 | SUI/USD | 0.661 | 65.30 | +0.40% | 0.72x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 9 | LTC/USD | 40.3 | 62.92 | -0.05% | 1.56x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 10 | DASH/USD | 32.602 | 59.83 | -0.06% | 0.90x | WEAK 35/100 | HIGH 68/100 | Watch |
| 11 | LINK/USD | 8.66183 | 59.03 | +0.13% | 0.88x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 12 | PEPE/USD | 3.344e-06 | 58.62 | +0.69% | 0.55x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0568541 | 66.41 | +0.24% | 1.87x | 21497 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 2 | ADA/USD ⭐ | 0.142231 | 61.15 | +0.23% | 2.22x | 20010 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | AUD/USD | 0.66278 | 60.36 | +0.07% | 8.24x | 9066 | STRONG 75/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD ⭐ | 948.4 | 60.09 | +0.57% | 1.61x | 109383 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ADA/USD, ZEC/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
