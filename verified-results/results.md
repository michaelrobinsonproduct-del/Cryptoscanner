# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T02:57:35.822943+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50212397264
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ce36808f554e551ac11fec7bf9c2fe716d230eea (atomic ledger/results publication)
**Ledger generation:** 4549 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5606 | 65.219 | 57.369 | +0.47% | -0.12% | 1.85x | 1.8 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 26.404 | 64.811 | 50.284 | +1.22% | -0.09% | 21.53x | 8.0 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 7.49218 | 64.432 | 57.947 | +0.58% | -0.21% | 1.75x | 2.2 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04198 | 61.183 | 51.501 | +3.04% | +0.69% | 1.62x | 14.3 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | DOT/USD | 0.5773 | 58.854 | 48.642 | +1.35% | -0.16% | 2.10x | 1.7 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1168 | 56.243 | 54.317 | +1.13% | +0.60% | 0.89x | 17.1 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2379 | 53.568 | 56.204 | +0.36% | +0.13% | 0.67x | 2.7 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | WLD/USD | 0.227 | 53.058 | 54.736 | +2.58% | -0.04% | 0.85x | 13.2 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | ADA/USD | 0.127715 | 48.821 | 56.471 | +0.60% | -0.22% | 0.35x | 5.4 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | MON/USD | 0.008 | 47.509 | 45.082 | +0.38% | +0.50% | 0.99x | 12.5 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 11 | CAP/USD | 0.092463 | 47.388 | 52.480 | +0.75% | -0.55% | 0.77x | 4.2 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | INJ/USD | 4.76 | 41.201 | 40.975 | +0.42% | +0.19% | 0.93x | 2.1 | 2026-12-18T02:57:27.763880+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 57.947 | 7.49218 | -0.21% | 1.75x |
| 2 | SUI/USD | 57.369 | 0.5606 | -0.12% | 1.85x |
| 3 | ADA/USD | 56.471 | 0.127715 | -0.22% | 0.35x |
| 4 | NEAR/USD | 56.204 | 2.2379 | +0.13% | 0.67x |
| 5 | WLD/USD | 54.736 | 0.227 | -0.04% | 0.85x |
| 6 | ENA/USD | 54.317 | 0.1168 | +0.60% | 0.89x |
| 7 | CAP/USD | 52.480 | 0.092463 | -0.55% | 0.77x |
| 8 | STRK/USD | 51.501 | 0.04198 | +0.69% | 1.62x |
| 9 | VVV/USD | 50.284 | 26.404 | -0.09% | 21.53x |
| 10 | DOT/USD | 48.642 | 0.5773 | -0.16% | 2.10x |
| 11 | MON/USD | 45.082 | 0.008 | +0.50% | 0.99x |
| 12 | INJ/USD | 40.975 | 4.76 | +0.19% | 0.93x |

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

- Persisted scans: 4549; predictions: 44460; observations: 2749350.
- Matured sampled outcomes across 1/6/24/48h: 132467; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50212397264 · **Generation:** 4549 · **Legacy run:** 50212397264
**Main quote time:** 2026-12-18T02:57:35.822943+00:00 · **Legacy report time:** 2026-12-18T02:58:15.554693+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5606 | 65.22 | -0.12% | 1.85x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 26.404 | 64.81 | -0.09% | 21.53x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD | 7.49218 | 64.43 | -0.21% | 1.75x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD ⭐ | 0.04198 | 61.18 | +0.69% | 1.62x | STRONG 81/100 | HIGH 61/100 | Consider small entry |
| 5 | DOT/USD | 0.5773 | 58.85 | -0.16% | 2.10x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 6 | ENA/USD | 0.1168 | 56.24 | +0.60% | 0.89x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 7 | NEAR/USD | 2.2379 | 53.57 | +0.13% | 0.67x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | WLD/USD | 0.227 | 53.06 | -0.04% | 0.85x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | ADA/USD | 0.127715 | 48.82 | -0.22% | 0.35x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | MON/USD | 0.008 | 47.51 | +0.50% | 0.99x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 11 | CAP/USD | 0.092463 | 47.39 | -0.55% | 0.77x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 12 | INJ/USD | 4.76 | 41.20 | +0.19% | 0.93x | WEAK 41/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.04211 | 71.33 | +0.69% | 1.62x | 4667 | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 2 | FET/USD | 0.0912 | 63.76 | +0.22% | 3.34x | 3130 | STRONG 82/100 | HIGH 66/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
