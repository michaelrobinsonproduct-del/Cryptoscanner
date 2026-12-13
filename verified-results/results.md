# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T12:05:21.037294+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49106792273
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1573e1f0643aceb040026b65900b278c50fc8507 (atomic ledger/results publication)
**Ledger generation:** 4002 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 60.7 | 78.168 | 69.789 | +2.38% | -0.12% | 1.90x | 3.3 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 2 | UNI/USD | 3.92 | 73.798 | 61.383 | +3.53% | -0.52% | 9.22x | 6.1 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1471.29 | 72.811 | 61.584 | +0.95% | -0.19% | 2.22x | 0.1 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78123 | 72.279 | 58.008 | +0.52% | -0.15% | 7.60x | 1.3 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 719.25 | 65.944 | 59.252 | +0.74% | +0.17% | 1.59x | 1.8 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.86114 | 63.941 | 66.337 | +4.25% | -0.33% | 0.92x | 16.5 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 7 | XLM/USD | 0.124681 | 63.657 | 51.404 | +1.44% | +0.10% | 2.17x | 3.0 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 8 | SOL/USD | 57.38 | 55.851 | 56.812 | +0.51% | -0.19% | 1.00x | 3.5 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.274816 | 53.925 | 39.390 | +0.76% | -0.09% | 3.65x | 3.2 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 10 | LINK/USD | 7.20159 | 50.469 | 49.795 | +1.05% | -0.28% | 1.21x | 2.7 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.795 | 46.102 | 42.799 | +1.36% | -0.94% | 1.80x | 3.5 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 12 | PENGU/USD | 0.00323 | 25.690 | 36.666 | +0.97% | -0.40% | 0.10x | 3.1 | 2026-12-13T12:05:11.999617+00:00 | Not calibrated | WEAK 18/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 69.789 | 60.7 | -0.12% | 1.90x |
| 2 | DGAI/USD | 66.337 | 0.86114 | -0.33% | 0.92x |
| 3 | ETH/USD | 61.584 | 1471.29 | -0.19% | 2.22x |
| 4 | UNI/USD | 61.383 | 3.92 | -0.52% | 9.22x |
| 5 | ZEC/USD | 59.252 | 719.25 | +0.17% | 1.59x |
| 6 | XRP/USD | 58.008 | 0.78123 | -0.15% | 7.60x |
| 7 | SOL/USD | 56.812 | 57.38 | -0.19% | 1.00x |
| 8 | XLM/USD | 51.404 | 0.124681 | +0.10% | 2.17x |
| 9 | LINK/USD | 49.795 | 7.20159 | -0.28% | 1.21x |
| 10 | AVAX/USD | 42.799 | 5.795 | -0.94% | 1.80x |
| 11 | TRX/USD | 39.390 | 0.274816 | -0.09% | 3.65x |
| 12 | PENGU/USD | 36.666 | 0.00323 | -0.40% | 0.10x |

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

- Persisted scans: 4002; predictions: 38252; observations: 2421560.
- Matured sampled outcomes across 1/6/24/48h: 112135; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 943 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49106792273 · **Generation:** 4002 · **Legacy run:** 49106792273
**Main quote time:** 2026-12-13T12:05:21.037294+00:00 · **Legacy report time:** 2026-12-13T12:06:00.560619+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 60.7 | 78.17 | -0.12% | 1.90x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 2 | UNI/USD | 3.92 | 73.80 | -0.52% | 9.22x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1471.29 | 72.81 | -0.19% | 2.22x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.78123 | 72.28 | -0.15% | 7.60x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | ZEC/USD | 719.25 | 65.94 | +0.17% | 1.59x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 6 | DGAI/USD | 0.86114 | 63.94 | -0.33% | 0.92x | WEAK 32/100 | VERY_HIGH 74/100 | Do nothing |
| 7 | XLM/USD ⭐ | 0.124681 | 63.66 | +0.10% | 2.17x | STRONG 87/100 | HIGH 55/100 | Watch |
| 8 | SOL/USD | 57.38 | 55.85 | -0.19% | 1.00x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 9 | TRX/USD | 0.274816 | 53.92 | -0.09% | 3.65x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 10 | LINK/USD | 7.20159 | 50.47 | -0.28% | 1.21x | WEAK 35/100 | HIGH 68/100 | Watch |
| 11 | AVAX/USD | 5.795 | 46.10 | -0.94% | 1.80x | WEAK 43/100 | HIGH 66/100 | Watch |
| 12 | PENGU/USD | 0.00323 | 25.69 | -0.40% | 0.10x | WEAK 18/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.1294 | 72.10 | +0.46% | 1.91x | 2874 | STRONG 71/100 | VERY_HIGH 72/100 | Watch |
| 2 | XLM/USD ⭐ | 0.124703 | 61.57 | +0.10% | 2.17x | 6229 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
