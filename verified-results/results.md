# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T01:22:24.259916+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47460020883
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9bdf2faa24ca187f1d4174080f696048670dd32d (atomic ledger/results publication)
**Ledger generation:** 3065 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 604; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03487 | 110.761 | 94.263 | +8.66% | +3.10% | 1.10x | 11.5 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | STRONG 80/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | PAXG/USD | 3764.74 | 72.087 | 56.911 | +0.41% | +0.04% | 5.01x | 1.9 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LTC/USD | 33.86 | 72.026 | 55.144 | +0.65% | +1.08% | 2.15x | 8.9 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ASTER/USD | 0.34601 | 51.278 | 43.517 | +1.63% | +1.96% | 0.80x | 11.3 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.82335 | 50.846 | 44.357 | +2.47% | +0.93% | 1.18x | 33.8 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | TON/USD | 0.694 | 46.272 | 39.514 | +1.02% | +2.36% | 0.50x | 14.4 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XAUT/USD | 3761.1 | 45.318 | 47.298 | +0.37% | +0.03% | 0.78x | 0.3 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SKY/USD | 0.04131 | 44.992 | 50.842 | +3.27% | +0.10% | 0.37x | 12.1 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.07 | 35.861 | 35.393 | +0.53% | +0.00% | 1.05x | 19.4 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDC/USD | 0.0237 | 31.792 | 35.034 | +0.34% | +0.25% | 0.55x | 16.9 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | BILL/USD | 0.003198 | 25.580 | 30.434 | +0.57% | -0.22% | 0.62x | 12.5 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | WEAK 13/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | ZRO/USD | 0.704 | 24.580 | 31.176 | +0.28% | -0.56% | 0.62x | 28.4 | 2026-12-05T01:22:18.409708+00:00 | Not calibrated | WEAK 7/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 94.263 | 0.03487 | +3.10% | 1.10x |
| 2 | PAXG/USD | 56.911 | 3764.74 | +0.04% | 5.01x |
| 3 | LTC/USD | 55.144 | 33.86 | +1.08% | 2.15x |
| 4 | SKY/USD | 50.842 | 0.04131 | +0.10% | 0.37x |
| 5 | XAUT/USD | 47.298 | 3761.1 | +0.03% | 0.78x |
| 6 | DGAI/USD | 44.357 | 0.82335 | +0.93% | 1.18x |
| 7 | ASTER/USD | 43.517 | 0.34601 | +1.96% | 0.80x |
| 8 | TON/USD | 39.514 | 0.694 | +2.36% | 0.50x |
| 9 | LIGHTER/USD | 35.393 | 2.07 | +0.00% | 1.05x |
| 10 | XDC/USD | 35.034 | 0.0237 | +0.25% | 0.55x |
| 11 | ZRO/USD | 31.176 | 0.704 | -0.56% | 0.62x |
| 12 | BILL/USD | 30.434 | 0.003198 | -0.22% | 0.62x |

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

- Persisted scans: 3065; predictions: 27821; observations: 1858861.
- Matured sampled outcomes across 1/6/24/48h: 76991; gap abstentions: 30713. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47460020883 · **Generation:** 3065 · **Legacy run:** 47460020883
**Main quote time:** 2026-12-05T01:22:24.259916+00:00 · **Legacy report time:** 2026-12-05T01:22:49.626238+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03487 | 110.76 | +3.10% | 1.10x | STRONG 90/100 | VERY_HIGH 78/100 | Watch |
| 2 | PAXG/USD | 3764.74 | 72.09 | +0.04% | 5.01x | STRONG 81/100 | HIGH 55/100 | Watch |
| 3 | LTC/USD ⭐ | 33.86 | 72.03 | +1.08% | 2.15x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ASTER/USD | 0.34601 | 51.28 | +1.96% | 0.80x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 5 | DGAI/USD | 0.82335 | 50.85 | +0.93% | 1.18x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 6 | TON/USD | 0.694 | 46.27 | +2.36% | 0.50x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 7 | XAUT/USD | 3761.1 | 45.32 | +0.03% | 0.78x | WEAK 43/100 | HIGH 62/100 | Watch |
| 8 | SKY/USD | 0.04131 | 44.99 | +0.10% | 0.37x | WEAK 37/100 | VERY_HIGH 81/100 | Watch |
| 9 | LIGHTER/USD | 2.07 | 35.86 | +0.00% | 1.05x | WEAK 38/100 | HIGH 68/100 | Watch |
| 10 | XDC/USD | 0.0237 | 31.79 | +0.25% | 0.55x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 11 | BILL/USD | 0.003198 | 25.58 | -0.22% | 0.62x | WEAK 13/100 | EXTREME 87/100 | Do nothing |
| 12 | ZRO/USD | 0.704 | 24.58 | -0.56% | 0.62x | WEAK 7/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.03492 | 93.40 | +3.10% | 1.10x | 17111 | STRONG 92/100 | VERY_HIGH 72/100 | Watch |
| 2 | LTC/USD ⭐ | 33.84 | 61.05 | +1.08% | 2.15x | 25160 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** STRK/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
