# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T13:11:12.456507+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49113064901
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b223f6c4b4ca7315305a3f08771d3287c484d22c (atomic ledger/results publication)
**Ledger generation:** 4007 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 3.919 | 75.453 | 61.408 | +3.50% | -0.19% | 4.87x | 5.9 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.782 | 74.412 | 59.277 | +0.62% | +0.03% | 4.35x | 0.1 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.14 | 72.741 | 75.206 | +3.12% | +0.18% | 0.66x | 3.3 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 4.7685 | 72.739 | 72.231 | +11.72% | +0.76% | 0.67x | 11.8 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.87231 | 70.641 | 66.739 | +5.60% | +0.59% | 1.09x | 35.1 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.5169 | 66.298 | 65.183 | +1.77% | +0.24% | 0.99x | 4.4 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1472.08 | 62.826 | 61.964 | +1.00% | +0.12% | 1.03x | 0.1 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 57.39 | 56.028 | 56.935 | +0.53% | -0.02% | 0.92x | 3.5 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | XLM/USD | 0.124494 | 47.688 | 49.215 | +1.29% | +0.20% | 0.75x | 3.9 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LINK/USD | 7.20269 | 46.618 | 48.925 | +1.07% | +0.00% | 0.77x | 2.7 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TRX/USD | 0.275048 | 45.836 | 41.464 | +0.85% | -0.04% | 1.46x | 0.0 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XMR/USD | 345.41 | 43.875 | 41.683 | +0.26% | -0.08% | 1.26x | 21.7 | 2026-12-13T13:11:05.988148+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 75.206 | 61.14 | +0.18% | 0.66x |
| 2 | PIEVERSE/USD | 72.231 | 4.7685 | +0.76% | 0.67x |
| 3 | DGAI/USD | 66.739 | 0.87231 | +0.59% | 1.09x |
| 4 | NEAR/USD | 65.183 | 2.5169 | +0.24% | 0.99x |
| 5 | ETH/USD | 61.964 | 1472.08 | +0.12% | 1.03x |
| 6 | UNI/USD | 61.408 | 3.919 | -0.19% | 4.87x |
| 7 | XRP/USD | 59.277 | 0.782 | +0.03% | 4.35x |
| 8 | SOL/USD | 56.935 | 57.39 | -0.02% | 0.92x |
| 9 | XLM/USD | 49.215 | 0.124494 | +0.20% | 0.75x |
| 10 | LINK/USD | 48.925 | 7.20269 | +0.00% | 0.77x |
| 11 | XMR/USD | 41.683 | 345.41 | -0.08% | 1.26x |
| 12 | TRX/USD | 41.464 | 0.275048 | -0.04% | 1.46x |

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

- Persisted scans: 4007; predictions: 38312; observations: 2424570.
- Matured sampled outcomes across 1/6/24/48h: 112387; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 950 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49113064901 · **Generation:** 4007 · **Legacy run:** 49113064901
**Main quote time:** 2026-12-13T13:11:12.456507+00:00 · **Legacy report time:** 2026-12-13T13:12:04.494523+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 3.919 | 75.45 | -0.19% | 4.87x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD | 0.782 | 74.41 | +0.03% | 4.35x | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | HYPE/USD | 61.14 | 72.74 | +0.18% | 0.66x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 4 | PIEVERSE/USD | 4.7685 | 72.74 | +0.76% | 0.67x | MODERATE 61/100 | VERY_HIGH 81/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.87231 | 70.64 | +0.59% | 1.09x | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |
| 6 | NEAR/USD | 2.5169 | 66.30 | +0.24% | 0.99x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD ⭐ | 1472.08 | 62.83 | +0.12% | 1.03x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 57.39 | 56.03 | -0.02% | 0.92x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | XLM/USD | 0.124494 | 47.69 | +0.20% | 0.75x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 10 | LINK/USD | 7.20269 | 46.62 | +0.00% | 0.77x | WEAK 43/100 | HIGH 62/100 | Watch |
| 11 | TRX/USD | 0.275048 | 45.84 | -0.04% | 1.46x | WEAK 43/100 | HIGH 66/100 | Watch |
| 12 | XMR/USD | 345.41 | 43.88 | -0.08% | 1.26x | WEAK 22/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.87226 | 81.21 | +0.59% | 1.09x | 36948 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 2 | STRK/USD | 0.03861 | 69.58 | +1.13% | 1.35x | 3182 | STRONG 70/100 | VERY_HIGH 72/100 | Watch |
| 3 | ETH/USD ⭐ | 1472.32 | 64.52 | +0.12% | 1.03x | 28259 | MODERATE 67/100 | HIGH 62/100 | Watch |

**Same-run overlap:** DGAI/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
