# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T13:45:19.723716+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48980910733
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 374097c69b9411a23764b75db6687ba80c13eef5 (atomic ledger/results publication)
**Ledger generation:** 3905 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1468.06 | 79.132 | 64.272 | +1.33% | -0.03% | 2.61x | 0.1 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 47840.5 | 75.076 | 68.529 | +1.93% | +0.00% | 1.65x | 0.0 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 3 | PONS/USD | 0.1338 | 74.865 | 72.534 | +11.97% | +0.45% | 1.01x | 7.5 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ZEC/USD | 742.19 | 69.633 | 77.902 | +3.52% | -0.12% | 0.23x | 3.5 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | AVAX/USD | 5.801 | 68.777 | 54.895 | +2.13% | -0.22% | 5.08x | 1.7 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | HYPE/USD | 60.23 | 68.124 | 59.085 | +0.70% | +0.17% | 1.82x | 1.7 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XLM/USD | 0.124484 | 66.119 | 51.576 | +0.90% | -0.09% | 6.04x | 4.9 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | FLR/USD | 0.004247 | 64.028 | 65.976 | +5.83% | +0.21% | 0.70x | 11.8 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | ENA/USD | 0.0989 | 61.960 | 53.537 | +2.70% | -0.40% | 2.04x | 20.3 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | XDG/USD | 0.047766 | 61.036 | 45.875 | +1.03% | +0.03% | 4.92x | 0.0 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.78347 | 58.597 | 63.227 | +1.21% | -0.13% | 0.60x | 0.5 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SOL/USD | 57.94 | 58.278 | 62.079 | +1.13% | -0.09% | 0.66x | 1.7 | 2026-12-12T13:45:10.313250+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 77.902 | 742.19 | -0.12% | 0.23x |
| 2 | PONS/USD | 72.534 | 0.1338 | +0.45% | 1.01x |
| 3 | XBT/USD | 68.529 | 47840.5 | +0.00% | 1.65x |
| 4 | FLR/USD | 65.976 | 0.004247 | +0.21% | 0.70x |
| 5 | ETH/USD | 64.272 | 1468.06 | -0.03% | 2.61x |
| 6 | XRP/USD | 63.227 | 0.78347 | -0.13% | 0.60x |
| 7 | SOL/USD | 62.079 | 57.94 | -0.09% | 0.66x |
| 8 | HYPE/USD | 59.085 | 60.23 | +0.17% | 1.82x |
| 9 | AVAX/USD | 54.895 | 5.801 | -0.22% | 5.08x |
| 10 | ENA/USD | 53.537 | 0.0989 | -0.40% | 2.04x |
| 11 | XLM/USD | 51.576 | 0.124484 | -0.09% | 6.04x |
| 12 | XDG/USD | 45.875 | 0.047766 | +0.03% | 4.92x |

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

- Persisted scans: 3905; predictions: 37097; observations: 2363190.
- Matured sampled outcomes across 1/6/24/48h: 107480; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 825 (sampled only; not a success-rate estimate).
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

**Writer:** 48980910733 · **Generation:** 3905 · **Legacy run:** 48980910733
**Main quote time:** 2026-12-12T13:45:19.723716+00:00 · **Legacy report time:** 2026-12-12T13:45:55.632518+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1468.06 | 79.13 | -0.03% | 2.61x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 47840.5 | 75.08 | +0.00% | 1.65x | STRONG 73/100 | HIGH 55/100 | Watch |
| 3 | PONS/USD ⭐ | 0.1338 | 74.87 | +0.45% | 1.01x | STRONG 82/100 | VERY_HIGH 74/100 | Watch |
| 4 | ZEC/USD | 742.19 | 69.63 | -0.12% | 0.23x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | AVAX/USD | 5.801 | 68.78 | -0.22% | 5.08x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | HYPE/USD ⭐ | 60.23 | 68.12 | +0.17% | 1.82x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | XLM/USD | 0.124484 | 66.12 | -0.09% | 6.04x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | FLR/USD | 0.004247 | 64.03 | +0.21% | 0.70x | MODERATE 57/100 | EXTREME 88/100 | Do nothing |
| 9 | ENA/USD | 0.0989 | 61.96 | -0.40% | 2.04x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 10 | XDG/USD | 0.047766 | 61.04 | +0.03% | 4.92x | STRONG 76/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.78347 | 58.60 | -0.13% | 0.60x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SOL/USD | 57.94 | 58.28 | -0.09% | 0.66x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1338 | 72.19 | +0.45% | 1.01x | 4626 | STRONG 81/100 | VERY_HIGH 74/100 | Watch |
| 2 | HYPE/USD ⭐ | 60.25 | 61.29 | +0.17% | 1.82x | 10052 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PONS/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
