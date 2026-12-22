# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T10:28:20.344296+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51033426216
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d5928167ff220be8d3c6f95a6902257eeb79067c (atomic ledger/results publication)
**Ledger generation:** 5005 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 574; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15508 | 95.103 | 83.964 | +5.01% | -0.13% | 2.18x | 12.2 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 2 | WLD/USD | 0.2542 | 79.426 | 79.869 | +6.32% | -0.51% | 1.21x | 3.9 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10053 | 75.759 | 79.096 | +4.30% | +0.29% | 0.52x | 11.9 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | HYPE/USD | 66 | 64.670 | 62.399 | +1.27% | +0.34% | 1.06x | 3.0 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CC/USD | 0.08462 | 64.461 | 73.827 | +5.43% | -1.23% | 0.68x | 3.5 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | XBT/USD | 45400.8 | 54.693 | 61.258 | +0.90% | -0.08% | 0.38x | 0.0 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | DGAI/USD | 0.72541 | 54.615 | 53.019 | +2.97% | +0.08% | 1.12x | 22.6 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | ZEC/USD | 615.17 | 53.214 | 59.943 | +0.97% | +0.01% | 0.32x | 3.7 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CAP/USD | 0.096481 | 51.201 | 36.991 | +1.02% | -0.16% | 4.49x | 4.7 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 10 | GRASS/USD | 0.3101 | 46.903 | 52.559 | +5.66% | +0.00% | 0.43x | 38.8 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | WEAK 28/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4413 | 44.707 | 44.738 | +1.56% | +0.28% | 0.85x | 4.2 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XDC/USD | 0.0238 | 42.973 | 28.357 | +0.46% | +0.25% | 2.34x | 12.6 | 2026-12-22T10:28:11.807184+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ONDO/USD | 83.964 | 0.15508 | -0.13% | 2.18x |
| 2 | WLD/USD | 79.869 | 0.2542 | -0.51% | 1.21x |
| 3 | ALGO/USD | 79.096 | 0.10053 | +0.29% | 0.52x |
| 4 | CC/USD | 73.827 | 0.08462 | -1.23% | 0.68x |
| 5 | HYPE/USD | 62.399 | 66 | +0.34% | 1.06x |
| 6 | XBT/USD | 61.258 | 45400.8 | -0.08% | 0.38x |
| 7 | ZEC/USD | 59.943 | 615.17 | +0.01% | 0.32x |
| 8 | DGAI/USD | 53.019 | 0.72541 | +0.08% | 1.12x |
| 9 | GRASS/USD | 52.559 | 0.3101 | +0.00% | 0.43x |
| 10 | PEARL/USD | 44.738 | 1.4413 | +0.28% | 0.85x |
| 11 | CAP/USD | 36.991 | 0.096481 | -0.16% | 4.49x |
| 12 | XDC/USD | 28.357 | 0.0238 | +0.25% | 2.34x |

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

- Persisted scans: 5005; predictions: 48715; observations: 3024097.
- Matured sampled outcomes across 1/6/24/48h: 142700; gap abstentions: 48791. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51033426216 · **Generation:** 5005 · **Legacy run:** 51033426216
**Main quote time:** 2026-12-22T10:28:20.344296+00:00 · **Legacy report time:** 2026-12-22T10:29:12.095505+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15508 | 95.10 | -0.13% | 2.18x | STRONG 73/100 | HIGH 67/100 | Watch |
| 2 | WLD/USD | 0.2542 | 79.43 | -0.51% | 1.21x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 3 | ALGO/USD | 0.10053 | 75.76 | +0.29% | 0.52x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 4 | HYPE/USD ⭐ | 66 | 64.67 | +0.34% | 1.06x | STRONG 77/100 | HIGH 62/100 | Watch |
| 5 | CC/USD | 0.08462 | 64.46 | -1.23% | 0.68x | WEAK 37/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | XBT/USD | 45400.8 | 54.69 | -0.08% | 0.38x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | DGAI/USD ⭐ | 0.72541 | 54.61 | +0.08% | 1.12x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 8 | ZEC/USD | 615.17 | 53.21 | +0.01% | 0.32x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 9 | CAP/USD | 0.096481 | 51.20 | -0.16% | 4.49x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 10 | GRASS/USD | 0.3101 | 46.90 | +0.00% | 0.43x | WEAK 28/100 | EXTREME 87/100 | Do nothing |
| 11 | PEARL/USD | 1.4413 | 44.71 | +0.28% | 0.85x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 12 | XDC/USD | 0.0238 | 42.97 | +0.25% | 2.34x | STRONG 71/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.72491 | 65.64 | +0.08% | 1.12x | 41827 | MODERATE 63/100 | HIGH 68/100 | Watch |
| 2 | HYPE/USD ⭐ | 65.95 | 61.54 | +0.34% | 1.06x | 12777 | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | FUN/USD | 0.0087 | 60.62 | +0.12% | 9.03x | 4015 | MODERATE 60/100 | EXTREME 89/100 | Do nothing |

**Same-run overlap:** HYPE/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
