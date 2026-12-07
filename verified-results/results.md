# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T05:33:19.739250+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47756668550
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** b43bf845d91e36161e0e65772ac5987ed5ab7a54 (atomic ledger/results publication)
**Ledger generation:** 3347 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.465 | 92.277 | 75.165 | +4.26% | +0.42% | 30.08x | 4.1 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.647e-06 | 90.309 | 78.413 | +3.93% | +1.51% | 1.43x | 8.2 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XBT/USD | 47725.3 | 84.115 | 73.307 | +2.89% | +0.21% | 1.98x | 3.8 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SUI/USD | 0.5983 | 82.960 | 67.290 | +1.99% | +0.13% | 3.49x | 3.3 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0500281 | 82.183 | 68.123 | +2.10% | +0.15% | 2.33x | 3.2 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1486.71 | 79.216 | 81.395 | +3.91% | -0.24% | 0.90x | 2.0 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78484 | 77.256 | 68.659 | +2.03% | -0.00% | 1.86x | 1.1 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 61.86 | 76.754 | 62.319 | +1.16% | -0.11% | 3.62x | 1.6 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XLM/USD | 0.12089 | 70.376 | 59.884 | +1.03% | +0.17% | 1.97x | 4.6 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LTC/USD | 35.76 | 65.241 | 71.200 | +3.11% | +0.20% | 0.31x | 11.2 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ONDO/USD | 0.23542 | 64.520 | 48.026 | +2.00% | +0.30% | 6.18x | 0.4 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | STRONG 87/100 | HIGH 60/100 | Watch | WATCH |
| 12 | ADA/USD | 0.131513 | 62.828 | 66.469 | +2.04% | +0.74% | 0.26x | 5.6 | 2026-12-07T05:33:11.091708+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 81.395 | 1486.71 | -0.24% | 0.90x |
| 2 | PEPE/USD | 78.413 | 3.647e-06 | +1.51% | 1.43x |
| 3 | VVV/USD | 75.165 | 24.465 | +0.42% | 30.08x |
| 4 | XBT/USD | 73.307 | 47725.3 | +0.21% | 1.98x |
| 5 | LTC/USD | 71.200 | 35.76 | +0.20% | 0.31x |
| 6 | XRP/USD | 68.659 | 0.78484 | -0.00% | 1.86x |
| 7 | XDG/USD | 68.123 | 0.0500281 | +0.15% | 2.33x |
| 8 | SUI/USD | 67.290 | 0.5983 | +0.13% | 3.49x |
| 9 | ADA/USD | 66.469 | 0.131513 | +0.74% | 0.26x |
| 10 | SOL/USD | 62.319 | 61.86 | -0.11% | 3.62x |
| 11 | XLM/USD | 59.884 | 0.12089 | +0.17% | 1.97x |
| 12 | ONDO/USD | 48.026 | 0.23542 | +0.30% | 6.18x |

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

- Persisted scans: 3347; predictions: 31088; observations: 2030040.
- Matured sampled outcomes across 1/6/24/48h: 87894; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47756668550 · **Generation:** 3347 · **Legacy run:** 47756668550
**Main quote time:** 2026-12-07T05:33:19.739250+00:00 · **Legacy report time:** 2026-12-07T05:34:01.163163+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.465 | 92.28 | +0.42% | 30.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.647e-06 | 90.31 | +1.51% | 1.43x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 47725.3 | 84.11 | +0.21% | 1.98x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | SUI/USD ⭐ | 0.5983 | 82.96 | +0.13% | 3.49x | STRONG 96/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0500281 | 82.18 | +0.15% | 2.33x | STRONG 96/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1486.71 | 79.22 | -0.24% | 0.90x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 7 | XRP/USD | 0.78484 | 77.26 | -0.00% | 1.86x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 61.86 | 76.75 | -0.11% | 3.62x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 9 | XLM/USD | 0.12089 | 70.38 | +0.17% | 1.97x | STRONG 70/100 | HIGH 55/100 | Watch |
| 10 | LTC/USD | 35.76 | 65.24 | +0.20% | 0.31x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 11 | ONDO/USD | 0.23542 | 64.52 | +0.30% | 6.18x | STRONG 87/100 | HIGH 60/100 | Watch |
| 12 | ADA/USD | 0.131513 | 62.83 | +0.74% | 0.26x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47694.6 | 90.34 | +0.21% | 1.98x | 190160 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.44 | 89.71 | +0.42% | 30.08x | 8001 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.622e-06 | 81.91 | +1.51% | 1.43x | 10788 | STRONG 96/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5972 | 75.38 | +0.13% | 3.49x | 11411 | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0499866 | 74.79 | +0.15% | 2.33x | 15155 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, PEPE/USD, XBT/USD, SUI/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
