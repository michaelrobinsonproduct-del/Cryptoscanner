# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-17T10:00:52.493747+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50025510235
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 232274dc2f446db74980cec12f97f724bb2c37bb (atomic ledger/results publication)
**Ledger generation:** 4481 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ADA/USD | 0.126376 | 98.041 | 85.150 | +4.92% | -0.23% | 2.41x | 8.6 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 358.65 | 97.581 | 78.463 | +4.38% | +0.82% | 4.88x | 12.5 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | STRONG 99/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 26.36 | 96.542 | 82.224 | +6.62% | -0.14% | 8.87x | 24.3 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | XLM/USD | 0.117787 | 93.747 | 78.972 | +3.85% | -0.04% | 2.83x | 5.9 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 5 | AAVE/USD | 92.66 | 91.994 | 91.663 | +7.37% | +0.66% | 0.70x | 4.3 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | HYPE/USD | 65.38 | 89.276 | 74.506 | +2.90% | -0.05% | 3.14x | 1.5 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | LINK/USD | 7.42577 | 86.930 | 96.984 | +6.75% | -0.06% | 0.02x | 6.0 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5589 | 86.841 | 73.181 | +4.72% | -0.27% | 20.26x | 3.6 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1098 | 86.487 | 92.366 | +7.33% | +0.00% | 0.41x | 9.1 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5528 | 85.115 | 87.314 | +4.92% | -0.20% | 0.88x | 3.6 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 11 | FARTCOIN/USD | 0.06866 | 81.320 | 78.829 | +9.24% | +0.13% | 1.18x | 16.0 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | MODERATE 61/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ETH/USD | 1406.4 | 77.584 | 79.481 | +3.50% | -0.24% | 0.93x | 0.1 | 2026-12-17T10:00:44.795133+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LINK/USD | 96.984 | 7.42577 | -0.06% | 0.02x |
| 2 | ENA/USD | 92.366 | 0.1098 | +0.00% | 0.41x |
| 3 | AAVE/USD | 91.663 | 92.66 | +0.66% | 0.70x |
| 4 | SUI/USD | 87.314 | 0.5528 | -0.20% | 0.88x |
| 5 | ADA/USD | 85.150 | 0.126376 | -0.23% | 2.41x |
| 6 | VVV/USD | 82.224 | 26.36 | -0.14% | 8.87x |
| 7 | ETH/USD | 79.481 | 1406.4 | -0.24% | 0.93x |
| 8 | XLM/USD | 78.972 | 0.117787 | -0.04% | 2.83x |
| 9 | FARTCOIN/USD | 78.829 | 0.06866 | +0.13% | 1.18x |
| 10 | XMR/USD | 78.463 | 358.65 | +0.82% | 4.88x |
| 11 | HYPE/USD | 74.506 | 65.38 | -0.05% | 3.14x |
| 12 | DOT/USD | 73.181 | 0.5589 | -0.27% | 20.26x |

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

- Persisted scans: 4481; predictions: 43644; observations: 2708740.
- Matured sampled outcomes across 1/6/24/48h: 128703; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 983 (sampled only; not a success-rate estimate).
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

**Writer:** 50025510235 · **Generation:** 4481 · **Legacy run:** 50025510235
**Main quote time:** 2026-12-17T10:00:52.493747+00:00 · **Legacy report time:** 2026-12-17T10:01:23.655186+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD | 0.126376 | 98.04 | -0.23% | 2.41x | STRONG 79/100 | HIGH 61/100 | Watch |
| 2 | XMR/USD ⭐ | 358.65 | 97.58 | +0.82% | 4.88x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | VVV/USD | 26.36 | 96.54 | -0.14% | 8.87x | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |
| 4 | XLM/USD | 0.117787 | 93.75 | -0.04% | 2.83x | STRONG 77/100 | HIGH 61/100 | Watch |
| 5 | AAVE/USD | 92.66 | 91.99 | +0.66% | 0.70x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 6 | HYPE/USD | 65.38 | 89.28 | -0.05% | 3.14x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | LINK/USD | 7.42577 | 86.93 | -0.06% | 0.02x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 8 | DOT/USD | 0.5589 | 86.84 | -0.27% | 20.26x | STRONG 73/100 | HIGH 61/100 | Watch |
| 9 | ENA/USD | 0.1098 | 86.49 | +0.00% | 0.41x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 10 | SUI/USD | 0.5528 | 85.11 | -0.20% | 0.88x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 11 | FARTCOIN/USD | 0.06866 | 81.32 | +0.13% | 1.18x | MODERATE 61/100 | HIGH 68/100 | Watch |
| 12 | ETH/USD | 1406.4 | 77.58 | -0.24% | 0.93x | WEAK 44/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 358.59 | 94.88 | +0.82% | 4.88x | 10602 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
