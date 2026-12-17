# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T09:31:25.435718+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50020118362
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f9d2e0226a570457f4070d4e2b06470dbc591071 (atomic ledger/results publication)
**Ledger generation:** 4479 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LINK/USD | 7.44564 | 115.129 | 97.247 | +7.04% | +0.58% | 3.38x | 5.5 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | AAVE/USD | 92.02 | 108.227 | 90.660 | +6.63% | +0.51% | 3.31x | 5.4 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | FARTCOIN/USD | 0.06862 | 94.992 | 76.418 | +9.18% | +1.22% | 2.25x | 20.4 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | STRONG 92/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 56.43 | 93.206 | 83.588 | +4.21% | +0.36% | 1.78x | 1.8 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ETH/USD | 1412.93 | 92.707 | 80.614 | +3.98% | +0.69% | 1.87x | 4.5 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | TAO/USD | 158.2339 | 91.018 | 85.401 | +4.64% | +0.09% | 1.51x | 2.8 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.03374 | 90.789 | 73.538 | +3.78% | +0.45% | 2.99x | 3.0 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ADA/USD | 0.126 | 90.230 | 86.170 | +4.61% | +0.20% | 1.30x | 2.1 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5537 | 89.985 | 88.581 | +5.09% | +0.49% | 0.89x | 3.6 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XRP/USD | 0.75755 | 84.749 | 78.645 | +3.39% | +0.35% | 1.43x | 0.1 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1103 | 83.610 | 87.971 | +7.82% | +0.09% | 0.52x | 18.1 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | AKT/USD | 0.3921 | 77.165 | 74.704 | +7.25% | +1.03% | 0.73x | 7.6 | 2026-12-17T09:31:17.477310+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 97.247 | 7.44564 | +0.58% | 3.38x |
| 2 | AAVE/USD | 90.660 | 92.02 | +0.51% | 3.31x |
| 3 | SUI/USD | 88.581 | 0.5537 | +0.49% | 0.89x |
| 4 | ENA/USD | 87.971 | 0.1103 | +0.09% | 0.52x |
| 5 | ADA/USD | 86.170 | 0.126 | +0.20% | 1.30x |
| 6 | TAO/USD | 85.401 | 158.2339 | +0.09% | 1.51x |
| 7 | SOL/USD | 83.588 | 56.43 | +0.36% | 1.78x |
| 8 | ETH/USD | 80.614 | 1412.93 | +0.69% | 1.87x |
| 9 | XRP/USD | 78.645 | 0.75755 | +0.35% | 1.43x |
| 10 | FARTCOIN/USD | 76.418 | 0.06862 | +1.22% | 2.25x |
| 11 | AKT/USD | 74.704 | 0.3921 | +1.03% | 0.73x |
| 12 | NIGHT/USD | 73.538 | 0.03374 | +0.45% | 2.99x |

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

- Persisted scans: 4479; predictions: 43620; observations: 2707536.
- Matured sampled outcomes across 1/6/24/48h: 128619; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50020118362 · **Generation:** 4479 · **Legacy run:** 50020118362
**Main quote time:** 2026-12-17T09:31:25.435718+00:00 · **Legacy report time:** 2026-12-17T09:31:59.445035+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 7.44564 | 115.13 | +0.58% | 3.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AAVE/USD ⭐ | 92.02 | 108.23 | +0.51% | 3.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FARTCOIN/USD | 0.06862 | 94.99 | +1.22% | 2.25x | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 56.43 | 93.21 | +0.36% | 1.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1412.93 | 92.71 | +0.69% | 1.87x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TAO/USD ⭐ | 158.2339 | 91.02 | +0.09% | 1.51x | STRONG 91/100 | HIGH 55/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.03374 | 90.79 | +0.45% | 2.99x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ADA/USD ⭐ | 0.126 | 90.23 | +0.20% | 1.30x | STRONG 100/100 | HIGH 55/100 | Watch |
| 9 | SUI/USD | 0.5537 | 89.98 | +0.49% | 0.89x | STRONG 75/100 | HIGH 62/100 | Watch |
| 10 | XRP/USD ⭐ | 0.75755 | 84.75 | +0.35% | 1.43x | STRONG 97/100 | HIGH 55/100 | Watch |
| 11 | ENA/USD | 0.1103 | 83.61 | +0.09% | 0.52x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |
| 12 | AKT/USD | 0.3921 | 77.17 | +1.03% | 0.73x | MODERATE 69/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1412.35 | 97.16 | +0.69% | 1.87x | 52096 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 56.44 | 97.11 | +0.36% | 1.78x | 30407 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.03371 | 95.76 | +0.45% | 2.99x | 20728 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 7.44564 | 94.73 | +0.58% | 3.38x | 8671 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.75748 | 94.54 | +0.35% | 1.43x | 25895 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | ADA/USD ⭐ | 0.126151 | 94.22 | +0.20% | 1.30x | 8914 | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | AAVE/USD ⭐ | 92.02 | 92.54 | +0.51% | 3.31x | 6739 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | TAO/USD ⭐ | 158.0838 | 90.68 | +0.09% | 1.51x | 8078 | STRONG 90/100 | HIGH 55/100 | Watch |
| 9 | AVAX/USD | 5.902 | 87.63 | +0.39% | 1.11x | 3603 | STRONG 79/100 | HIGH 62/100 | Watch |
| 10 | XDG/USD | 0.0456228 | 86.62 | +0.14% | 1.80x | 9253 | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | XBT/USD | 45064.1 | 82.98 | +0.31% | 1.14x | 199497 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LINK/USD, AAVE/USD, SOL/USD, ETH/USD, TAO/USD, NIGHT/USD, ADA/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
