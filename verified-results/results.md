# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T22:08:33.686766+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50167744106
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8582e78b3e0410bf6eb31f01d741aed778a1a90e (atomic ledger/results publication)
**Ledger generation:** 4529 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ADA/USD | 0.129806 | 111.563 | 96.955 | +7.77% | -0.08% | 2.52x | 6.1 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XLM/USD | 0.12109 | 109.577 | 97.894 | +6.76% | -0.04% | 2.19x | 4.2 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 7.64578 | 107.573 | 98.161 | +9.92% | +0.09% | 1.90x | 3.7 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1486.47 | 100.326 | 99.966 | +9.39% | -0.22% | 1.14x | 0.1 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TAO/USD | 163.3265 | 98.104 | 97.938 | +8.01% | -0.20% | 1.11x | 4.1 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | MODERATE 59/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 57.69 | 94.400 | 99.133 | +6.54% | -0.12% | 0.59x | 1.7 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | AVAX/USD | 6.013 | 93.797 | 79.128 | +5.81% | -0.07% | 19.20x | 3.3 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.868e-06 | 92.745 | 93.782 | +6.47% | +0.08% | 0.86x | 5.2 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5751 | 89.723 | 99.131 | +9.15% | -0.38% | 0.25x | 1.7 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XMR/USD | 367.2 | 89.051 | 98.774 | +6.87% | -0.82% | 0.44x | 2.5 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.77688 | 88.672 | 97.114 | +6.03% | -0.26% | 0.28x | 0.1 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ALGO/USD | 0.10391 | 88.499 | 94.228 | +7.56% | -0.44% | 0.65x | 11.5 | 2026-12-17T22:08:25.122165+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 99.966 | 1486.47 | -0.22% | 1.14x |
| 2 | SOL/USD | 99.133 | 57.69 | -0.12% | 0.59x |
| 3 | SUI/USD | 99.131 | 0.5751 | -0.38% | 0.25x |
| 4 | XMR/USD | 98.774 | 367.2 | -0.82% | 0.44x |
| 5 | LINK/USD | 98.161 | 7.64578 | +0.09% | 1.90x |
| 6 | TAO/USD | 97.938 | 163.3265 | -0.20% | 1.11x |
| 7 | XLM/USD | 97.894 | 0.12109 | -0.04% | 2.19x |
| 8 | XRP/USD | 97.114 | 0.77688 | -0.26% | 0.28x |
| 9 | ADA/USD | 96.955 | 0.129806 | -0.08% | 2.52x |
| 10 | ALGO/USD | 94.228 | 0.10391 | -0.44% | 0.65x |
| 11 | PEPE/USD | 93.782 | 3.868e-06 | +0.08% | 0.86x |
| 12 | AVAX/USD | 79.128 | 6.013 | -0.07% | 19.20x |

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

- Persisted scans: 4529; predictions: 44220; observations: 2737370.
- Matured sampled outcomes across 1/6/24/48h: 131454; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 985 (sampled only; not a success-rate estimate).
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

**Writer:** 50167744106 · **Generation:** 4529 · **Legacy run:** 50167744106
**Main quote time:** 2026-12-17T22:08:33.686766+00:00 · **Legacy report time:** 2026-12-17T22:09:10.760563+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD | 0.129806 | 111.56 | -0.08% | 2.52x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XLM/USD | 0.12109 | 109.58 | -0.04% | 2.19x | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD ⭐ | 7.64578 | 107.57 | +0.09% | 1.90x | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD | 1486.47 | 100.33 | -0.22% | 1.14x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 5 | TAO/USD | 163.3265 | 98.10 | -0.20% | 1.11x | MODERATE 59/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 57.69 | 94.40 | -0.12% | 0.59x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 7 | AVAX/USD | 6.013 | 93.80 | -0.07% | 19.20x | STRONG 77/100 | HIGH 61/100 | Watch |
| 8 | PEPE/USD | 3.868e-06 | 92.74 | +0.08% | 0.86x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 9 | SUI/USD | 0.5751 | 89.72 | -0.38% | 0.25x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 10 | XMR/USD | 367.2 | 89.05 | -0.82% | 0.44x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.77688 | 88.67 | -0.26% | 0.28x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 12 | ALGO/USD | 0.10391 | 88.50 | -0.44% | 0.65x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.64578 | 99.54 | +0.09% | 1.90x | 9286 | STRONG 95/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
