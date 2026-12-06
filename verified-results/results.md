# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T18:16:51.594090+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47684015231
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6a95d5f871979ab9d7fcbde11801e7ef9bb17d4e (atomic ledger/results publication)
**Ledger generation:** 3279 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 46365.1 | 105.625 | 99.989 | +7.76% | -0.21% | 1.67x | 0.0 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ADA/USD | 0.128981 | 100.813 | 92.074 | +5.67% | +0.13% | 1.81x | 5.3 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0491999 | 98.236 | 99.015 | +10.58% | +0.33% | 0.76x | 2.0 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 61.86 | 97.287 | 98.383 | +9.39% | -0.10% | 0.94x | 3.2 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1443.45 | 97.052 | 99.480 | +8.70% | +0.24% | 0.64x | 1.0 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TAO/USD | 155.6702 | 92.645 | 97.217 | +8.01% | -0.13% | 0.61x | 5.6 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | HYPE/USD | 61.7 | 91.470 | 88.778 | +5.06% | +0.37% | 1.08x | 3.2 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XRP/USD | 0.7726 | 90.313 | 88.668 | +4.82% | +0.08% | 1.12x | 0.1 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 9 | INJ/USD | 5.414 | 90.226 | 96.307 | +10.97% | -0.35% | 0.57x | 7.4 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LTC/USD | 34 | 88.248 | 90.274 | +5.46% | +0.71% | 0.44x | 5.9 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5914 | 86.467 | 92.087 | +5.42% | -0.22% | 0.55x | 1.7 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | UNI/USD | 4.0063 | 85.704 | 94.451 | +6.98% | -0.23% | 0.24x | 5.7 | 2026-12-06T18:16:45.333577+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46365.1 | -0.21% | 1.67x |
| 2 | ETH/USD | 99.480 | 1443.45 | +0.24% | 0.64x |
| 3 | XDG/USD | 99.015 | 0.0491999 | +0.33% | 0.76x |
| 4 | SOL/USD | 98.383 | 61.86 | -0.10% | 0.94x |
| 5 | TAO/USD | 97.217 | 155.6702 | -0.13% | 0.61x |
| 6 | INJ/USD | 96.307 | 5.414 | -0.35% | 0.57x |
| 7 | UNI/USD | 94.451 | 4.0063 | -0.23% | 0.24x |
| 8 | SUI/USD | 92.087 | 0.5914 | -0.22% | 0.55x |
| 9 | ADA/USD | 92.074 | 0.128981 | +0.13% | 1.81x |
| 10 | LTC/USD | 90.274 | 34 | +0.71% | 0.44x |
| 11 | HYPE/USD | 88.778 | 61.7 | +0.37% | 1.08x |
| 12 | XRP/USD | 88.668 | 0.7726 | +0.08% | 1.12x |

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

- Persisted scans: 3279; predictions: 30309; observations: 1988699.
- Matured sampled outcomes across 1/6/24/48h: 85199; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 570 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47684015231 · **Generation:** 3279 · **Legacy run:** 47684015231
**Main quote time:** 2026-12-06T18:16:51.594090+00:00 · **Legacy report time:** 2026-12-06T18:17:20.176542+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 46365.1 | 105.62 | -0.21% | 1.67x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | ADA/USD ⭐ | 0.128981 | 100.81 | +0.13% | 1.81x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD | 0.0491999 | 98.24 | +0.33% | 0.76x | STRONG 79/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 61.86 | 97.29 | -0.10% | 0.94x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1443.45 | 97.05 | +0.24% | 0.64x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 6 | TAO/USD | 155.6702 | 92.65 | -0.13% | 0.61x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 7 | HYPE/USD ⭐ | 61.7 | 91.47 | +0.37% | 1.08x | STRONG 91/100 | HIGH 62/100 | Watch |
| 8 | XRP/USD ⭐ | 0.7726 | 90.31 | +0.08% | 1.12x | STRONG 80/100 | HIGH 62/100 | Watch |
| 9 | INJ/USD | 5.414 | 90.23 | -0.35% | 0.57x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 10 | LTC/USD | 34 | 88.25 | +0.71% | 0.44x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5914 | 86.47 | -0.22% | 0.55x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 12 | UNI/USD | 4.0063 | 85.70 | -0.23% | 0.24x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.77291 | 99.45 | +0.08% | 1.12x | 50448 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD ⭐ | 61.73 | 98.21 | +0.37% | 1.08x | 29495 | STRONG 94/100 | HIGH 62/100 | Watch |
| 3 | ADA/USD ⭐ | 0.129021 | 93.72 | +0.13% | 1.81x | 13643 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ADA/USD, HYPE/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
