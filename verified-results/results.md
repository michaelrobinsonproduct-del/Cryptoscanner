# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T05:12:25.122530+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52454214227
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f1c934cf167b18dbe9595f6fe6318ddf6a380aa4 (atomic ledger/results publication)
**Ledger generation:** 5758 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11152 | 81.831 | 69.655 | +4.61% | -0.56% | 9.94x | 14.4 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 37.802 | 68.830 | 70.670 | +2.96% | -0.02% | 0.82x | 10.1 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 3 | HBAR/USD | 0.04649 | 68.399 | 56.183 | +2.31% | -0.56% | 9.73x | 2.2 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00041421 | 67.893 | 59.883 | +11.41% | +1.92% | 0.84x | 33.9 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | ZEC/USD | 826.44 | 65.094 | 62.457 | +1.15% | -0.18% | 1.35x | 1.2 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TAO/USD | 180.2524 | 63.257 | 62.701 | +1.71% | -0.02% | 1.06x | 8.6 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5632 | 62.791 | 61.599 | +1.29% | -0.25% | 1.24x | 1.8 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 8 | GRASS/USD | 0.3091 | 55.318 | 60.071 | +5.03% | +0.72% | 0.17x | 13.0 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | MODERATE 53/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | NEAR/USD | 2.2359 | 52.684 | 62.190 | +1.35% | -0.49% | 0.29x | 4.5 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XBT/USD | 49141.3 | 51.348 | 57.461 | +0.35% | -0.14% | 0.46x | 0.0 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1580.7 | 50.161 | 57.943 | +0.48% | -0.11% | 0.27x | 0.9 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LINK/USD | 7.72513 | 47.867 | 55.555 | +1.90% | +0.07% | 0.20x | 4.3 | 2026-12-29T05:12:17.424223+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 70.670 | 37.802 | -0.02% | 0.82x |
| 2 | ALGO/USD | 69.655 | 0.11152 | -0.56% | 9.94x |
| 3 | TAO/USD | 62.701 | 180.2524 | -0.02% | 1.06x |
| 4 | ZEC/USD | 62.457 | 826.44 | -0.18% | 1.35x |
| 5 | NEAR/USD | 62.190 | 2.2359 | -0.49% | 0.29x |
| 6 | SUI/USD | 61.599 | 0.5632 | -0.25% | 1.24x |
| 7 | GRASS/USD | 60.071 | 0.3091 | +0.72% | 0.17x |
| 8 | AKE/USD | 59.883 | 0.00041421 | +1.92% | 0.84x |
| 9 | ETH/USD | 57.943 | 1580.7 | -0.11% | 0.27x |
| 10 | XBT/USD | 57.461 | 49141.3 | -0.14% | 0.46x |
| 11 | HBAR/USD | 56.183 | 0.04649 | -0.56% | 9.73x |
| 12 | LINK/USD | 55.555 | 7.72513 | +0.07% | 0.20x |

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

- Persisted scans: 5758; predictions: 55205; observations: 3477210.
- Matured sampled outcomes across 1/6/24/48h: 168189; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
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

**Writer:** 52454214227 · **Generation:** 5758 · **Legacy run:** 52454214227
**Main quote time:** 2026-12-29T05:12:25.122530+00:00 · **Legacy report time:** 2026-12-29T05:12:50.351129+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11152 | 81.83 | -0.56% | 9.94x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD | 37.802 | 68.83 | -0.02% | 0.82x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 3 | HBAR/USD | 0.04649 | 68.40 | -0.56% | 9.73x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | AKE/USD | 0.00041421 | 67.89 | +1.92% | 0.84x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 5 | ZEC/USD | 826.44 | 65.09 | -0.18% | 1.35x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | TAO/USD | 180.2524 | 63.26 | -0.02% | 1.06x | WEAK 42/100 | HIGH 68/100 | Watch |
| 7 | SUI/USD | 0.5632 | 62.79 | -0.25% | 1.24x | WEAK 41/100 | HIGH 68/100 | Watch |
| 8 | GRASS/USD | 0.3091 | 55.32 | +0.72% | 0.17x | MODERATE 53/100 | EXTREME 88/100 | Do nothing |
| 9 | NEAR/USD | 2.2359 | 52.68 | -0.49% | 0.29x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XBT/USD | 49141.3 | 51.35 | -0.14% | 0.46x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ETH/USD | 1580.7 | 50.16 | -0.11% | 0.27x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LINK/USD | 7.72513 | 47.87 | +0.07% | 0.20x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KMNO/USD | 0.02002 | 75.02 | +2.14% | 2.38x | 1756 | STRONG 83/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
