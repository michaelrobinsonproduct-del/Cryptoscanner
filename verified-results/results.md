# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T08:16:47.989518+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47626843133
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d394ecb442a0610b65c1534666b867089f3d7513 (atomic ledger/results publication)
**Ledger generation:** 3218 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1397.7 | 104.954 | 91.371 | +5.26% | -0.28% | 3.10x | 0.9 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 58.98 | 96.358 | 83.384 | +4.30% | -0.41% | 3.06x | 3.4 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 3 | BCH/USD | 165.94 | 95.121 | 76.623 | +5.12% | +0.70% | 5.67x | 10.3 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | STRONG 98/100 | HIGH 61/100 | Consider small entry | WATCH |
| 4 | XDG/USD | 0.0458912 | 89.296 | 76.717 | +3.15% | -0.46% | 2.49x | 0.6 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | UNI/USD | 3.8449 | 85.644 | 71.629 | +2.67% | -0.20% | 2.94x | 4.2 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 6 | BNB/USD | 438.41 | 81.839 | 72.086 | +3.22% | -0.20% | 2.07x | 1.8 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5696 | 79.501 | 64.852 | +1.53% | -0.07% | 5.77x | 1.8 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XMR/USD | 269.13 | 78.256 | 86.029 | +8.73% | -0.75% | 0.60x | 27.9 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | WEAK 34/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | INJ/USD | 5.011 | 76.901 | 71.942 | +2.71% | +1.65% | 0.67x | 4.0 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | LINK/USD | 7.35706 | 75.749 | 61.345 | +1.18% | -0.12% | 17.44x | 3.9 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XRP/USD | 0.74594 | 73.918 | 63.012 | +1.20% | -0.20% | 2.19x | 0.8 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 12 | DRV/USD | 0.34896 | 72.150 | 72.898 | +5.88% | +0.09% | 0.88x | 9.2 | 2026-12-06T08:16:41.752220+00:00 | Not calibrated | MODERATE 56/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 91.371 | 1397.7 | -0.28% | 3.10x |
| 2 | XMR/USD | 86.029 | 269.13 | -0.75% | 0.60x |
| 3 | SOL/USD | 83.384 | 58.98 | -0.41% | 3.06x |
| 4 | XDG/USD | 76.717 | 0.0458912 | -0.46% | 2.49x |
| 5 | BCH/USD | 76.623 | 165.94 | +0.70% | 5.67x |
| 6 | DRV/USD | 72.898 | 0.34896 | +0.09% | 0.88x |
| 7 | BNB/USD | 72.086 | 438.41 | -0.20% | 2.07x |
| 8 | INJ/USD | 71.942 | 5.011 | +1.65% | 0.67x |
| 9 | UNI/USD | 71.629 | 3.8449 | -0.20% | 2.94x |
| 10 | SUI/USD | 64.852 | 0.5696 | -0.07% | 5.77x |
| 11 | XRP/USD | 63.012 | 0.74594 | -0.20% | 2.19x |
| 12 | LINK/USD | 61.345 | 7.35706 | -0.12% | 17.44x |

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

- Persisted scans: 3218; predictions: 29577; observations: 1951672.
- Matured sampled outcomes across 1/6/24/48h: 82858; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 502 (sampled only; not a success-rate estimate).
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

**Writer:** 47626843133 · **Generation:** 3218 · **Legacy run:** 47626843133
**Main quote time:** 2026-12-06T08:16:47.989518+00:00 · **Legacy report time:** 2026-12-06T08:17:22.507336+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1397.7 | 104.95 | -0.28% | 3.10x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 58.98 | 96.36 | -0.41% | 3.06x | STRONG 78/100 | HIGH 61/100 | Watch |
| 3 | BCH/USD ⭐ | 165.94 | 95.12 | +0.70% | 5.67x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | XDG/USD | 0.0458912 | 89.30 | -0.46% | 2.49x | STRONG 75/100 | HIGH 61/100 | Watch |
| 5 | UNI/USD | 3.8449 | 85.64 | -0.20% | 2.94x | STRONG 73/100 | HIGH 61/100 | Watch |
| 6 | BNB/USD | 438.41 | 81.84 | -0.20% | 2.07x | STRONG 71/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.5696 | 79.50 | -0.07% | 5.77x | STRONG 70/100 | HIGH 61/100 | Watch |
| 8 | XMR/USD | 269.13 | 78.26 | -0.75% | 0.60x | WEAK 34/100 | EXTREME 88/100 | Do nothing |
| 9 | INJ/USD | 5.011 | 76.90 | +1.65% | 0.67x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 10 | LINK/USD | 7.35706 | 75.75 | -0.12% | 17.44x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 11 | XRP/USD | 0.74594 | 73.92 | -0.20% | 2.19x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 12 | DRV/USD | 0.34896 | 72.15 | +0.09% | 0.88x | MODERATE 56/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD ⭐ | 166.21 | 89.69 | +0.70% | 5.67x | 8355 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
