# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T22:43:23.894891+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46197752741
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 2343584dbb5ff28b49bbeb904d48ab1b815aa544 (atomic ledger/results publication)
**Ledger generation:** 2216 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 428.57 | 92.282 | 90.676 | +5.23% | +0.22% | 1.05x | 1.9 | 2026-11-28T22:43:18.915969+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05243 | 86.107 | 77.790 | +4.36% | +1.00% | 1.33x | 9.6 | 2026-11-28T22:43:18.915969+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SENT/USD | 0.02489 | 54.469 | 62.076 | +4.96% | +0.19% | 0.14x | 8.0 | 2026-11-28T22:43:18.915969+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | VVV/USD | 26.102 | 43.779 | 44.505 | +1.37% | +0.12% | 0.87x | 8.1 | 2026-11-28T22:43:18.915969+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |
| 5 | BCH/USD | 211.16 | 39.584 | 47.766 | +2.01% | +0.04% | 0.16x | 5.2 | 2026-11-28T22:43:18.915969+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 90.676 | 428.57 | +0.22% | 1.05x |
| 2 | NIGHT/USD | 77.790 | 0.05243 | +1.00% | 1.33x |
| 3 | SENT/USD | 62.076 | 0.02489 | +0.19% | 0.14x |
| 4 | BCH/USD | 47.766 | 211.16 | +0.04% | 0.16x |
| 5 | VVV/USD | 44.505 | 26.102 | +0.12% | 0.87x |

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

- Persisted scans: 2216; predictions: 19543; observations: 1341996.
- Matured sampled outcomes across 1/6/24/48h: 48030; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46197752741 · **Generation:** 2216 · **Legacy run:** 46197752741
**Main quote time:** 2026-11-28T22:43:23.894891+00:00 · **Legacy report time:** 2026-11-28T22:44:07.739849+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 428.57 | 92.28 | +0.22% | 1.05x | STRONG 91/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05243 | 86.11 | +1.00% | 1.33x | STRONG 98/100 | HIGH 55/100 | Watch |
| 3 | SENT/USD | 0.02489 | 54.47 | +0.19% | 0.14x | MODERATE 47/100 | VERY_HIGH 82/100 | Watch |
| 4 | VVV/USD | 26.102 | 43.78 | +0.12% | 0.87x | WEAK 42/100 | HIGH 62/100 | Watch |
| 5 | BCH/USD | 211.16 | 39.58 | +0.04% | 0.16x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 428.62 | 93.40 | +0.22% | 1.05x | 16834 | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.05236 | 91.08 | +1.00% | 1.33x | 16515 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
