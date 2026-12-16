# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T01:33:54.080342+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49693191216
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 60a30e3903aadfb3b63ca6e586617874fb639419 (atomic ledger/results publication)
**Ledger generation:** 4319 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.355 | 76.538 | 60.083 | +1.03% | +0.29% | 2.92x | 4.2 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.5332 | 68.680 | 59.220 | +0.74% | +0.51% | 1.69x | 1.9 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LINK/USD | 6.96419 | 62.036 | 56.850 | +0.60% | +0.32% | 1.36x | 2.7 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | IMX/USD | 0.07282 | 59.901 | 57.705 | +7.33% | -1.47% | 1.95x | 37.0 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | WEAK 35/100 | EXTREME 89/100 | Do nothing | WATCH |
| 5 | SOL/USD | 55.11 | 59.041 | 56.888 | +0.53% | +0.18% | 1.12x | 3.6 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XBT/USD | 44569.1 | 58.271 | 60.217 | +0.75% | +0.23% | 0.69x | 0.0 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1388.39 | 57.508 | 59.613 | +0.67% | +0.17% | 0.70x | 0.1 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TAO/USD | 145.5165 | 57.403 | 57.530 | +0.77% | +0.13% | 0.92x | 5.7 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LTC/USD | 40.8 | 57.265 | 55.825 | +0.47% | +0.42% | 0.93x | 4.9 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ZEC/USD | 621.12 | 55.845 | 58.063 | +0.67% | +0.30% | 0.63x | 3.2 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XMR/USD | 351.5 | 50.079 | 54.541 | +0.63% | +0.89% | 0.11x | 9.7 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.044394 | 47.065 | 49.706 | +0.71% | +0.05% | 0.71x | 0.1 | 2026-12-16T01:33:48.076219+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 60.217 | 44569.1 | +0.23% | 0.69x |
| 2 | NEAR/USD | 60.083 | 2.355 | +0.29% | 2.92x |
| 3 | ETH/USD | 59.613 | 1388.39 | +0.17% | 0.70x |
| 4 | SUI/USD | 59.220 | 0.5332 | +0.51% | 1.69x |
| 5 | ZEC/USD | 58.063 | 621.12 | +0.30% | 0.63x |
| 6 | IMX/USD | 57.705 | 0.07282 | -1.47% | 1.95x |
| 7 | TAO/USD | 57.530 | 145.5165 | +0.13% | 0.92x |
| 8 | SOL/USD | 56.888 | 55.11 | +0.18% | 1.12x |
| 9 | LINK/USD | 56.850 | 6.96419 | +0.32% | 1.36x |
| 10 | LTC/USD | 55.825 | 40.8 | +0.42% | 0.93x |
| 11 | XMR/USD | 54.541 | 351.5 | +0.89% | 0.11x |
| 12 | XDG/USD | 49.706 | 0.044394 | +0.05% | 0.71x |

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

- Persisted scans: 4319; predictions: 41722; observations: 2611551.
- Matured sampled outcomes across 1/6/24/48h: 123173; gap abstentions: 38767. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49693191216 · **Generation:** 4319 · **Legacy run:** 49693191216
**Main quote time:** 2026-12-16T01:33:54.080342+00:00 · **Legacy report time:** 2026-12-16T01:34:18.879082+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.355 | 76.54 | +0.29% | 2.92x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5332 | 68.68 | +0.51% | 1.69x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 3 | LINK/USD ⭐ | 6.96419 | 62.04 | +0.32% | 1.36x | STRONG 86/100 | HIGH 55/100 | Watch |
| 4 | IMX/USD | 0.07282 | 59.90 | -1.47% | 1.95x | WEAK 35/100 | EXTREME 89/100 | Do nothing |
| 5 | SOL/USD ⭐ | 55.11 | 59.04 | +0.18% | 1.12x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 6 | XBT/USD | 44569.1 | 58.27 | +0.23% | 0.69x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1388.39 | 57.51 | +0.17% | 0.70x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | TAO/USD | 145.5165 | 57.40 | +0.13% | 0.92x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 9 | LTC/USD | 40.8 | 57.27 | +0.42% | 0.93x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 10 | ZEC/USD | 621.12 | 55.84 | +0.30% | 0.63x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 11 | XMR/USD | 351.5 | 50.08 | +0.89% | 0.11x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.044394 | 47.07 | +0.05% | 0.71x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.5331 | 61.16 | +0.51% | 1.69x | 7190 | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.3536 | 61.12 | +0.29% | 2.92x | 21894 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | DRV/USD | 0.31613 | 59.34 | +1.76% | 2.45x | 1948 | STRONG 85/100 | HIGH 60/100 | Watch |
| 4 | XRP/USD | 0.74127 | 56.50 | +0.47% | 1.76x | 32217 | STRONG 73/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 55.07 | 54.89 | +0.18% | 1.12x | 31765 | MODERATE 62/100 | HIGH 62/100 | Watch |
| 6 | LINK/USD ⭐ | 6.96419 | 49.55 | +0.32% | 1.36x | 7744 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, SUI/USD, LINK/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
