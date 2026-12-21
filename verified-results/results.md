# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T22:17:17.919946+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50912034963
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c2fa8c049c2865c7a6a166dcc335486bf92a8b1b (atomic ledger/results publication)
**Ledger generation:** 4932 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00859 | 78.956 | 70.156 | +7.11% | +0.35% | 1.71x | 11.6 | 2026-12-21T22:17:14.730026+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | CC/USD | 0.07849 | 59.468 | 53.647 | +3.13% | +0.84% | 1.16x | 3.8 | 2026-12-21T22:17:14.730026+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 3 | AUD/USD | 0.64898 | 46.642 | 42.668 | +0.40% | -0.01% | 1.40x | 3.5 | 2026-12-21T22:17:14.730026+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CAP/USD | 0.093084 | 32.964 | 41.145 | +1.47% | +0.08% | 0.14x | 0.1 | 2026-12-21T22:17:14.730026+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 3.8558 | 31.129 | 38.641 | +2.34% | +0.15% | 0.18x | 22.1 | 2026-12-21T22:17:14.730026+00:00 | Not calibrated | WEAK 26/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.156 | 0.00859 | +0.35% | 1.71x |
| 2 | CC/USD | 53.647 | 0.07849 | +0.84% | 1.16x |
| 3 | AUD/USD | 42.668 | 0.64898 | -0.01% | 1.40x |
| 4 | CAP/USD | 41.145 | 0.093084 | +0.08% | 0.14x |
| 5 | PIEVERSE/USD | 38.641 | 3.8558 | +0.15% | 0.18x |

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

- Persisted scans: 4932; predictions: 48095; observations: 2980044.
- Matured sampled outcomes across 1/6/24/48h: 141518; gap abstentions: 48311. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50912034963 · **Generation:** 4932 · **Legacy run:** 50912034963
**Main quote time:** 2026-12-21T22:17:17.919946+00:00 · **Legacy report time:** 2026-12-21T22:17:51.986293+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00859 | 78.96 | +0.35% | 1.71x | STRONG 89/100 | VERY_HIGH 73/100 | Watch |
| 2 | CC/USD ⭐ | 0.07849 | 59.47 | +0.84% | 1.16x | STRONG 75/100 | HIGH 67/100 | Watch |
| 3 | AUD/USD | 0.64898 | 46.64 | -0.01% | 1.40x | WEAK 43/100 | HIGH 61/100 | Watch |
| 4 | CAP/USD | 0.093084 | 32.96 | +0.08% | 0.14x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |
| 5 | PIEVERSE/USD | 3.8558 | 31.13 | +0.15% | 0.18x | WEAK 26/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07849 | 74.79 | +0.84% | 1.16x | 3408 | STRONG 82/100 | HIGH 67/100 | Watch |
| 2 | FUN/USD ⭐ | 0.00859 | 74.45 | +0.35% | 1.71x | 3360 | STRONG 87/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** FUN/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
