# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T02:26:08.466471+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49958304485
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3fe924596c4a6289ad4efe8d1a232e00fd6d1b8b (atomic ledger/results publication)
**Ledger generation:** 4448 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 356.25 | 89.754 | 73.477 | +3.68% | +0.47% | 2.39x | 9.6 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 66.48 | 89.670 | 85.131 | +4.63% | +0.21% | 1.35x | 4.5 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XLM/USD | 0.114309 | 75.416 | 59.605 | +0.78% | +0.16% | 2.58x | 1.7 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | TAO/USD | 153.8213 | 66.240 | 64.850 | +1.72% | -0.84% | 1.56x | 4.4 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1390.99 | 64.834 | 71.542 | +2.37% | -0.08% | 0.37x | 0.1 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.746e-06 | 62.395 | 68.793 | +3.11% | -0.50% | 0.61x | 5.3 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | SOL/USD | 55.2 | 61.788 | 67.668 | +1.94% | -0.02% | 0.42x | 1.8 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 44829.3 | 60.931 | 68.492 | +1.93% | -0.16% | 0.33x | 0.0 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.03377 | 59.836 | 69.756 | +3.88% | -0.47% | 0.24x | 8.9 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XRP/USD | 0.74002 | 56.383 | 61.694 | +0.99% | -0.07% | 0.50x | 0.5 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5335 | 53.493 | 59.542 | +1.25% | -0.36% | 0.57x | 1.9 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3662.8 | 51.870 | 36.693 | +0.56% | +0.04% | 2.65x | 0.5 | 2026-12-17T02:25:59.465535+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 85.131 | 66.48 | +0.21% | 1.35x |
| 2 | XMR/USD | 73.477 | 356.25 | +0.47% | 2.39x |
| 3 | ETH/USD | 71.542 | 1390.99 | -0.08% | 0.37x |
| 4 | NIGHT/USD | 69.756 | 0.03377 | -0.47% | 0.24x |
| 5 | PEPE/USD | 68.793 | 3.746e-06 | -0.50% | 0.61x |
| 6 | XBT/USD | 68.492 | 44829.3 | -0.16% | 0.33x |
| 7 | SOL/USD | 67.668 | 55.2 | -0.02% | 0.42x |
| 8 | TAO/USD | 64.850 | 153.8213 | -0.84% | 1.56x |
| 9 | XRP/USD | 61.694 | 0.74002 | -0.07% | 0.50x |
| 10 | XLM/USD | 59.605 | 0.114309 | +0.16% | 2.58x |
| 11 | SUI/USD | 59.542 | 0.5335 | -0.36% | 0.57x |
| 12 | XAUT/USD | 36.693 | 3662.8 | +0.04% | 2.65x |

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

- Persisted scans: 4448; predictions: 43248; observations: 2688901.
- Matured sampled outcomes across 1/6/24/48h: 127348; gap abstentions: 40576. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49958304485 · **Generation:** 4448 · **Legacy run:** 49958304485
**Main quote time:** 2026-12-17T02:26:08.466471+00:00 · **Legacy report time:** 2026-12-17T02:26:45.745993+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 356.25 | 89.75 | +0.47% | 2.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 66.48 | 89.67 | +0.21% | 1.35x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XLM/USD | 0.114309 | 75.42 | +0.16% | 2.58x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD | 153.8213 | 66.24 | -0.84% | 1.56x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1390.99 | 64.83 | -0.08% | 0.37x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 6 | PEPE/USD | 3.746e-06 | 62.40 | -0.50% | 0.61x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 7 | SOL/USD | 55.2 | 61.79 | -0.02% | 0.42x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 44829.3 | 60.93 | -0.16% | 0.33x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | NIGHT/USD | 0.03377 | 59.84 | -0.47% | 0.24x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | XRP/USD | 0.74002 | 56.38 | -0.07% | 0.50x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.5335 | 53.49 | -0.36% | 0.57x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XAUT/USD | 3662.8 | 51.87 | +0.04% | 2.65x | STRONG 71/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 66.39 | 99.02 | +0.21% | 1.35x | 16487 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XMR/USD ⭐ | 355.68 | 86.16 | +0.47% | 2.39x | 10133 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | RIVER/USD | 0.92 | 77.94 | +0.79% | 2.87x | 2245 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 4 | DOT/USD | 0.544 | 69.69 | +0.22% | 2.83x | 12726 | STRONG 90/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XMR/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
