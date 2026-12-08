# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T21:49:26.009093+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48168609155
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eb9b5b36709b03feaa6d56a111a1cf8947867dd4 (atomic ledger/results publication)
**Ledger generation:** 3457 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 345.65 | 119.117 | 97.250 | +9.44% | +1.37% | 2.86x | 5.5 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.76e-06 | 91.111 | 77.689 | +4.74% | +0.43% | 2.13x | 5.3 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 59.44 | 87.339 | 73.428 | +2.87% | -0.22% | 2.52x | 3.4 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 765.24 | 76.200 | 77.735 | +3.46% | +0.30% | 0.70x | 3.0 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | BILL/USD | 0.004137 | 67.845 | 68.433 | +9.65% | -0.72% | 1.30x | 16.9 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | ANTS/USD | 0.2967 | 65.635 | 73.311 | +7.70% | -0.44% | 0.45x | 10.1 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | WEAK 33/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | SOL/USD | 59.9 | 62.999 | 63.641 | +1.35% | +0.15% | 0.86x | 1.7 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.9748 | 59.854 | 64.270 | +1.61% | -0.28% | 0.70x | 4.0 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0488097 | 57.776 | 58.879 | +0.56% | +0.04% | 0.87x | 0.0 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LTC/USD | 35.24 | 55.227 | 56.357 | +0.60% | +0.23% | 0.77x | 5.7 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XRP/USD | 0.79181 | 53.847 | 59.394 | +0.64% | +0.23% | 0.33x | 0.1 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRX/USD | 0.269047 | 48.258 | 44.398 | +1.19% | +0.05% | 1.36x | 1.0 | 2026-12-08T21:49:17.325555+00:00 | Not calibrated | MODERATE 59/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 97.250 | 345.65 | +1.37% | 2.86x |
| 2 | ZEC/USD | 77.735 | 765.24 | +0.30% | 0.70x |
| 3 | PEPE/USD | 77.689 | 3.76e-06 | +0.43% | 2.13x |
| 4 | HYPE/USD | 73.428 | 59.44 | -0.22% | 2.52x |
| 5 | ANTS/USD | 73.311 | 0.2967 | -0.44% | 0.45x |
| 6 | BILL/USD | 68.433 | 0.004137 | -0.72% | 1.30x |
| 7 | NEAR/USD | 64.270 | 2.9748 | -0.28% | 0.70x |
| 8 | SOL/USD | 63.641 | 59.9 | +0.15% | 0.86x |
| 9 | XRP/USD | 59.394 | 0.79181 | +0.23% | 0.33x |
| 10 | XDG/USD | 58.879 | 0.0488097 | +0.04% | 0.87x |
| 11 | LTC/USD | 56.357 | 35.24 | +0.23% | 0.77x |
| 12 | TRX/USD | 44.398 | 0.269047 | +0.05% | 1.36x |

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

- Persisted scans: 3457; predictions: 32399; observations: 2096145.
- Matured sampled outcomes across 1/6/24/48h: 91963; gap abstentions: 34962. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48168609155 · **Generation:** 3457 · **Legacy run:** 48168609155
**Main quote time:** 2026-12-08T21:49:26.009093+00:00 · **Legacy report time:** 2026-12-08T21:49:53.603829+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 345.65 | 119.12 | +1.37% | 2.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.76e-06 | 91.11 | +0.43% | 2.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD | 59.44 | 87.34 | -0.22% | 2.52x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 765.24 | 76.20 | +0.30% | 0.70x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 5 | BILL/USD | 0.004137 | 67.84 | -0.72% | 1.30x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 6 | ANTS/USD | 0.2967 | 65.64 | -0.44% | 0.45x | WEAK 33/100 | EXTREME 87/100 | Do nothing |
| 7 | SOL/USD | 59.9 | 63.00 | +0.15% | 0.86x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 8 | NEAR/USD | 2.9748 | 59.85 | -0.28% | 0.70x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0488097 | 57.78 | +0.04% | 0.87x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 10 | LTC/USD | 35.24 | 55.23 | +0.23% | 0.77x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 11 | XRP/USD | 0.79181 | 53.85 | +0.23% | 0.33x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRX/USD | 0.269047 | 48.26 | +0.05% | 1.36x | MODERATE 59/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 345.2 | 97.07 | +1.37% | 2.86x | 11489 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.759e-06 | 95.79 | +0.43% | 2.13x | 5676 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PROMPT/USD | 0.00708 | 78.95 | +1.83% | 1.71x | 5211 | STRONG 74/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** XMR/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
