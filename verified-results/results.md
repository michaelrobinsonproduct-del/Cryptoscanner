# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T22:27:06.470169+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49408208567
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b79b0ae52670be18882de2ecf4cd56a80fbb1978 (atomic ledger/results publication)
**Ledger generation:** 4167 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04159 | 81.309 | 74.658 | +8.28% | +2.19% | 0.57x | 26.4 | 2026-12-14T22:27:00.650929+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | FIGHT/USD | 0.04125 | 74.374 | 69.244 | +9.07% | +2.28% | 0.37x | 19.5 | 2026-12-14T22:27:00.650929+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 3 | CAP/USD | 0.129515 | 60.864 | 42.350 | +1.14% | +0.70% | 3.66x | 6.0 | 2026-12-14T22:27:00.650929+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.07082 | 37.508 | 38.727 | +0.98% | +0.00% | 0.88x | 7.1 | 2026-12-14T22:27:00.650929+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 5 | TRX/USD | 0.277945 | 33.265 | 41.993 | +0.63% | -0.00% | 0.13x | 0.3 | 2026-12-14T22:27:00.650929+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 74.658 | 0.04159 | +2.19% | 0.57x |
| 2 | FIGHT/USD | 69.244 | 0.04125 | +2.28% | 0.37x |
| 3 | CAP/USD | 42.350 | 0.129515 | +0.70% | 3.66x |
| 4 | TRX/USD | 41.993 | 0.277945 | -0.00% | 0.13x |
| 5 | CC/USD | 38.727 | 0.07082 | +0.00% | 0.88x |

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

- Persisted scans: 4167; predictions: 40081; observations: 2520880.
- Matured sampled outcomes across 1/6/24/48h: 119378; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49408208567 · **Generation:** 4167 · **Legacy run:** 49408208567
**Main quote time:** 2026-12-14T22:27:06.470169+00:00 · **Legacy report time:** 2026-12-14T22:27:27.169310+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04159 | 81.31 | +2.19% | 0.57x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 2 | FIGHT/USD | 0.04125 | 74.37 | +2.28% | 0.37x | MODERATE 62/100 | VERY_HIGH 81/100 | Watch |
| 3 | CAP/USD ⭐ | 0.129515 | 60.86 | +0.70% | 3.66x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | CC/USD | 0.07082 | 37.51 | +0.00% | 0.88x | WEAK 39/100 | HIGH 67/100 | Watch |
| 5 | TRX/USD | 0.277945 | 33.26 | -0.00% | 0.13x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.129469 | 55.00 | +0.70% | 3.66x | 9885 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
