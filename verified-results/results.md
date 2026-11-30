# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T00:49:06.383833+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46330710745
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** d95d814c5cc638f1b6b538dbda8c8f86420a393e (atomic ledger/results publication)
**Ledger generation:** 2375 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.9633 | 72.689 | 54.477 | +0.31% | +0.64% | 8.21x | 5.4 | 2026-11-30T00:49:00.396423+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 410.99 | 60.831 | 56.814 | +0.80% | +0.16% | 1.32x | 7.5 | 2026-11-30T00:49:00.396423+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 757.86 | 57.400 | 59.103 | +0.99% | +0.91% | 0.38x | 5.7 | 2026-11-30T00:49:00.396423+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | WLD/USD | 0.2423 | 50.742 | 34.082 | +0.41% | +0.33% | 3.42x | 4.1 | 2026-11-30T00:49:00.396423+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 5 | TAO/USD | 185.7314 | 47.779 | 52.908 | +0.26% | +0.61% | 0.18x | 7.8 | 2026-11-30T00:49:00.396423+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.485e-06 | 47.084 | 47.147 | +0.40% | +0.26% | 0.86x | 5.7 | 2026-11-30T00:49:00.396423+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SENT/USD | 0.024383 | 45.976 | 42.973 | +2.21% | +0.36% | 1.12x | 7.4 | 2026-11-30T00:49:00.396423+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | AAVE/USD | 91.94 | 41.522 | 35.873 | +0.36% | +0.25% | 1.44x | 5.4 | 2026-11-30T00:49:00.396423+00:00 | Not calibrated | MODERATE 66/100 | HIGH 60/100 | Watch | WATCH |
| 9 | QNT/USD | 136.78 | 38.887 | 36.477 | +0.54% | +0.82% | 0.83x | 9.5 | 2026-11-30T00:49:00.396423+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XCN/USD | 0.00295 | 14.984 | 20.127 | +0.34% | +0.68% | 0.15x | 33.9 | 2026-11-30T00:49:00.396423+00:00 | Not calibrated | WEAK 27/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 59.103 | 757.86 | +0.91% | 0.38x |
| 2 | XMR/USD | 56.814 | 410.99 | +0.16% | 1.32x |
| 3 | NEAR/USD | 54.477 | 2.9633 | +0.64% | 8.21x |
| 4 | TAO/USD | 52.908 | 185.7314 | +0.61% | 0.18x |
| 5 | PEPE/USD | 47.147 | 3.485e-06 | +0.26% | 0.86x |
| 6 | SENT/USD | 42.973 | 0.024383 | +0.36% | 1.12x |
| 7 | QNT/USD | 36.477 | 136.78 | +0.82% | 0.83x |
| 8 | AAVE/USD | 35.873 | 91.94 | +0.25% | 1.44x |
| 9 | WLD/USD | 34.082 | 0.2423 | +0.33% | 3.42x |
| 10 | XCN/USD | 20.127 | 0.00295 | +0.68% | 0.15x |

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

- Persisted scans: 2375; predictions: 20861; observations: 1438789.
- Matured sampled outcomes across 1/6/24/48h: 53427; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46330710745 · **Generation:** 2375 · **Legacy run:** 46330710745
**Main quote time:** 2026-11-30T00:49:06.383833+00:00 · **Legacy report time:** 2026-11-30T00:49:52.505549+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.9633 | 72.69 | +0.64% | 8.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 410.99 | 60.83 | +0.16% | 1.32x | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 757.86 | 57.40 | +0.91% | 0.38x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 4 | WLD/USD | 0.2423 | 50.74 | +0.33% | 3.42x | STRONG 80/100 | HIGH 60/100 | Watch |
| 5 | TAO/USD | 185.7314 | 47.78 | +0.61% | 0.18x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 6 | PEPE/USD | 3.485e-06 | 47.08 | +0.26% | 0.86x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 7 | SENT/USD ⭐ | 0.024383 | 45.98 | +0.36% | 1.12x | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |
| 8 | AAVE/USD ⭐ | 91.94 | 41.52 | +0.25% | 1.44x | STRONG 76/100 | HIGH 60/100 | Watch |
| 9 | QNT/USD | 136.78 | 38.89 | +0.82% | 0.83x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 10 | XCN/USD | 0.00295 | 14.98 | +0.68% | 0.15x | WEAK 27/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.024363 | 56.57 | +0.36% | 1.12x | 5255 | STRONG 73/100 | VERY_HIGH 74/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.9584 | 55.56 | +0.64% | 8.21x | 12493 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 411.03 | 48.45 | +0.16% | 1.32x | 11109 | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | FUN/USD | 0.01145 | 48.16 | +1.50% | 1.79x | 5039 | MODERATE 59/100 | VERY_HIGH 72/100 | Watch |
| 5 | AAVE/USD ⭐ | 91.87 | 33.49 | +0.25% | 1.44x | 3755 | STRONG 72/100 | HIGH 60/100 | Watch |

**Same-run overlap:** NEAR/USD, XMR/USD, SENT/USD, AAVE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
