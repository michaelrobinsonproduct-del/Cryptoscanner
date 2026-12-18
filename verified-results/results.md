# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T07:41:27.298926+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50249241558
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9fd658bf949b4c7a4068034784d1a3ad7e0a5bf3 (atomic ledger/results publication)
**Ledger generation:** 4569 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00855 | 87.159 | 90.005 | +7.28% | -0.47% | 0.95x | 11.8 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.2717 | 78.770 | 66.393 | +1.88% | -0.04% | 2.26x | 3.5 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0459993 | 68.876 | 58.314 | +0.82% | -0.00% | 2.06x | 0.6 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LINK/USD | 7.62791 | 62.509 | 68.274 | +2.40% | +0.26% | 0.30x | 7.0 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10418 | 61.465 | 64.735 | +2.08% | +1.12% | 0.11x | 9.6 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XMR/USD | 362.35 | 55.242 | 57.666 | +1.29% | +0.68% | 0.42x | 12.7 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | HYPE/USD | 63.49 | 53.499 | 65.187 | +1.57% | -0.61% | 0.14x | 1.6 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ADA/USD | 0.127596 | 48.993 | 51.551 | +0.50% | +0.00% | 0.74x | 5.2 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | QNT/USD | 117.61 | 46.458 | 52.497 | +1.93% | -0.03% | 0.41x | 5.1 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PEPE/USD | 3.78e-06 | 45.986 | 50.255 | +0.80% | +0.40% | 0.37x | 5.3 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AUD/USD | 0.64649 | 45.192 | 41.437 | +0.29% | -0.05% | 1.40x | 0.8 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 12 | CC/USD | 0.07412 | 43.112 | 45.703 | +1.27% | +0.04% | 0.72x | 5.4 | 2026-12-18T07:41:18.150671+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 90.005 | 0.00855 | -0.47% | 0.95x |
| 2 | LINK/USD | 68.274 | 7.62791 | +0.26% | 0.30x |
| 3 | NEAR/USD | 66.393 | 2.2717 | -0.04% | 2.26x |
| 4 | HYPE/USD | 65.187 | 63.49 | -0.61% | 0.14x |
| 5 | ALGO/USD | 64.735 | 0.10418 | +1.12% | 0.11x |
| 6 | XDG/USD | 58.314 | 0.0459993 | -0.00% | 2.06x |
| 7 | XMR/USD | 57.666 | 362.35 | +0.68% | 0.42x |
| 8 | QNT/USD | 52.497 | 117.61 | -0.03% | 0.41x |
| 9 | ADA/USD | 51.551 | 0.127596 | +0.00% | 0.74x |
| 10 | PEPE/USD | 50.255 | 3.78e-06 | +0.40% | 0.37x |
| 11 | CC/USD | 45.703 | 0.07412 | +0.04% | 0.72x |
| 12 | AUD/USD | 41.437 | 0.64649 | -0.05% | 1.40x |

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

- Persisted scans: 4569; predictions: 44697; observations: 2761330.
- Matured sampled outcomes across 1/6/24/48h: 133496; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50249241558 · **Generation:** 4569 · **Legacy run:** 50249241558
**Main quote time:** 2026-12-18T07:41:27.298926+00:00 · **Legacy report time:** 2026-12-18T07:42:01.776242+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00855 | 87.16 | -0.47% | 0.95x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 2 | NEAR/USD | 2.2717 | 78.77 | -0.04% | 2.26x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | XDG/USD | 0.0459993 | 68.88 | -0.00% | 2.06x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | LINK/USD | 7.62791 | 62.51 | +0.26% | 0.30x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD | 0.10418 | 61.46 | +1.12% | 0.11x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 6 | XMR/USD | 362.35 | 55.24 | +0.68% | 0.42x | MODERATE 53/100 | VERY_HIGH 76/100 | Watch |
| 7 | HYPE/USD | 63.49 | 53.50 | -0.61% | 0.14x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ADA/USD | 0.127596 | 48.99 | +0.00% | 0.74x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 9 | QNT/USD | 117.61 | 46.46 | -0.03% | 0.41x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PEPE/USD | 3.78e-06 | 45.99 | +0.40% | 0.37x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | AUD/USD | 0.64649 | 45.19 | -0.05% | 1.40x | WEAK 43/100 | HIGH 61/100 | Watch |
| 12 | CC/USD | 0.07412 | 43.11 | +0.04% | 0.72x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |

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
