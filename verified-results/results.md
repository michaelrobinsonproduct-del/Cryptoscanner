# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T14:50:23.038511+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49123295338
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 91a408d9247444a147bb7139ca59b44b6aa6f471 (atomic ledger/results publication)
**Ledger generation:** 4014 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 3.9351 | 82.694 | 66.267 | +3.92% | +0.29% | 3.09x | 2.3 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | LIGHTER/USD | 2.131 | 81.862 | 68.732 | +7.03% | -0.37% | 11.13x | 18.8 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | HYPE/USD | 61.42 | 74.131 | 78.519 | +3.59% | -0.31% | 0.72x | 3.3 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ETH/USD | 1480.36 | 73.670 | 65.940 | +1.57% | -0.02% | 1.78x | 0.1 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78343 | 72.358 | 59.480 | +0.80% | -0.15% | 2.36x | 2.3 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 4.7381 | 71.958 | 72.888 | +11.01% | +0.00% | 0.91x | 10.3 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.86147 | 63.430 | 66.136 | +4.29% | -0.68% | 1.07x | 17.4 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | ZEC/USD | 726.84 | 62.395 | 65.465 | +1.80% | -0.21% | 0.80x | 4.3 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | KAS/USD | 0.02445 | 61.555 | 70.415 | +9.74% | -0.77% | 0.50x | 24.5 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | SOL/USD | 57.54 | 59.948 | 59.648 | +0.79% | +0.10% | 0.98x | 1.7 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 11 | LINK/USD | 7.22247 | 58.945 | 46.305 | +1.34% | -0.13% | 2.33x | 2.3 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.5083 | 56.862 | 62.741 | +1.42% | -0.25% | 0.54x | 4.4 | 2026-12-13T14:50:16.786997+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 78.519 | 61.42 | -0.31% | 0.72x |
| 2 | PIEVERSE/USD | 72.888 | 4.7381 | +0.00% | 0.91x |
| 3 | KAS/USD | 70.415 | 0.02445 | -0.77% | 0.50x |
| 4 | LIGHTER/USD | 68.732 | 2.131 | -0.37% | 11.13x |
| 5 | UNI/USD | 66.267 | 3.9351 | +0.29% | 3.09x |
| 6 | DGAI/USD | 66.136 | 0.86147 | -0.68% | 1.07x |
| 7 | ETH/USD | 65.940 | 1480.36 | -0.02% | 1.78x |
| 8 | ZEC/USD | 65.465 | 726.84 | -0.21% | 0.80x |
| 9 | NEAR/USD | 62.741 | 2.5083 | -0.25% | 0.54x |
| 10 | SOL/USD | 59.648 | 57.54 | +0.10% | 0.98x |
| 11 | XRP/USD | 59.480 | 0.78343 | -0.15% | 2.36x |
| 12 | LINK/USD | 46.305 | 7.22247 | -0.13% | 2.33x |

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

- Persisted scans: 4014; predictions: 38396; observations: 2428784.
- Matured sampled outcomes across 1/6/24/48h: 112723; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 955 (sampled only; not a success-rate estimate).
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

**Writer:** 49123295338 · **Generation:** 4014 · **Legacy run:** 49123295338
**Main quote time:** 2026-12-13T14:50:23.038511+00:00 · **Legacy report time:** 2026-12-13T14:50:57.890407+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.9351 | 82.69 | +0.29% | 3.09x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LIGHTER/USD | 2.131 | 81.86 | -0.37% | 11.13x | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |
| 3 | HYPE/USD | 61.42 | 74.13 | -0.31% | 0.72x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 4 | ETH/USD | 1480.36 | 73.67 | -0.02% | 1.78x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | XRP/USD | 0.78343 | 72.36 | -0.15% | 2.36x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | PIEVERSE/USD | 4.7381 | 71.96 | +0.00% | 0.91x | MODERATE 51/100 | VERY_HIGH 73/100 | Watch |
| 7 | DGAI/USD | 0.86147 | 63.43 | -0.68% | 1.07x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 8 | ZEC/USD | 726.84 | 62.39 | -0.21% | 0.80x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | KAS/USD | 0.02445 | 61.56 | -0.77% | 0.50x | WEAK 26/100 | EXTREME 88/100 | Do nothing |
| 10 | SOL/USD | 57.54 | 59.95 | +0.10% | 0.98x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 11 | LINK/USD | 7.22247 | 58.94 | -0.13% | 2.33x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 12 | NEAR/USD | 2.5083 | 56.86 | -0.25% | 0.54x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.934 | 89.92 | +0.29% | 3.09x | 7345 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
