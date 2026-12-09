# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T08:18:58.317599+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48259011795
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7c31c8eac4389e7e9f4fb6bf23bb8955090cc596 (atomic ledger/results publication)
**Ledger generation:** 3520 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 60.33 | 78.776 | 65.263 | +1.70% | -0.30% | 4.37x | 3.3 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | APE/USD | 0.04329 | 78.688 | 69.475 | +7.50% | +1.40% | 1.22x | 16.2 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.08729 | 68.628 | 67.635 | +10.19% | -0.21% | 1.21x | 28.5 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | XRP/USD | 0.79641 | 65.141 | 61.511 | +1.00% | -0.17% | 1.45x | 1.0 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XBT/USD | 48103.7 | 62.536 | 66.935 | +1.71% | -0.24% | 0.68x | 0.1 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1188 | 61.733 | 67.843 | +9.90% | -0.17% | 0.47x | 16.8 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 7 | SOL/USD | 60.11 | 51.287 | 59.212 | +0.72% | -0.41% | 0.41x | 1.7 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ADA/USD | 0.127971 | 49.751 | 52.219 | +0.35% | -0.39% | 0.95x | 4.5 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | ONDO/USD | 0.23542 | 49.505 | 57.318 | +4.67% | -0.02% | 0.23x | 24.3 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | TON/USD | 0.757 | 47.917 | 34.241 | +0.26% | -0.26% | 3.10x | 13.2 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 11 | ETH/USD | 1434.07 | 47.792 | 57.754 | +0.40% | -0.40% | 0.21x | 0.1 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | INJ/USD | 5.124 | 38.289 | 40.294 | +1.14% | -0.21% | 0.91x | 9.7 | 2026-12-09T08:18:52.340695+00:00 | Not calibrated | WEAK 24/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | APE/USD | 69.475 | 0.04329 | +1.40% | 1.22x |
| 2 | PONS/USD | 67.843 | 0.1188 | -0.17% | 0.47x |
| 3 | USELESS/USD | 67.635 | 0.08729 | -0.21% | 1.21x |
| 4 | XBT/USD | 66.935 | 48103.7 | -0.24% | 0.68x |
| 5 | HYPE/USD | 65.263 | 60.33 | -0.30% | 4.37x |
| 6 | XRP/USD | 61.511 | 0.79641 | -0.17% | 1.45x |
| 7 | SOL/USD | 59.212 | 60.11 | -0.41% | 0.41x |
| 8 | ETH/USD | 57.754 | 1434.07 | -0.40% | 0.21x |
| 9 | ONDO/USD | 57.318 | 0.23542 | -0.02% | 0.23x |
| 10 | ADA/USD | 52.219 | 0.127971 | -0.39% | 0.95x |
| 11 | INJ/USD | 40.294 | 5.124 | -0.21% | 0.91x |
| 12 | TON/USD | 34.241 | 0.757 | -0.26% | 3.10x |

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

- Persisted scans: 3520; predictions: 32968; observations: 2133602.
- Matured sampled outcomes across 1/6/24/48h: 93101; gap abstentions: 35701. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48259011795 · **Generation:** 3520 · **Legacy run:** 48259011795
**Main quote time:** 2026-12-09T08:18:58.317599+00:00 · **Legacy report time:** 2026-12-09T08:19:24.687365+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 60.33 | 78.78 | -0.30% | 4.37x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | APE/USD ⭐ | 0.04329 | 78.69 | +1.40% | 1.22x | STRONG 79/100 | VERY_HIGH 73/100 | Watch |
| 3 | USELESS/USD | 0.08729 | 68.63 | -0.21% | 1.21x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | XRP/USD | 0.79641 | 65.14 | -0.17% | 1.45x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 5 | XBT/USD | 48103.7 | 62.54 | -0.24% | 0.68x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | PONS/USD | 0.1188 | 61.73 | -0.17% | 0.47x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 7 | SOL/USD | 60.11 | 51.29 | -0.41% | 0.41x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ADA/USD | 0.127971 | 49.75 | -0.39% | 0.95x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 9 | ONDO/USD | 0.23542 | 49.50 | -0.02% | 0.23x | WEAK 20/100 | EXTREME 88/100 | Do nothing |
| 10 | TON/USD | 0.757 | 47.92 | -0.26% | 3.10x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 11 | ETH/USD | 1434.07 | 47.79 | -0.40% | 0.21x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | INJ/USD | 5.124 | 38.29 | -0.21% | 0.91x | WEAK 24/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04327 | 77.76 | +1.40% | 1.22x | 6765 | STRONG 84/100 | HIGH 67/100 | Watch |

**Same-run overlap:** APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
