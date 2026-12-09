# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T00:33:19.031484+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48196479246
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 416f623775de7c739d50bf74503c662a0d9e6224 (atomic ledger/results publication)
**Ledger generation:** 3474 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 593; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1116 | 74.504 | 58.155 | +1.73% | +0.27% | 5.99x | 17.9 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 59.7 | 73.398 | 57.810 | +0.64% | +0.12% | 3.10x | 3.3 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LTC/USD | 35.05 | 70.776 | 55.776 | +0.31% | +0.00% | 3.27x | 2.9 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04949 | 68.765 | 54.904 | +1.29% | +1.04% | 1.87x | 18.2 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ADA/USD | 0.12789 | 62.124 | 55.416 | +0.29% | +0.16% | 1.59x | 3.2 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZEC/USD | 774.3 | 61.839 | 57.292 | +0.59% | +0.47% | 1.22x | 3.7 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.09781 | 60.176 | 58.086 | +0.51% | +0.32% | 1.05x | 1.0 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.9453 | 57.549 | 55.048 | +0.40% | -0.11% | 1.30x | 5.4 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 59.91 | 57.157 | 56.028 | +0.39% | +0.02% | 1.10x | 3.3 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XLM/USD | 0.121653 | 54.321 | 48.874 | +0.32% | -0.11% | 1.60x | 3.0 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XMR/USD | 347.95 | 47.118 | 53.232 | +0.32% | -0.13% | 0.45x | 8.1 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.721e-06 | 46.510 | 48.731 | +0.59% | +0.16% | 0.70x | 2.7 | 2026-12-09T00:33:10.825138+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 58.155 | 0.1116 | +0.27% | 5.99x |
| 2 | ALGO/USD | 58.086 | 0.09781 | +0.32% | 1.05x |
| 3 | HYPE/USD | 57.810 | 59.7 | +0.12% | 3.10x |
| 4 | ZEC/USD | 57.292 | 774.3 | +0.47% | 1.22x |
| 5 | SOL/USD | 56.028 | 59.91 | +0.02% | 1.10x |
| 6 | LTC/USD | 55.776 | 35.05 | +0.00% | 3.27x |
| 7 | ADA/USD | 55.416 | 0.12789 | +0.16% | 1.59x |
| 8 | NEAR/USD | 55.048 | 2.9453 | -0.11% | 1.30x |
| 9 | STRK/USD | 54.904 | 0.04949 | +1.04% | 1.87x |
| 10 | XMR/USD | 53.232 | 347.95 | -0.13% | 0.45x |
| 11 | XLM/USD | 48.874 | 0.121653 | -0.11% | 1.60x |
| 12 | PEPE/USD | 48.731 | 3.721e-06 | +0.16% | 0.70x |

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

- Persisted scans: 3474; predictions: 32599; observations: 2106219.
- Matured sampled outcomes across 1/6/24/48h: 92174; gap abstentions: 35166. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48196479246 · **Generation:** 3474 · **Legacy run:** 48196479246
**Main quote time:** 2026-12-09T00:33:19.031484+00:00 · **Legacy report time:** 2026-12-09T00:33:43.457074+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1116 | 74.50 | +0.27% | 5.99x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 59.7 | 73.40 | +0.12% | 3.10x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | LTC/USD | 35.05 | 70.78 | +0.00% | 3.27x | STRONG 80/100 | HIGH 55/100 | Watch |
| 4 | STRK/USD ⭐ | 0.04949 | 68.76 | +1.04% | 1.87x | STRONG 84/100 | HIGH 61/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.12789 | 62.12 | +0.16% | 1.59x | STRONG 76/100 | HIGH 55/100 | Watch |
| 6 | ZEC/USD ⭐ | 774.3 | 61.84 | +0.47% | 1.22x | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | ALGO/USD ⭐ | 0.09781 | 60.18 | +0.32% | 1.05x | STRONG 75/100 | HIGH 62/100 | Watch |
| 8 | NEAR/USD | 2.9453 | 57.55 | -0.11% | 1.30x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 59.91 | 57.16 | +0.02% | 1.10x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 10 | XLM/USD | 0.121653 | 54.32 | -0.11% | 1.60x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 11 | XMR/USD | 347.95 | 47.12 | -0.13% | 0.45x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PEPE/USD | 3.721e-06 | 46.51 | +0.16% | 0.70x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1116 | 66.59 | +0.27% | 5.99x | 8754 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 59.74 | 62.15 | +0.12% | 3.10x | 13470 | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.09781 | 57.28 | +0.32% | 1.05x | 19993 | STRONG 74/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD ⭐ | 0.04932 | 54.88 | +1.04% | 1.87x | 19746 | STRONG 72/100 | HIGH 67/100 | Watch |
| 5 | ZEC/USD ⭐ | 774.18 | 54.52 | +0.47% | 1.22x | 20898 | STRONG 72/100 | HIGH 62/100 | Watch |
| 6 | APE/USD | 0.04102 | 51.81 | +0.86% | 1.79x | 8307 | MODERATE 66/100 | HIGH 66/100 | Watch |
| 7 | ADA/USD ⭐ | 0.12789 | 49.54 | +0.16% | 1.59x | 8884 | STRONG 70/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD, HYPE/USD, STRK/USD, ADA/USD, ZEC/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
