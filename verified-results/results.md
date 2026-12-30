# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T03:19:29.660914+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52669310121
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 51b4101aa11a6a4073c4e47bbc2db5ab3c095769 (atomic ledger/results publication)
**Ledger generation:** 5888 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09367 | 85.253 | 83.369 | +4.57% | -0.29% | 1.33x | 1.1 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 2 | STRK/USD | 0.06352 | 83.612 | 81.090 | +8.25% | +0.59% | 0.96x | 22.1 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | TAO/USD | 181.2796 | 77.876 | 68.308 | +2.34% | +1.08% | 1.41x | 6.1 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003387 | 66.243 | 64.403 | +3.36% | +0.78% | 0.80x | 5.9 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 5 | VVV/USD | 36.276 | 65.311 | 63.079 | +1.74% | -0.42% | 1.43x | 8.3 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1545.91 | 59.202 | 59.397 | +0.63% | +0.25% | 0.86x | 0.1 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ZEC/USD | 877.51 | 58.540 | 63.659 | +1.47% | -0.02% | 0.50x | 3.2 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | NIGHT/USD | 0.04192 | 58.137 | 59.863 | +2.72% | +0.45% | 0.60x | 9.5 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | UNI/USD | 4.5336 | 58.033 | 46.899 | +0.45% | +0.46% | 1.88x | 5.9 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XBT/USD | 48217.1 | 52.732 | 57.819 | +0.40% | +0.21% | 0.39x | 0.0 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PAXG/USD | 3533.43 | 52.059 | 37.319 | +0.35% | -0.05% | 8.40x | 0.3 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 12 | HYPE/USD | 65.05 | 51.694 | 57.149 | +0.42% | -0.23% | 0.57x | 1.5 | 2026-12-30T03:19:22.924691+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 83.369 | 0.09367 | -0.29% | 1.33x |
| 2 | STRK/USD | 81.090 | 0.06352 | +0.59% | 0.96x |
| 3 | TAO/USD | 68.308 | 181.2796 | +1.08% | 1.41x |
| 4 | PENGU/USD | 64.403 | 0.003387 | +0.78% | 0.80x |
| 5 | ZEC/USD | 63.659 | 877.51 | -0.02% | 0.50x |
| 6 | VVV/USD | 63.079 | 36.276 | -0.42% | 1.43x |
| 7 | NIGHT/USD | 59.863 | 0.04192 | +0.45% | 0.60x |
| 8 | ETH/USD | 59.397 | 1545.91 | +0.25% | 0.86x |
| 9 | XBT/USD | 57.819 | 48217.1 | +0.21% | 0.39x |
| 10 | HYPE/USD | 57.149 | 65.05 | -0.23% | 0.57x |
| 11 | UNI/USD | 46.899 | 4.5336 | +0.46% | 1.88x |
| 12 | PAXG/USD | 37.319 | 3533.43 | -0.05% | 8.40x |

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

- Persisted scans: 5888; predictions: 56688; observations: 3555818.
- Matured sampled outcomes across 1/6/24/48h: 172739; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1158 (sampled only; not a success-rate estimate).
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

**Writer:** 52669310121 · **Generation:** 5888 · **Legacy run:** 52669310121
**Main quote time:** 2026-12-30T03:19:29.660914+00:00 · **Legacy report time:** 2026-12-30T03:20:15.931609+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09367 | 85.25 | -0.29% | 1.33x | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | STRK/USD | 0.06352 | 83.61 | +0.59% | 0.96x | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |
| 3 | TAO/USD ⭐ | 181.2796 | 77.88 | +1.08% | 1.41x | STRONG 94/100 | HIGH 55/100 | Watch |
| 4 | PENGU/USD | 0.003387 | 66.24 | +0.78% | 0.80x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 5 | VVV/USD ⭐ | 36.276 | 65.31 | -0.42% | 1.43x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1545.91 | 59.20 | +0.25% | 0.86x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 7 | ZEC/USD | 877.51 | 58.54 | -0.02% | 0.50x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | NIGHT/USD | 0.04192 | 58.14 | +0.45% | 0.60x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | UNI/USD | 4.5336 | 58.03 | +0.46% | 1.88x | STRONG 74/100 | HIGH 55/100 | Watch |
| 10 | XBT/USD | 48217.1 | 52.73 | +0.21% | 0.39x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | PAXG/USD | 3533.43 | 52.06 | -0.05% | 8.40x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 12 | HYPE/USD | 65.05 | 51.69 | -0.23% | 0.57x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.09379 | 93.62 | +0.15% | 1.35x | 16766 | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 181.1265 | 74.38 | +0.46% | 1.65x | 9093 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 36.351 | 65.61 | +0.84% | 1.66x | 14331 | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | ENSO/USD | 0.3242 | 55.98 | +0.78% | 2.39x | 1703 | STRONG 83/100 | HIGH 67/100 | Watch |

**Same-run overlap:** CC/USD, TAO/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
