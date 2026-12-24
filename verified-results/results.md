# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T16:21:13.931063+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51622570914
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7e214ea1b6f71656cba65a3f1a7398a96b90da1f (atomic ledger/results publication)
**Ledger generation:** 5290 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49599.2 | 90.923 | 92.399 | +5.52% | +0.80% | 0.45x | 2.5 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 770.08 | 90.316 | 94.166 | +8.20% | +0.98% | 0.13x | 11.7 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XRP/USD | 0.81601 | 86.033 | 91.817 | +5.39% | +0.03% | 0.41x | 1.8 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003042 | 82.640 | 88.679 | +8.95% | -0.26% | 0.53x | 6.6 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SOL/USD | 61.61 | 82.618 | 83.178 | +4.14% | +0.59% | 0.65x | 1.6 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | VVV/USD | 33.943 | 81.399 | 81.853 | +4.76% | +1.14% | 0.39x | 13.0 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1312 | 79.737 | 80.078 | +4.13% | +0.38% | 0.78x | 7.6 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ETH/USD | 1580.29 | 76.436 | 79.391 | +3.66% | +0.55% | 0.43x | 2.4 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.46 | 75.142 | 76.469 | +6.63% | +0.33% | 0.70x | 8.1 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | VIRTUAL/USD | 0.3347 | 75.000 | 73.758 | +7.97% | +1.06% | 0.60x | 12.0 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.04829 | 73.581 | 75.394 | +5.90% | +0.56% | 0.54x | 4.1 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5922 | 73.274 | 76.227 | +3.33% | +0.71% | 0.35x | 3.4 | 2026-12-24T16:21:06.815201+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 94.166 | 770.08 | +0.98% | 0.13x |
| 2 | XBT/USD | 92.399 | 49599.2 | +0.80% | 0.45x |
| 3 | XRP/USD | 91.817 | 0.81601 | +0.03% | 0.41x |
| 4 | PUMP/USD | 88.679 | 0.003042 | -0.26% | 0.53x |
| 5 | SOL/USD | 83.178 | 61.61 | +0.59% | 0.65x |
| 6 | VVV/USD | 81.853 | 33.943 | +1.14% | 0.39x |
| 7 | ENA/USD | 80.078 | 0.1312 | +0.38% | 0.78x |
| 8 | ETH/USD | 79.391 | 1580.29 | +0.55% | 0.43x |
| 9 | LIGHTER/USD | 76.469 | 2.46 | +0.33% | 0.70x |
| 10 | SUI/USD | 76.227 | 0.5922 | +0.71% | 0.35x |
| 11 | HBAR/USD | 75.394 | 0.04829 | +0.56% | 0.54x |
| 12 | VIRTUAL/USD | 73.758 | 0.3347 | +1.06% | 0.60x |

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

- Persisted scans: 5290; predictions: 51222; observations: 3194683.
- Matured sampled outcomes across 1/6/24/48h: 151596; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1117 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51622570914 · **Generation:** 5290 · **Legacy run:** 51622570914
**Main quote time:** 2026-12-24T16:21:13.931063+00:00 · **Legacy report time:** 2026-12-24T16:21:43.196413+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 49599.2 | 90.92 | +0.80% | 0.45x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 770.08 | 90.32 | +0.98% | 0.13x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 3 | XRP/USD | 0.81601 | 86.03 | +0.03% | 0.41x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 4 | PUMP/USD | 0.003042 | 82.64 | -0.26% | 0.53x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 5 | SOL/USD | 61.61 | 82.62 | +0.59% | 0.65x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 6 | VVV/USD | 33.943 | 81.40 | +1.14% | 0.39x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 7 | ENA/USD | 0.1312 | 79.74 | +0.38% | 0.78x | STRONG 70/100 | HIGH 62/100 | Watch |
| 8 | ETH/USD | 1580.29 | 76.44 | +0.55% | 0.43x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 9 | LIGHTER/USD | 2.46 | 75.14 | +0.33% | 0.70x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 10 | VIRTUAL/USD | 0.3347 | 75.00 | +1.06% | 0.60x | MODERATE 63/100 | VERY_HIGH 81/100 | Watch |
| 11 | HBAR/USD | 0.04829 | 73.58 | +0.56% | 0.54x | MODERATE 67/100 | VERY_HIGH 75/100 | Watch |
| 12 | SUI/USD | 0.5922 | 73.27 | +0.71% | 0.35x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD | 0.120395 | 87.75 | +0.46% | 1.24x | 7224 | STRONG 79/100 | HIGH 62/100 | Watch |
| 2 | ADA/USD | 0.133273 | 82.82 | +0.57% | 1.47x | 6981 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
