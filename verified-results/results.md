# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T00:51:37.318489+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49047285206
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c1a25c0820f98f9d1823a395ead08d21239495a2 (atomic ledger/results publication)
**Ledger generation:** 3953 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.504 | 74.776 | 56.782 | +1.25% | +0.60% | 6.32x | 3.6 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1462.89 | 72.574 | 57.550 | +0.37% | +0.00% | 3.84x | 0.1 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LINK/USD | 7.17598 | 64.954 | 49.005 | +0.69% | +0.19% | 8.83x | 3.9 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | QNT/USD | 123.56 | 64.669 | 49.071 | +0.26% | +0.15% | 2.49x | 1.6 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 148.7609 | 61.990 | 47.126 | +0.67% | -0.03% | 2.60x | 3.7 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.78078 | 60.678 | 57.794 | +0.46% | -0.07% | 1.33x | 0.9 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.569e-06 | 57.711 | 40.601 | +0.96% | +0.42% | 2.75x | 2.8 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 8 | XMR/USD | 348.58 | 57.510 | 63.106 | +1.18% | -0.12% | 0.50x | 0.3 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LTC/USD | 40.27 | 56.786 | 60.071 | +1.08% | +0.20% | 0.57x | 5.0 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.003241 | 55.499 | 39.107 | +1.31% | +0.28% | 4.15x | 3.1 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0477652 | 55.017 | 40.149 | +0.43% | -0.03% | 4.99x | 0.7 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SOL/USD | 57.35 | 53.576 | 57.316 | +0.46% | +0.02% | 0.62x | 1.7 | 2026-12-13T00:51:29.657738+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 63.106 | 348.58 | -0.12% | 0.50x |
| 2 | LTC/USD | 60.071 | 40.27 | +0.20% | 0.57x |
| 3 | XRP/USD | 57.794 | 0.78078 | -0.07% | 1.33x |
| 4 | ETH/USD | 57.550 | 1462.89 | +0.00% | 3.84x |
| 5 | SOL/USD | 57.316 | 57.35 | +0.02% | 0.62x |
| 6 | NEAR/USD | 56.782 | 2.504 | +0.60% | 6.32x |
| 7 | QNT/USD | 49.071 | 123.56 | +0.15% | 2.49x |
| 8 | LINK/USD | 49.005 | 7.17598 | +0.19% | 8.83x |
| 9 | TAO/USD | 47.126 | 148.7609 | -0.03% | 2.60x |
| 10 | PEPE/USD | 40.601 | 3.569e-06 | +0.42% | 2.75x |
| 11 | XDG/USD | 40.149 | 0.0477652 | -0.03% | 4.99x |
| 12 | PENGU/USD | 39.107 | 0.003241 | +0.28% | 4.15x |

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

- Persisted scans: 3953; predictions: 37664; observations: 2392062.
- Matured sampled outcomes across 1/6/24/48h: 109833; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 884 (sampled only; not a success-rate estimate).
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

**Writer:** 49047285206 · **Generation:** 3953 · **Legacy run:** 49047285206
**Main quote time:** 2026-12-13T00:51:37.318489+00:00 · **Legacy report time:** 2026-12-13T00:52:14.209140+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.504 | 74.78 | +0.60% | 6.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD | 1462.89 | 72.57 | +0.00% | 3.84x | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD ⭐ | 7.17598 | 64.95 | +0.19% | 8.83x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | QNT/USD | 123.56 | 64.67 | +0.15% | 2.49x | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD | 148.7609 | 61.99 | -0.03% | 2.60x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.78078 | 60.68 | -0.07% | 1.33x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 7 | PEPE/USD | 3.569e-06 | 57.71 | +0.42% | 2.75x | STRONG 84/100 | HIGH 60/100 | Watch |
| 8 | XMR/USD | 348.58 | 57.51 | -0.12% | 0.50x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LTC/USD | 40.27 | 56.79 | +0.20% | 0.57x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | PENGU/USD | 0.003241 | 55.50 | +0.28% | 4.15x | STRONG 83/100 | HIGH 67/100 | Watch |
| 11 | XDG/USD | 0.0477652 | 55.02 | -0.03% | 4.99x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | SOL/USD | 57.35 | 53.58 | +0.02% | 0.62x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5061 | 66.70 | +0.60% | 6.32x | 7520 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD | 3.8267 | 61.17 | +0.39% | 3.11x | 5611 | STRONG 86/100 | HIGH 60/100 | Watch |
| 3 | LINK/USD ⭐ | 7.17598 | 56.88 | +0.19% | 8.83x | 5062 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NEAR/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
