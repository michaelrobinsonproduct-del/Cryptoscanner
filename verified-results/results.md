# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T00:25:50.698395+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47587139964
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6f22bbfa3504e4a758a9728a215d8ffe96fe8419 (atomic ledger/results publication)
**Ledger generation:** 3181 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HBAR/USD | 0.05482 | 79.701 | 73.306 | +3.01% | +2.19% | 0.55x | 5.5 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | SOL/USD | 57.02 | 73.522 | 59.941 | +0.83% | +0.55% | 2.08x | 1.8 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 251.39 | 71.368 | 62.134 | +1.56% | -0.56% | 2.20x | 7.6 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ETH/USD | 1334.65 | 68.858 | 58.526 | +0.51% | -0.01% | 2.04x | 0.1 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | INJ/USD | 4.918 | 67.958 | 57.540 | +0.80% | -0.30% | 2.19x | 6.1 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZEC/USD | 830.51 | 63.799 | 55.953 | +0.48% | -0.59% | 2.08x | 4.8 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | AVAX/USD | 5.39 | 59.174 | 56.759 | +0.80% | +0.06% | 1.21x | 7.4 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5633 | 59.002 | 56.983 | +0.41% | -0.39% | 1.40x | 1.8 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 9 | HYPE/USD | 59.26 | 58.925 | 59.629 | +0.90% | +0.37% | 0.74x | 3.4 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | DOT/USD | 0.5117 | 55.788 | 40.788 | +0.55% | +0.00% | 4.18x | 2.0 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0448124 | 55.712 | 59.870 | +0.72% | +0.13% | 0.52x | 0.4 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XLM/USD | 0.118559 | 54.873 | 59.823 | +1.03% | -0.16% | 0.59x | 4.7 | 2026-12-06T00:25:42.775159+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HBAR/USD | 73.306 | 0.05482 | +2.19% | 0.55x |
| 2 | XMR/USD | 62.134 | 251.39 | -0.56% | 2.20x |
| 3 | SOL/USD | 59.941 | 57.02 | +0.55% | 2.08x |
| 4 | XDG/USD | 59.870 | 0.0448124 | +0.13% | 0.52x |
| 5 | XLM/USD | 59.823 | 0.118559 | -0.16% | 0.59x |
| 6 | HYPE/USD | 59.629 | 59.26 | +0.37% | 0.74x |
| 7 | ETH/USD | 58.526 | 1334.65 | -0.01% | 2.04x |
| 8 | INJ/USD | 57.540 | 4.918 | -0.30% | 2.19x |
| 9 | SUI/USD | 56.983 | 0.5633 | -0.39% | 1.40x |
| 10 | AVAX/USD | 56.759 | 5.39 | +0.06% | 1.21x |
| 11 | ZEC/USD | 55.953 | 830.51 | -0.59% | 2.08x |
| 12 | DOT/USD | 40.788 | 0.5117 | +0.00% | 4.18x |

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

- Persisted scans: 3181; predictions: 29133; observations: 1929213.
- Matured sampled outcomes across 1/6/24/48h: 81212; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 439 (sampled only; not a success-rate estimate).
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

**Writer:** 47587139964 · **Generation:** 3181 · **Legacy run:** 47587139964
**Main quote time:** 2026-12-06T00:25:50.698395+00:00 · **Legacy report time:** 2026-12-06T00:26:17.123110+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD | 0.05482 | 79.70 | +2.19% | 0.55x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 2 | SOL/USD ⭐ | 57.02 | 73.52 | +0.55% | 2.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD | 251.39 | 71.37 | -0.56% | 2.20x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | ETH/USD | 1334.65 | 68.86 | -0.01% | 2.04x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | INJ/USD | 4.918 | 67.96 | -0.30% | 2.19x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | ZEC/USD | 830.51 | 63.80 | -0.59% | 2.08x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | AVAX/USD | 5.39 | 59.17 | +0.06% | 1.21x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 8 | SUI/USD | 0.5633 | 59.00 | -0.39% | 1.40x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 9 | HYPE/USD | 59.26 | 58.92 | +0.37% | 0.74x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | DOT/USD | 0.5117 | 55.79 | +0.00% | 4.18x | STRONG 73/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD | 0.0448124 | 55.71 | +0.13% | 0.52x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | XLM/USD | 0.118559 | 54.87 | -0.16% | 0.59x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 57.09 | 65.93 | +0.55% | 2.08x | 82286 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
