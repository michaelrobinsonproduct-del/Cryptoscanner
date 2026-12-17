# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T19:50:33.186768+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50141685307
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** dd8f57d1c90556b22ee20eebe22b41385d939950 (atomic ledger/results publication)
**Ledger generation:** 4520 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.121284 | 113.464 | 97.849 | +6.93% | +0.12% | 4.38x | 3.7 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LINK/USD | 7.6329 | 110.364 | 98.801 | +9.73% | +0.16% | 2.08x | 2.4 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1489.08 | 105.862 | 99.966 | +9.59% | +0.26% | 1.46x | 0.1 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5759 | 103.784 | 99.132 | +9.30% | -0.10% | 1.52x | 1.7 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SOL/USD | 57.69 | 103.411 | 99.133 | +6.54% | -0.05% | 1.45x | 1.7 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.7801 | 101.441 | 99.936 | +6.46% | -0.08% | 1.19x | 0.1 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ADA/USD | 0.130042 | 94.366 | 97.692 | +7.96% | +0.13% | 0.60x | 4.6 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TAO/USD | 164.0699 | 92.541 | 96.699 | +8.50% | +0.24% | 0.46x | 6.6 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XMR/USD | 362.68 | 91.276 | 92.374 | +5.56% | +0.55% | 0.61x | 3.0 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ALGO/USD | 0.10439 | 91.074 | 95.687 | +8.05% | -0.11% | 0.59x | 8.6 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XBT/USD | 45870.9 | 87.352 | 85.070 | +4.30% | -0.15% | 1.30x | 0.0 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.894e-06 | 86.692 | 94.666 | +7.18% | -0.33% | 0.37x | 5.1 | 2026-12-17T19:50:24.820193+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1489.08 | +0.26% | 1.46x |
| 2 | XRP/USD | 99.936 | 0.7801 | -0.08% | 1.19x |
| 3 | SOL/USD | 99.133 | 57.69 | -0.05% | 1.45x |
| 4 | SUI/USD | 99.132 | 0.5759 | -0.10% | 1.52x |
| 5 | LINK/USD | 98.801 | 7.6329 | +0.16% | 2.08x |
| 6 | XLM/USD | 97.849 | 0.121284 | +0.12% | 4.38x |
| 7 | ADA/USD | 97.692 | 0.130042 | +0.13% | 0.60x |
| 8 | TAO/USD | 96.699 | 164.0699 | +0.24% | 0.46x |
| 9 | ALGO/USD | 95.687 | 0.10439 | -0.11% | 0.59x |
| 10 | PEPE/USD | 94.666 | 3.894e-06 | -0.33% | 0.37x |
| 11 | XMR/USD | 92.374 | 362.68 | +0.55% | 0.61x |
| 12 | XBT/USD | 85.070 | 45870.9 | -0.15% | 1.30x |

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

- Persisted scans: 4520; predictions: 44112; observations: 2731979.
- Matured sampled outcomes across 1/6/24/48h: 130926; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 984 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50141685307 · **Generation:** 4520 · **Legacy run:** 50141685307
**Main quote time:** 2026-12-17T19:50:33.186768+00:00 · **Legacy report time:** 2026-12-17T19:50:59.982039+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.121284 | 113.46 | +0.12% | 4.38x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 7.6329 | 110.36 | +0.16% | 2.08x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1489.08 | 105.86 | +0.26% | 1.46x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD | 0.5759 | 103.78 | -0.10% | 1.52x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | SOL/USD | 57.69 | 103.41 | -0.05% | 1.45x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.7801 | 101.44 | -0.08% | 1.19x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 7 | ADA/USD | 0.130042 | 94.37 | +0.13% | 0.60x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 8 | TAO/USD | 164.0699 | 92.54 | +0.24% | 0.46x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 9 | XMR/USD | 362.68 | 91.28 | +0.55% | 0.61x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 10 | ALGO/USD | 0.10439 | 91.07 | -0.11% | 0.59x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 11 | XBT/USD | 45870.9 | 87.35 | -0.15% | 1.30x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 12 | PEPE/USD | 3.894e-06 | 86.69 | -0.33% | 0.37x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1488.26 | 100.00 | +0.26% | 1.46x | 52745 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | XLM/USD ⭐ | 0.121284 | 100.00 | +0.12% | 4.38x | 8932 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD ⭐ | 7.63402 | 99.31 | +0.16% | 2.08x | 9272 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | LTC/USD | 41.64 | 96.83 | +0.17% | 7.85x | 18178 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XLM/USD, LINK/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
