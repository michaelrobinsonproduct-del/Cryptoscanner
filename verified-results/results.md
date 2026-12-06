# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T01:25:38.149852+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47592487666
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** b9354387db1647e643260366c89eff77c3de324a (atomic ledger/results publication)
**Ledger generation:** 3185 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06935 | 110.224 | 83.420 | +9.16% | +4.74% | 1.31x | 33.2 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | STRONG 85/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | SOL/USD | 58.13 | 86.988 | 73.698 | +2.79% | +1.38% | 1.64x | 1.7 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 59.45 | 81.555 | 62.741 | +1.23% | +0.76% | 2.67x | 1.7 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | PEPE/USD | 3.053e-06 | 78.444 | 61.629 | +1.56% | +0.36% | 5.95x | 3.3 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XMR/USD | 254.71 | 77.435 | 72.362 | +2.90% | +1.75% | 0.63x | 5.9 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 43503.6 | 70.925 | 62.729 | +1.11% | +1.26% | 1.19x | 0.0 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1349 | 68.581 | 65.720 | +1.59% | +1.43% | 0.57x | 0.8 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ZEC/USD | 842.93 | 67.564 | 62.236 | +1.98% | +1.96% | 0.55x | 13.3 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XRP/USD | 0.7446 | 66.467 | 61.537 | +1.02% | +1.21% | 0.89x | 1.2 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LTC/USD | 32.44 | 66.420 | 57.802 | +0.62% | +0.97% | 1.38x | 3.1 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 11 | SUI/USD | 0.568 | 66.244 | 61.974 | +1.25% | +1.07% | 0.89x | 3.5 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 12 | VVV/USD | 24.035 | 64.522 | 63.289 | +1.93% | +1.64% | 0.30x | 10.4 | 2026-12-06T01:25:30.850906+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 83.420 | 0.06935 | +4.74% | 1.31x |
| 2 | SOL/USD | 73.698 | 58.13 | +1.38% | 1.64x |
| 3 | XMR/USD | 72.362 | 254.71 | +1.75% | 0.63x |
| 4 | ETH/USD | 65.720 | 1349 | +1.43% | 0.57x |
| 5 | VVV/USD | 63.289 | 24.035 | +1.64% | 0.30x |
| 6 | HYPE/USD | 62.741 | 59.45 | +0.76% | 2.67x |
| 7 | XBT/USD | 62.729 | 43503.6 | +1.26% | 1.19x |
| 8 | ZEC/USD | 62.236 | 842.93 | +1.96% | 0.55x |
| 9 | SUI/USD | 61.974 | 0.568 | +1.07% | 0.89x |
| 10 | PEPE/USD | 61.629 | 3.053e-06 | +0.36% | 5.95x |
| 11 | XRP/USD | 61.537 | 0.7446 | +1.21% | 0.89x |
| 12 | LTC/USD | 57.802 | 32.44 | +0.97% | 1.38x |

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

- Persisted scans: 3185; predictions: 29181; observations: 1931641.
- Matured sampled outcomes across 1/6/24/48h: 81433; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 446 (sampled only; not a success-rate estimate).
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

**Writer:** 47592487666 · **Generation:** 3185 · **Legacy run:** 47592487666
**Main quote time:** 2026-12-06T01:25:38.149852+00:00 · **Legacy report time:** 2026-12-06T01:26:03.229837+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06935 | 110.22 | +4.74% | 1.31x | STRONG 95/100 | VERY_HIGH 77/100 | Watch |
| 2 | SOL/USD ⭐ | 58.13 | 86.99 | +1.38% | 1.64x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 59.45 | 81.55 | +0.76% | 2.67x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | PEPE/USD | 3.053e-06 | 78.44 | +0.36% | 5.95x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | XMR/USD | 254.71 | 77.44 | +1.75% | 0.63x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD ⭐ | 43503.6 | 70.92 | +1.26% | 1.19x | STRONG 80/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1349 | 68.58 | +1.43% | 0.57x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 8 | ZEC/USD | 842.93 | 67.56 | +1.96% | 0.55x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 9 | XRP/USD | 0.7446 | 66.47 | +1.21% | 0.89x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 10 | LTC/USD | 32.44 | 66.42 | +0.97% | 1.38x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | SUI/USD | 0.568 | 66.24 | +1.07% | 0.89x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 12 | VVV/USD | 24.035 | 64.52 | +1.64% | 0.30x | MODERATE 57/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06955 | 94.24 | +4.74% | 1.31x | 24315 | STRONG 87/100 | VERY_HIGH 77/100 | Watch |
| 2 | SOL/USD ⭐ | 58.05 | 87.08 | +1.38% | 1.64x | 80426 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD | 0.0451189 | 72.52 | +1.01% | 2.20x | 28110 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 59.45 | 68.95 | +0.76% | 2.67x | 60904 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 43494.4 | 65.92 | +1.26% | 1.19x | 347297 | STRONG 78/100 | HIGH 62/100 | Watch |

**Same-run overlap:** STRK/USD, SOL/USD, HYPE/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
