# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T18:40:47.519374+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47554524985
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c28c5fd495088906b41ea23e541d409d5307948d (atomic ledger/results publication)
**Ledger generation:** 3155 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 2.967e-06 | 87.886 | 96.627 | +6.69% | -0.90% | 0.58x | 6.7 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | VVV/USD | 23.715 | 84.019 | 96.840 | +9.70% | -1.23% | 0.33x | 6.3 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | XLM/USD | 0.108149 | 77.064 | 83.490 | +4.25% | -1.21% | 0.96x | 2.5 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 4 | TRUMP/USD | 0.7351 | 72.185 | 78.777 | +6.66% | -1.04% | 0.86x | 5.4 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 2.9885 | 70.941 | 70.143 | +7.88% | +1.82% | 0.17x | 15.8 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04563 | 69.001 | 78.409 | +3.66% | -1.08% | 0.60x | 4.4 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | ASTER/USD | 0.37898 | 67.474 | 80.920 | +11.32% | -1.07% | 0.19x | 10.8 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | WEAK 34/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.0875 | 61.426 | 69.874 | +2.94% | -1.58% | 0.94x | 11.4 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 9 | CT/USD | 0.1372 | 57.907 | 66.077 | +10.56% | -0.44% | 0.40x | 21.9 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | WEAK 24/100 | EXTREME 93/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.06506 | 54.676 | 52.670 | +0.79% | -0.90% | 1.65x | 6.1 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 11 | AUD/USD | 0.65815 | 51.564 | 55.940 | +0.30% | +0.04% | 0.54x | 2.3 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LIGHTER/USD | 2.105 | 48.818 | 50.742 | +2.23% | +0.05% | 0.78x | 19.0 | 2026-12-05T18:40:38.921979+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.840 | 23.715 | -1.23% | 0.33x |
| 2 | PEPE/USD | 96.627 | 2.967e-06 | -0.90% | 0.58x |
| 3 | XLM/USD | 83.490 | 0.108149 | -1.21% | 0.96x |
| 4 | ASTER/USD | 80.920 | 0.37898 | -1.07% | 0.19x |
| 5 | TRUMP/USD | 78.777 | 0.7351 | -1.04% | 0.86x |
| 6 | HBAR/USD | 78.409 | 0.04563 | -1.08% | 0.60x |
| 7 | PIEVERSE/USD | 70.143 | 2.9885 | +1.82% | 0.17x |
| 8 | ENA/USD | 69.874 | 0.0875 | -1.58% | 0.94x |
| 9 | CT/USD | 66.077 | 0.1372 | -0.44% | 0.40x |
| 10 | AUD/USD | 55.940 | 0.65815 | +0.04% | 0.54x |
| 11 | CC/USD | 52.670 | 0.06506 | -0.90% | 1.65x |
| 12 | LIGHTER/USD | 50.742 | 2.105 | +0.05% | 0.78x |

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

- Persisted scans: 3155; predictions: 28825; observations: 1913431.
- Matured sampled outcomes across 1/6/24/48h: 80035; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 426 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47554524985 · **Generation:** 3155 · **Legacy run:** 47554524985
**Main quote time:** 2026-12-05T18:40:47.519374+00:00 · **Legacy report time:** 2026-12-05T18:41:23.960684+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 2.967e-06 | 87.89 | -0.90% | 0.58x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 2 | VVV/USD | 23.715 | 84.02 | -1.23% | 0.33x | MODERATE 47/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | XLM/USD | 0.108149 | 77.06 | -1.21% | 0.96x | WEAK 44/100 | VERY_HIGH 72/100 | Do nothing |
| 4 | TRUMP/USD | 0.7351 | 72.18 | -1.04% | 0.86x | WEAK 41/100 | VERY_HIGH 77/100 | Watch |
| 5 | PIEVERSE/USD | 2.9885 | 70.94 | +1.82% | 0.17x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 6 | HBAR/USD | 0.04563 | 69.00 | -1.08% | 0.60x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |
| 7 | ASTER/USD | 0.37898 | 67.47 | -1.07% | 0.19x | WEAK 34/100 | EXTREME 86/100 | Do nothing |
| 8 | ENA/USD | 0.0875 | 61.43 | -1.58% | 0.94x | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing |
| 9 | CT/USD | 0.1372 | 57.91 | -0.44% | 0.40x | WEAK 24/100 | EXTREME 93/100 | Do nothing |
| 10 | CC/USD | 0.06506 | 54.68 | -0.90% | 1.65x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 11 | AUD/USD | 0.65815 | 51.56 | +0.04% | 0.54x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | LIGHTER/USD | 2.105 | 48.82 | +0.05% | 0.78x | WEAK 39/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TON/USD | 0.771 | 79.97 | +0.13% | 1.74x | 7416 | MODERATE 65/100 | HIGH 67/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
