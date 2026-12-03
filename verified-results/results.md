# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T02:49:02.862634+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47022135347
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 7852eb78618fe1be6a28a0a537219552cdf9c6a3 (atomic ledger/results publication)
**Ledger generation:** 2808 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.92866 | 71.209 | 56.553 | +0.25% | -0.07% | 10.08x | 0.4 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0580005 | 62.970 | 47.981 | +0.47% | -0.00% | 5.70x | 0.2 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 59297.5 | 61.129 | 60.124 | +0.73% | -0.09% | 1.14x | 0.0 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.18 | 58.296 | 62.006 | +1.23% | +0.56% | 0.35x | 3.1 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ADA/USD | 0.144724 | 56.034 | 49.982 | +0.77% | +0.20% | 1.50x | 5.7 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 71.04 | 55.520 | 59.858 | +0.79% | +0.01% | 0.56x | 1.4 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ZEC/USD | 779.59 | 54.590 | 61.664 | +1.25% | +0.21% | 0.19x | 4.2 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1659.38 | 54.019 | 60.930 | +0.85% | -0.13% | 0.37x | 0.1 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TAO/USD | 183.2043 | 53.337 | 53.175 | +0.87% | -0.01% | 1.02x | 4.9 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6651 | 47.915 | 54.891 | +1.05% | +0.17% | 0.22x | 3.0 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XMR/USD | 391.15 | 45.309 | 56.413 | +0.66% | -0.50% | 0.14x | 6.4 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | MON/USD | 0.00916 | 43.652 | 49.830 | +1.22% | -0.65% | 0.71x | 10.9 | 2026-12-03T02:48:55.231901+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 62.006 | 3.18 | +0.56% | 0.35x |
| 2 | ZEC/USD | 61.664 | 779.59 | +0.21% | 0.19x |
| 3 | ETH/USD | 60.930 | 1659.38 | -0.13% | 0.37x |
| 4 | XBT/USD | 60.124 | 59297.5 | -0.09% | 1.14x |
| 5 | SOL/USD | 59.858 | 71.04 | +0.01% | 0.56x |
| 6 | XRP/USD | 56.553 | 0.92866 | -0.07% | 10.08x |
| 7 | XMR/USD | 56.413 | 391.15 | -0.50% | 0.14x |
| 8 | SUI/USD | 54.891 | 0.6651 | +0.17% | 0.22x |
| 9 | TAO/USD | 53.175 | 183.2043 | -0.01% | 1.02x |
| 10 | ADA/USD | 49.982 | 0.144724 | +0.20% | 1.50x |
| 11 | MON/USD | 49.830 | 0.00916 | -0.65% | 0.71x |
| 12 | XDG/USD | 47.981 | 0.0580005 | -0.00% | 5.70x |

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

- Persisted scans: 2808; predictions: 25737; observations: 1702969.
- Matured sampled outcomes across 1/6/24/48h: 71565; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 366 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47022135347 · **Generation:** 2808 · **Legacy run:** 47022135347
**Main quote time:** 2026-12-03T02:49:02.862634+00:00 · **Legacy report time:** 2026-12-03T02:49:45.436065+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.92866 | 71.21 | -0.07% | 10.08x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | XDG/USD | 0.0580005 | 62.97 | -0.00% | 5.70x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 59297.5 | 61.13 | -0.09% | 1.14x | WEAK 41/100 | HIGH 68/100 | Watch |
| 4 | NEAR/USD | 3.18 | 58.30 | +0.56% | 0.35x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 5 | ADA/USD ⭐ | 0.144724 | 56.03 | +0.20% | 1.50x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 71.04 | 55.52 | +0.01% | 0.56x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | ZEC/USD | 779.59 | 54.59 | +0.21% | 0.19x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1659.38 | 54.02 | -0.13% | 0.37x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TAO/USD | 183.2043 | 53.34 | -0.01% | 1.02x | WEAK 37/100 | HIGH 68/100 | Watch |
| 10 | SUI/USD | 0.6651 | 47.91 | +0.17% | 0.22x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 11 | XMR/USD | 391.15 | 45.31 | -0.50% | 0.14x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | MON/USD | 0.00916 | 43.65 | -0.65% | 0.71x | WEAK 22/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD | 1.4973 | 55.93 | +0.36% | 1.77x | 4442 | MODERATE 68/100 | HIGH 66/100 | Watch |
| 2 | ADA/USD ⭐ | 0.1448 | 48.90 | +0.20% | 1.50x | 7790 | STRONG 79/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
