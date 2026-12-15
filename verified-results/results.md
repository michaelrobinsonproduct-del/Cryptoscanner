# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T04:18:31.046481+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49461448997
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0fc8365126ffae7aa45428114fd4a2f27744c8aa (atomic ledger/results publication)
**Ledger generation:** 4203 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 4.763 | 71.890 | 54.660 | +3.03% | +0.45% | 2.97x | 12.6 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03511 | 63.551 | 60.297 | +2.03% | +0.23% | 1.21x | 2.8 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XAUT/USD | 3677.5 | 53.664 | 38.704 | +0.84% | -0.01% | 19.89x | 0.3 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 4 | TIA/USD | 0.2287 | 52.718 | 37.499 | +1.37% | +0.04% | 2.72x | 8.7 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 5 | ICNT/USD | 0.4506 | 52.081 | 59.015 | +3.30% | +0.33% | 0.14x | 2.2 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09269 | 51.467 | 52.655 | +1.86% | -0.54% | 1.15x | 7.6 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5426 | 51.175 | 34.880 | +0.26% | +0.26% | 3.15x | 1.8 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1003 | 50.076 | 43.535 | +0.80% | -0.10% | 1.70x | 10.0 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 9 | MON/USD | 0.00755 | 49.816 | 56.001 | +3.85% | -0.53% | 0.65x | 26.5 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | QNT/USD | 113.3 | 48.828 | 53.264 | +1.90% | -0.02% | 0.57x | 6.2 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XMR/USD | 355.01 | 42.842 | 49.953 | +0.51% | -0.66% | 0.62x | 17.2 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | SENT/USD | 0.022763 | 30.845 | 35.226 | +1.21% | +0.07% | 0.53x | 8.3 | 2026-12-15T04:18:22.392380+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 60.297 | 0.03511 | +0.23% | 1.21x |
| 2 | ICNT/USD | 59.015 | 0.4506 | +0.33% | 0.14x |
| 3 | MON/USD | 56.001 | 0.00755 | -0.53% | 0.65x |
| 4 | INJ/USD | 54.660 | 4.763 | +0.45% | 2.97x |
| 5 | QNT/USD | 53.264 | 113.3 | -0.02% | 0.57x |
| 6 | ALGO/USD | 52.655 | 0.09269 | -0.54% | 1.15x |
| 7 | XMR/USD | 49.953 | 355.01 | -0.66% | 0.62x |
| 8 | ENA/USD | 43.535 | 0.1003 | -0.10% | 1.70x |
| 9 | XAUT/USD | 38.704 | 3677.5 | -0.01% | 19.89x |
| 10 | TIA/USD | 37.499 | 0.2287 | +0.04% | 2.72x |
| 11 | SENT/USD | 35.226 | 0.022763 | +0.07% | 0.53x |
| 12 | DOT/USD | 34.880 | 0.5426 | +0.26% | 3.15x |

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

- Persisted scans: 4203; predictions: 40376; observations: 2542552.
- Matured sampled outcomes across 1/6/24/48h: 120529; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49461448997 · **Generation:** 4203 · **Legacy run:** 49461448997
**Main quote time:** 2026-12-15T04:18:31.046481+00:00 · **Legacy report time:** 2026-12-15T04:19:00.741491+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 4.763 | 71.89 | +0.45% | 2.97x | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03511 | 63.55 | +0.23% | 1.21x | STRONG 77/100 | HIGH 62/100 | Watch |
| 3 | XAUT/USD | 3677.5 | 53.66 | -0.01% | 19.89x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 4 | TIA/USD | 0.2287 | 52.72 | +0.04% | 2.72x | STRONG 71/100 | HIGH 60/100 | Watch |
| 5 | ICNT/USD | 0.4506 | 52.08 | +0.33% | 0.14x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | ALGO/USD | 0.09269 | 51.47 | -0.54% | 1.15x | WEAK 36/100 | HIGH 68/100 | Watch |
| 7 | DOT/USD | 0.5426 | 51.18 | +0.26% | 3.15x | STRONG 81/100 | HIGH 60/100 | Watch |
| 8 | ENA/USD | 0.1003 | 50.08 | -0.10% | 1.70x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 9 | MON/USD | 0.00755 | 49.82 | -0.53% | 0.65x | WEAK 20/100 | EXTREME 88/100 | Do nothing |
| 10 | QNT/USD | 113.3 | 48.83 | -0.02% | 0.57x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XMR/USD | 355.01 | 42.84 | -0.66% | 0.62x | WEAK 21/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | SENT/USD | 0.022763 | 30.85 | +0.07% | 0.53x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 4.76 | 72.61 | +0.45% | 2.97x | 4342 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03502 | 64.55 | +0.23% | 1.21x | 19733 | STRONG 77/100 | HIGH 62/100 | Watch |

**Same-run overlap:** INJ/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
