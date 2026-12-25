# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T03:57:08.034144+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51719776906
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 63ca82713cc3dc02c444de2a965e1ab8154606c0 (atomic ledger/results publication)
**Ledger generation:** 5340 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1339 | 72.782 | 64.111 | +2.37% | +0.45% | 1.64x | 15.0 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 817.03 | 65.801 | 60.474 | +1.10% | -0.11% | 1.59x | 4.4 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03733 | 65.446 | 66.695 | +2.81% | -0.53% | 1.14x | 2.7 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 4 | BAT/USD | 0.06659 | 62.158 | 66.084 | +6.32% | -0.76% | 0.99x | 21.0 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | WEAK 26/100 | EXTREME 85/100 | Do nothing | WATCH |
| 5 | BMT/USD | 0.01654 | 58.459 | 51.279 | +4.09% | +0.24% | 1.60x | 18.1 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2606 | 57.794 | 57.968 | +0.71% | +0.41% | 0.78x | 4.0 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 61.43 | 52.701 | 56.931 | +0.39% | +0.24% | 0.45x | 1.6 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XMR/USD | 388.9 | 50.989 | 51.915 | +1.23% | -0.19% | 1.00x | 23.4 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | XBT/USD | 49326.6 | 49.418 | 57.034 | +0.29% | +0.08% | 0.20x | 0.0 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CC/USD | 0.08375 | 46.980 | 45.608 | +1.52% | -0.53% | 1.40x | 1.2 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 11 | BNB/USD | 465.13 | 37.850 | 37.586 | +0.37% | +0.20% | 0.93x | 1.9 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 12 | CAP/USD | 0.096306 | 30.285 | 36.533 | +0.48% | +0.09% | 0.33x | 3.6 | 2026-12-25T03:57:00.143802+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 66.695 | 0.03733 | -0.53% | 1.14x |
| 2 | BAT/USD | 66.084 | 0.06659 | -0.76% | 0.99x |
| 3 | ENA/USD | 64.111 | 0.1339 | +0.45% | 1.64x |
| 4 | ZEC/USD | 60.474 | 817.03 | -0.11% | 1.59x |
| 5 | NEAR/USD | 57.968 | 2.2606 | +0.41% | 0.78x |
| 6 | XBT/USD | 57.034 | 49326.6 | +0.08% | 0.20x |
| 7 | SOL/USD | 56.931 | 61.43 | +0.24% | 0.45x |
| 8 | XMR/USD | 51.915 | 388.9 | -0.19% | 1.00x |
| 9 | BMT/USD | 51.279 | 0.01654 | +0.24% | 1.60x |
| 10 | CC/USD | 45.608 | 0.08375 | -0.53% | 1.40x |
| 11 | BNB/USD | 37.586 | 465.13 | +0.20% | 0.93x |
| 12 | CAP/USD | 36.533 | 0.096306 | +0.09% | 0.33x |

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

- Persisted scans: 5340; predictions: 51785; observations: 3224830.
- Matured sampled outcomes across 1/6/24/48h: 153938; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51719776906 · **Generation:** 5340 · **Legacy run:** 51719776906
**Main quote time:** 2026-12-25T03:57:08.034144+00:00 · **Legacy report time:** 2026-12-25T03:57:32.035917+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1339 | 72.78 | +0.45% | 1.64x | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD | 817.03 | 65.80 | -0.11% | 1.59x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD | 0.03733 | 65.45 | -0.53% | 1.14x | WEAK 43/100 | HIGH 68/100 | Watch |
| 4 | BAT/USD | 0.06659 | 62.16 | -0.76% | 0.99x | WEAK 26/100 | EXTREME 85/100 | Do nothing |
| 5 | BMT/USD ⭐ | 0.01654 | 58.46 | +0.24% | 1.60x | STRONG 79/100 | HIGH 66/100 | Consider small entry |
| 6 | NEAR/USD | 2.2606 | 57.79 | +0.41% | 0.78x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 61.43 | 52.70 | +0.24% | 0.45x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | XMR/USD | 388.9 | 50.99 | -0.19% | 1.00x | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | XBT/USD | 49326.6 | 49.42 | +0.08% | 0.20x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 10 | CC/USD | 0.08375 | 46.98 | -0.53% | 1.40x | WEAK 43/100 | HIGH 66/100 | Watch |
| 11 | BNB/USD | 465.13 | 37.85 | +0.20% | 0.93x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 12 | CAP/USD | 0.096306 | 30.29 | +0.09% | 0.33x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BMT/USD ⭐ | 0.01654 | 74.15 | +0.24% | 1.60x | 3523 | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 2 | ENA/USD ⭐ | 0.1339 | 69.36 | +0.45% | 1.64x | 7253 | STRONG 85/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ENA/USD, BMT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
