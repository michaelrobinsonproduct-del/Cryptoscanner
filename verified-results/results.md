# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T22:38:42.728946+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48177831649
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7405670fbbe1c9c10b4a7f45d6f131e08548b80d (atomic ledger/results publication)
**Ledger generation:** 3462 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.3011 | 99.502 | 76.835 | +9.29% | +3.83% | 1.35x | 3.3 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XMR/USD | 345 | 97.824 | 99.130 | +9.23% | +0.99% | 0.37x | 1.7 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 763.5 | 75.170 | 75.888 | +3.23% | +0.47% | 0.69x | 3.4 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | HYPE/USD | 59.48 | 70.115 | 74.755 | +2.94% | +0.54% | 0.27x | 1.7 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | AAVE/USD | 89.34 | 68.468 | 74.711 | +5.25% | +0.28% | 0.24x | 4.5 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 59.82 | 64.558 | 62.692 | +1.22% | +0.02% | 1.18x | 1.7 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.71e-06 | 62.159 | 67.529 | +3.34% | -0.24% | 0.58x | 5.4 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.9476 | 60.298 | 57.914 | +0.68% | +0.27% | 1.10x | 3.7 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 9 | TRX/USD | 0.269123 | 60.148 | 45.151 | +1.22% | -0.00% | 8.09x | 0.2 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.79224 | 59.382 | 59.587 | +0.69% | +0.25% | 0.86x | 0.5 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 11 | LTC/USD | 35.18 | 52.955 | 56.576 | +0.43% | -0.14% | 0.71x | 2.8 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.0486652 | 51.762 | 56.281 | +0.26% | -0.06% | 0.58x | 1.0 | 2026-12-08T22:38:36.347222+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 99.130 | 345 | +0.99% | 0.37x |
| 2 | ANTS/USD | 76.835 | 0.3011 | +3.83% | 1.35x |
| 3 | ZEC/USD | 75.888 | 763.5 | +0.47% | 0.69x |
| 4 | HYPE/USD | 74.755 | 59.48 | +0.54% | 0.27x |
| 5 | AAVE/USD | 74.711 | 89.34 | +0.28% | 0.24x |
| 6 | PEPE/USD | 67.529 | 3.71e-06 | -0.24% | 0.58x |
| 7 | SOL/USD | 62.692 | 59.82 | +0.02% | 1.18x |
| 8 | XRP/USD | 59.587 | 0.79224 | +0.25% | 0.86x |
| 9 | NEAR/USD | 57.914 | 2.9476 | +0.27% | 1.10x |
| 10 | LTC/USD | 56.576 | 35.18 | -0.14% | 0.71x |
| 11 | XDG/USD | 56.281 | 0.0486652 | -0.06% | 0.58x |
| 12 | TRX/USD | 45.151 | 0.269123 | -0.00% | 8.09x |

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

- Persisted scans: 3462; predictions: 32459; observations: 2099105.
- Matured sampled outcomes across 1/6/24/48h: 92011; gap abstentions: 35034. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48177831649 · **Generation:** 3462 · **Legacy run:** 48177831649
**Main quote time:** 2026-12-08T22:38:42.728946+00:00 · **Legacy report time:** 2026-12-08T22:39:08.930199+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.3011 | 99.50 | +3.83% | 1.35x | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 2 | XMR/USD | 345 | 97.82 | +0.99% | 0.37x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 763.5 | 75.17 | +0.47% | 0.69x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 4 | HYPE/USD | 59.48 | 70.11 | +0.54% | 0.27x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 5 | AAVE/USD | 89.34 | 68.47 | +0.28% | 0.24x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 59.82 | 64.56 | +0.02% | 1.18x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 7 | PEPE/USD | 3.71e-06 | 62.16 | -0.24% | 0.58x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | NEAR/USD | 2.9476 | 60.30 | +0.27% | 1.10x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 9 | TRX/USD | 0.269123 | 60.15 | -0.00% | 8.09x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.79224 | 59.38 | +0.25% | 0.86x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 11 | LTC/USD | 35.18 | 52.96 | -0.14% | 0.71x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XDG/USD | 0.0486652 | 51.76 | -0.06% | 0.58x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.3005 | 81.50 | +3.83% | 1.35x | 11901 | STRONG 96/100 | VERY_HIGH 70/100 | Watch |

**Same-run overlap:** ANTS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
