# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T13:03:31.955558+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46886732198
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 2fa4ec7bb75c1704489d2477e34b1a1763a05348 (atomic ledger/results publication)
**Ledger generation:** 2731 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 59803.9 | 61.621 | 56.959 | +0.28% | -0.00% | 1.47x | 0.0 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 2 | QNT/USD | 149.14 | 59.720 | 64.418 | +4.00% | -0.39% | 0.73x | 4.7 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SENT/USD | 0.026833 | 58.172 | 59.902 | +4.63% | -0.46% | 1.06x | 7.5 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 4 | ETH/USD | 1677.96 | 55.491 | 61.841 | +0.98% | -0.05% | 0.39x | 0.1 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | CC/USD | 0.07777 | 55.369 | 58.313 | +3.68% | +0.35% | 0.53x | 5.1 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | RARE/USD | 0.01124 | 54.482 | 58.811 | +8.29% | -0.98% | 1.06x | 35.7 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | WEAK 22/100 | EXTREME 92/100 | Do nothing | WATCH |
| 7 | XAUT/USD | 3623.8 | 54.103 | 38.896 | +0.96% | +0.04% | 9.96x | 1.9 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6721 | 52.377 | 56.307 | +0.72% | -0.07% | 0.64x | 3.0 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PIEVERSE/USD | 2.9683 | 52.112 | 56.114 | +4.58% | +0.32% | 0.44x | 34.0 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0590542 | 49.115 | 55.244 | +0.64% | +0.01% | 0.38x | 0.4 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LINK/USD | 8.95119 | 47.922 | 55.373 | +0.51% | -0.10% | 0.30x | 2.7 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | MON/USD | 0.00888 | 43.554 | 52.997 | +3.02% | -1.53% | 0.82x | 22.6 | 2026-12-02T13:03:25.042703+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 84/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 64.418 | 149.14 | -0.39% | 0.73x |
| 2 | ETH/USD | 61.841 | 1677.96 | -0.05% | 0.39x |
| 3 | SENT/USD | 59.902 | 0.026833 | -0.46% | 1.06x |
| 4 | RARE/USD | 58.811 | 0.01124 | -0.98% | 1.06x |
| 5 | CC/USD | 58.313 | 0.07777 | +0.35% | 0.53x |
| 6 | XBT/USD | 56.959 | 59803.9 | -0.00% | 1.47x |
| 7 | SUI/USD | 56.307 | 0.6721 | -0.07% | 0.64x |
| 8 | PIEVERSE/USD | 56.114 | 2.9683 | +0.32% | 0.44x |
| 9 | LINK/USD | 55.373 | 8.95119 | -0.10% | 0.30x |
| 10 | XDG/USD | 55.244 | 0.0590542 | +0.01% | 0.38x |
| 11 | MON/USD | 52.997 | 0.00888 | -1.53% | 0.82x |
| 12 | XAUT/USD | 38.896 | 3623.8 | +0.04% | 9.96x |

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

- Persisted scans: 2731; predictions: 24838; observations: 1655977.
- Matured sampled outcomes across 1/6/24/48h: 67995; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 312 (sampled only; not a success-rate estimate).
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

**Writer:** 46886732198 · **Generation:** 2731 · **Legacy run:** 46886732198
**Main quote time:** 2026-12-02T13:03:31.955558+00:00 · **Legacy report time:** 2026-12-02T13:04:36.780849+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 59803.9 | 61.62 | -0.00% | 1.47x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 2 | QNT/USD | 149.14 | 59.72 | -0.39% | 0.73x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 3 | SENT/USD | 0.026833 | 58.17 | -0.46% | 1.06x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 4 | ETH/USD | 1677.96 | 55.49 | -0.05% | 0.39x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | CC/USD | 0.07777 | 55.37 | +0.35% | 0.53x | MODERATE 58/100 | VERY_HIGH 75/100 | Watch |
| 6 | RARE/USD | 0.01124 | 54.48 | -0.98% | 1.06x | WEAK 22/100 | EXTREME 92/100 | Do nothing |
| 7 | XAUT/USD | 3623.8 | 54.10 | +0.04% | 9.96x | STRONG 72/100 | HIGH 60/100 | Watch |
| 8 | SUI/USD | 0.6721 | 52.38 | -0.07% | 0.64x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PIEVERSE/USD | 2.9683 | 52.11 | +0.32% | 0.44x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |
| 10 | XDG/USD | 0.0590542 | 49.12 | +0.01% | 0.38x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 11 | LINK/USD | 8.95119 | 47.92 | -0.10% | 0.30x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | MON/USD | 0.00888 | 43.55 | -1.53% | 0.82x | WEAK 17/100 | VERY_HIGH 84/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
