# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T10:19:37.460298+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47314050057
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 87c0afcb39a9587cd686bd4a22e9fda0c5f62832 (atomic ledger/results publication)
**Ledger generation:** 2985 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10147 | 89.348 | 95.046 | +7.98% | -0.93% | 0.90x | 9.9 | 2026-12-04T10:19:33.673841+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.704 | 88.135 | 55.737 | +5.46% | +3.48% | 3.62x | 31.2 | 2026-12-04T10:19:33.673841+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | STABLE/USD | 0.02272 | 49.570 | 48.998 | +4.94% | -1.22% | 1.67x | 35.2 | 2026-12-04T10:19:33.673841+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | BILL/USD | 0.004454 | 44.019 | 35.451 | +1.20% | +1.18% | 1.27x | 13.5 | 2026-12-04T10:19:33.673841+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 5 | WIF/USD | 0.1362 | 31.960 | 30.966 | +0.89% | +0.30% | 0.95x | 14.7 | 2026-12-04T10:19:33.673841+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | CAP/USD | 0.090469 | 31.171 | 30.221 | +0.47% | -0.08% | 1.14x | 11.2 | 2026-12-04T10:19:33.673841+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.046 | 0.10147 | -0.93% | 0.90x |
| 2 | PIEVERSE/USD | 55.737 | 2.704 | +3.48% | 3.62x |
| 3 | STABLE/USD | 48.998 | 0.02272 | -1.22% | 1.67x |
| 4 | BILL/USD | 35.451 | 0.004454 | +1.18% | 1.27x |
| 5 | WIF/USD | 30.966 | 0.1362 | +0.30% | 0.95x |
| 6 | CAP/USD | 30.221 | 0.090469 | -0.08% | 1.14x |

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

- Persisted scans: 2985; predictions: 27235; observations: 1810826.
- Matured sampled outcomes across 1/6/24/48h: 74972; gap abstentions: 29761. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47314050057 · **Generation:** 2985 · **Legacy run:** 47314050057
**Main quote time:** 2026-12-04T10:19:37.460298+00:00 · **Legacy report time:** 2026-12-04T10:20:30.477453+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10147 | 89.35 | -0.93% | 0.90x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 2.704 | 88.14 | +3.48% | 3.62x | STRONG 99/100 | VERY_HIGH 82/100 | Watch |
| 3 | STABLE/USD | 0.02272 | 49.57 | -1.22% | 1.67x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | BILL/USD | 0.004454 | 44.02 | +1.18% | 1.27x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 5 | WIF/USD | 0.1362 | 31.96 | +0.30% | 0.95x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 6 | CAP/USD | 0.090469 | 31.17 | -0.08% | 1.14x | WEAK 21/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 2.7053 | 82.01 | +3.47% | 7.46x | 1936 | STRONG 96/100 | VERY_HIGH 82/100 | Watch |
| 2 | ASTER/USD | 0.40281 | 41.79 | +1.15% | 2.04x | 10584 | STRONG 71/100 | HIGH 61/100 | Watch |

**Same-run overlap:** PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
