# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T06:01:37.674584+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49222938469
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2de0800560caa7807d61bbae46c82099cb7793c6 (atomic ledger/results publication)
**Ledger generation:** 4076 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.5278 | 73.569 | 59.283 | +0.87% | -0.14% | 17.61x | 3.6 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | MON/USD | 0.00724 | 67.546 | 73.734 | +7.10% | +0.00% | 0.38x | 13.8 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 3 | ETH/USD | 1483.11 | 62.935 | 61.623 | +0.95% | +0.22% | 1.02x | 0.1 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 58.12 | 59.180 | 62.550 | +1.20% | +0.24% | 0.54x | 1.7 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XRP/USD | 0.78775 | 58.680 | 57.126 | +0.35% | +0.00% | 1.15x | 0.6 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 6 | STRK/USD | 0.0388 | 56.382 | 41.897 | +1.02% | -0.10% | 10.94x | 2.6 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 7 | HBAR/USD | 0.04826 | 55.824 | 46.054 | +2.22% | +0.23% | 1.86x | 4.1 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.09536 | 49.898 | 55.671 | +2.59% | +0.19% | 0.33x | 10.5 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.787 | 46.651 | 35.593 | +0.73% | +0.21% | 2.00x | 5.2 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |
| 10 | CC/USD | 0.07196 | 46.288 | 48.330 | +2.61% | +0.04% | 0.77x | 7.0 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.03866 | 41.734 | 49.048 | +1.63% | -0.03% | 0.28x | 5.2 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5812 | 41.723 | 40.696 | +0.69% | +0.16% | 1.03x | 3.4 | 2026-12-14T06:01:30.855687+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 73.734 | 0.00724 | +0.00% | 0.38x |
| 2 | SOL/USD | 62.550 | 58.12 | +0.24% | 0.54x |
| 3 | ETH/USD | 61.623 | 1483.11 | +0.22% | 1.02x |
| 4 | NEAR/USD | 59.283 | 2.5278 | -0.14% | 17.61x |
| 5 | XRP/USD | 57.126 | 0.78775 | +0.00% | 1.15x |
| 6 | ALGO/USD | 55.671 | 0.09536 | +0.19% | 0.33x |
| 7 | NIGHT/USD | 49.048 | 0.03866 | -0.03% | 0.28x |
| 8 | CC/USD | 48.330 | 0.07196 | +0.04% | 0.77x |
| 9 | HBAR/USD | 46.054 | 0.04826 | +0.23% | 1.86x |
| 10 | STRK/USD | 41.897 | 0.0388 | -0.10% | 10.94x |
| 11 | SUI/USD | 40.696 | 0.5812 | +0.16% | 1.03x |
| 12 | AVAX/USD | 35.593 | 5.787 | +0.21% | 2.00x |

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

- Persisted scans: 4076; predictions: 39110; observations: 2466108.
- Matured sampled outcomes across 1/6/24/48h: 115826; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49222938469 · **Generation:** 4076 · **Legacy run:** 49222938469
**Main quote time:** 2026-12-14T06:01:37.674584+00:00 · **Legacy report time:** 2026-12-14T06:02:29.521540+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.5278 | 73.57 | -0.14% | 17.61x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | MON/USD | 0.00724 | 67.55 | +0.00% | 0.38x | MODERATE 49/100 | VERY_HIGH 81/100 | Watch |
| 3 | ETH/USD ⭐ | 1483.11 | 62.93 | +0.22% | 1.02x | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD | 58.12 | 59.18 | +0.24% | 0.54x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 5 | XRP/USD | 0.78775 | 58.68 | +0.00% | 1.15x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 6 | STRK/USD | 0.0388 | 56.38 | -0.10% | 10.94x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 7 | HBAR/USD ⭐ | 0.04826 | 55.82 | +0.23% | 1.86x | STRONG 83/100 | HIGH 60/100 | Consider small entry |
| 8 | ALGO/USD | 0.09536 | 49.90 | +0.19% | 0.33x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 9 | AVAX/USD | 5.787 | 46.65 | +0.21% | 2.00x | STRONG 78/100 | HIGH 60/100 | Watch |
| 10 | CC/USD | 0.07196 | 46.29 | +0.04% | 0.77x | WEAK 43/100 | HIGH 67/100 | Watch |
| 11 | NIGHT/USD | 0.03866 | 41.73 | -0.03% | 0.28x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | SUI/USD | 0.5812 | 41.72 | +0.16% | 1.03x | MODERATE 46/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD ⭐ | 0.04826 | 62.81 | +0.23% | 1.86x | 2351 | STRONG 86/100 | HIGH 60/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1481.54 | 62.74 | +0.22% | 1.02x | 28717 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
