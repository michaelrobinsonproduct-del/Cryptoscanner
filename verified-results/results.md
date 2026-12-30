# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T09:39:49.108442+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52722297567
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8e732700a72d81f181bc69c51416f6056b5a483e (atomic ledger/results publication)
**Ledger generation:** 5924 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.12008 | 103.832 | 89.665 | +5.67% | -0.17% | 9.96x | 10.0 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.3742 | 94.241 | 81.134 | +4.15% | +0.16% | 2.23x | 5.9 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.0454 | 93.715 | 94.487 | +11.25% | +0.00% | 0.92x | 11.0 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | MODERATE 62/100 | HIGH 68/100 | Watch | WATCH |
| 4 | CC/USD | 0.09796 | 93.443 | 97.443 | +9.35% | -0.55% | 0.87x | 5.1 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.003606 | 91.196 | 92.756 | +10.04% | +0.39% | 0.65x | 8.3 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ZEC/USD | 934.67 | 90.437 | 97.860 | +8.07% | -0.96% | 0.74x | 4.3 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | STRK/USD | 0.06492 | 88.267 | 91.357 | +10.63% | +0.76% | 0.31x | 9.2 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | VVV/USD | 36.463 | 87.000 | 68.552 | +2.27% | +0.69% | 3.87x | 4.7 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | ENA/USD | 0.124 | 85.779 | 76.606 | +6.16% | +0.49% | 1.67x | 8.1 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | ETH/USD | 1572.05 | 77.281 | 71.309 | +2.33% | +0.23% | 1.48x | 0.1 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.75502 | 74.963 | 59.447 | +0.72% | +0.10% | 9.20x | 1.2 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 12 | DASH/USD | 32.324 | 72.001 | 84.584 | +10.69% | -0.91% | 0.20x | 10.2 | 2026-12-30T09:39:40.923621+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.860 | 934.67 | -0.96% | 0.74x |
| 2 | CC/USD | 97.443 | 0.09796 | -0.55% | 0.87x |
| 3 | NIGHT/USD | 94.487 | 0.0454 | +0.00% | 0.92x |
| 4 | PENGU/USD | 92.756 | 0.003606 | +0.39% | 0.65x |
| 5 | STRK/USD | 91.357 | 0.06492 | +0.76% | 0.31x |
| 6 | ALGO/USD | 89.665 | 0.12008 | -0.17% | 9.96x |
| 7 | DASH/USD | 84.584 | 32.324 | -0.91% | 0.20x |
| 8 | NEAR/USD | 81.134 | 2.3742 | +0.16% | 2.23x |
| 9 | ENA/USD | 76.606 | 0.124 | +0.49% | 1.67x |
| 10 | ETH/USD | 71.309 | 1572.05 | +0.23% | 1.48x |
| 11 | VVV/USD | 68.552 | 36.463 | +0.69% | 3.87x |
| 12 | XRP/USD | 59.447 | 0.75502 | +0.10% | 9.20x |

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

- Persisted scans: 5924; predictions: 57118; observations: 3577575.
- Matured sampled outcomes across 1/6/24/48h: 174097; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1170 (sampled only; not a success-rate estimate).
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

**Writer:** 52722297567 · **Generation:** 5924 · **Legacy run:** 52722297567
**Main quote time:** 2026-12-30T09:39:49.108442+00:00 · **Legacy report time:** 2026-12-30T09:40:31.010090+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.12008 | 103.83 | -0.17% | 9.96x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | NEAR/USD | 2.3742 | 94.24 | +0.16% | 2.23x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD | 0.0454 | 93.72 | +0.00% | 0.92x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 4 | CC/USD | 0.09796 | 93.44 | -0.55% | 0.87x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 5 | PENGU/USD | 0.003606 | 91.20 | +0.39% | 0.65x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 6 | ZEC/USD | 934.67 | 90.44 | -0.96% | 0.74x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 7 | STRK/USD | 0.06492 | 88.27 | +0.76% | 0.31x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 8 | VVV/USD | 36.463 | 87.00 | +0.69% | 3.87x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 9 | ENA/USD | 0.124 | 85.78 | +0.49% | 1.67x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 10 | ETH/USD | 1572.05 | 77.28 | +0.23% | 1.48x | STRONG 84/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.75502 | 74.96 | +0.10% | 9.20x | STRONG 82/100 | HIGH 55/100 | Watch |
| 12 | DASH/USD | 32.324 | 72.00 | -0.91% | 0.20x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD | 0.2525 | 75.10 | +0.44% | 1.02x | 3129 | STRONG 73/100 | HIGH 67/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
