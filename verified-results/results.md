# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T00:56:26.714405+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50195826632
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 06ab67e26a809aa16d37005e7936fdf69230f3df (atomic ledger/results publication)
**Ledger generation:** 4540 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.5678 | 65.370 | 65.533 | +1.76% | +0.25% | 0.86x | 3.5 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 2 | TAO/USD | 161.3856 | 64.742 | 62.246 | +1.43% | +0.33% | 1.09x | 5.5 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1175 | 64.566 | 62.870 | +1.73% | -0.08% | 1.21x | 8.5 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ADA/USD | 0.129295 | 64.248 | 66.068 | +1.84% | +0.35% | 0.64x | 3.6 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XRP/USD | 0.77113 | 63.023 | 63.955 | +1.29% | +0.05% | 0.88x | 0.1 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XLM/USD | 0.120655 | 62.211 | 66.846 | +1.80% | +0.57% | 0.25x | 1.5 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2567 | 59.108 | 61.450 | +1.21% | -0.01% | 0.77x | 4.0 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 8 | LINK/USD | 7.5361 | 56.421 | 61.208 | +1.17% | +0.18% | 0.43x | 3.9 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 56.37 | 56.328 | 58.361 | +0.61% | +0.02% | 0.79x | 1.8 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HYPE/USD | 62.74 | 54.541 | 56.779 | +0.37% | -0.27% | 0.91x | 1.6 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | DOT/USD | 0.5817 | 54.093 | 54.232 | +2.12% | +0.35% | 0.81x | 1.7 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0462214 | 53.342 | 61.888 | +1.31% | +0.18% | 0.06x | 0.1 | 2026-12-18T00:56:18.770944+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 66.846 | 0.120655 | +0.57% | 0.25x |
| 2 | ADA/USD | 66.068 | 0.129295 | +0.35% | 0.64x |
| 3 | SUI/USD | 65.533 | 0.5678 | +0.25% | 0.86x |
| 4 | XRP/USD | 63.955 | 0.77113 | +0.05% | 0.88x |
| 5 | ENA/USD | 62.870 | 0.1175 | -0.08% | 1.21x |
| 6 | TAO/USD | 62.246 | 161.3856 | +0.33% | 1.09x |
| 7 | XDG/USD | 61.888 | 0.0462214 | +0.18% | 0.06x |
| 8 | NEAR/USD | 61.450 | 2.2567 | -0.01% | 0.77x |
| 9 | LINK/USD | 61.208 | 7.5361 | +0.18% | 0.43x |
| 10 | SOL/USD | 58.361 | 56.37 | +0.02% | 0.79x |
| 11 | HYPE/USD | 56.779 | 62.74 | -0.27% | 0.91x |
| 12 | DOT/USD | 54.232 | 0.5817 | +0.35% | 0.81x |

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

- Persisted scans: 4540; predictions: 44352; observations: 2743959.
- Matured sampled outcomes across 1/6/24/48h: 132070; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 991 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50195826632 · **Generation:** 4540 · **Legacy run:** 50195826632
**Main quote time:** 2026-12-18T00:56:26.714405+00:00 · **Legacy report time:** 2026-12-18T00:56:57.290114+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.5678 | 65.37 | +0.25% | 0.86x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 2 | TAO/USD ⭐ | 161.3856 | 64.74 | +0.33% | 1.09x | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | ENA/USD | 0.1175 | 64.57 | -0.08% | 1.21x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | ADA/USD | 0.129295 | 64.25 | +0.35% | 0.64x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 5 | XRP/USD | 0.77113 | 63.02 | +0.05% | 0.88x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 6 | XLM/USD | 0.120655 | 62.21 | +0.57% | 0.25x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.2567 | 59.11 | -0.01% | 0.77x | WEAK 35/100 | HIGH 68/100 | Watch |
| 8 | LINK/USD | 7.5361 | 56.42 | +0.18% | 0.43x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 56.37 | 56.33 | +0.02% | 0.79x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 10 | HYPE/USD | 62.74 | 54.54 | -0.27% | 0.91x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 11 | DOT/USD | 0.5817 | 54.09 | +0.35% | 0.81x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 12 | XDG/USD | 0.0462214 | 53.34 | +0.18% | 0.06x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 161.3196 | 61.00 | +0.33% | 1.09x | 10061 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
