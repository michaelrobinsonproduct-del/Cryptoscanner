# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T22:49:07.802346+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48179606233
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 51751adebc58bbb88ac3d73272107fd4e143a491 (atomic ledger/results publication)
**Ledger generation:** 3463 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 592; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 345.32 | 94.054 | 96.957 | +9.33% | -0.35% | 0.89x | 6.1 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ZEC/USD | 766.95 | 90.154 | 80.791 | +3.69% | +0.22% | 1.83x | 0.1 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 60 | 82.340 | 64.826 | +1.52% | +0.50% | 2.94x | 1.7 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ANTS/USD | 0.3014 | 79.669 | 73.524 | +9.40% | +0.50% | 1.36x | 10.0 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 5 | XDC/USD | 0.02552 | 74.703 | 60.878 | +3.82% | -0.23% | 11.14x | 3.9 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | MODERATE 67/100 | HIGH 66/100 | Watch | WATCH |
| 6 | AAVE/USD | 89.32 | 70.009 | 73.987 | +5.23% | +0.42% | 0.39x | 5.6 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 59.63 | 68.995 | 75.735 | +3.20% | +0.27% | 0.19x | 3.4 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.9454 | 61.627 | 57.048 | +0.61% | +0.02% | 1.45x | 4.4 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 9 | LTC/USD | 35.21 | 60.947 | 57.176 | +0.51% | +0.06% | 1.35x | 2.8 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.715e-06 | 60.210 | 67.124 | +3.48% | +0.30% | 0.16x | 8.1 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TRX/USD | 0.269146 | 60.045 | 45.028 | +1.23% | +0.00% | 5.97x | 0.5 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XRP/USD | 0.79256 | 59.224 | 60.062 | +0.73% | +0.27% | 0.78x | 0.1 | 2026-12-08T22:48:58.720194+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.957 | 345.32 | -0.35% | 0.89x |
| 2 | ZEC/USD | 80.791 | 766.95 | +0.22% | 1.83x |
| 3 | HYPE/USD | 75.735 | 59.63 | +0.27% | 0.19x |
| 4 | AAVE/USD | 73.987 | 89.32 | +0.42% | 0.39x |
| 5 | ANTS/USD | 73.524 | 0.3014 | +0.50% | 1.36x |
| 6 | PEPE/USD | 67.124 | 3.715e-06 | +0.30% | 0.16x |
| 7 | SOL/USD | 64.826 | 60 | +0.50% | 2.94x |
| 8 | XDC/USD | 60.878 | 0.02552 | -0.23% | 11.14x |
| 9 | XRP/USD | 60.062 | 0.79256 | +0.27% | 0.78x |
| 10 | LTC/USD | 57.176 | 35.21 | +0.06% | 1.35x |
| 11 | NEAR/USD | 57.048 | 2.9454 | +0.02% | 1.45x |
| 12 | TRX/USD | 45.028 | 0.269146 | +0.00% | 5.97x |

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

- Persisted scans: 3463; predictions: 32471; observations: 2099697.
- Matured sampled outcomes across 1/6/24/48h: 92021; gap abstentions: 35046. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48179606233 · **Generation:** 3463 · **Legacy run:** 48179606233
**Main quote time:** 2026-12-08T22:49:07.802346+00:00 · **Legacy report time:** 2026-12-08T22:49:45.231051+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 345.32 | 94.05 | -0.35% | 0.89x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 2 | ZEC/USD ⭐ | 766.95 | 90.15 | +0.22% | 1.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 60 | 82.34 | +0.50% | 2.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ANTS/USD ⭐ | 0.3014 | 79.67 | +0.50% | 1.36x | STRONG 95/100 | HIGH 60/100 | Watch |
| 5 | XDC/USD | 0.02552 | 74.70 | -0.23% | 11.14x | MODERATE 67/100 | HIGH 66/100 | Watch |
| 6 | AAVE/USD | 89.32 | 70.01 | +0.42% | 0.39x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 59.63 | 69.00 | +0.27% | 0.19x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 8 | NEAR/USD | 2.9454 | 61.63 | +0.02% | 1.45x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 9 | LTC/USD | 35.21 | 60.95 | +0.06% | 1.35x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 10 | PEPE/USD | 3.715e-06 | 60.21 | +0.30% | 0.16x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 11 | TRX/USD | 0.269146 | 60.04 | +0.00% | 5.97x | STRONG 75/100 | HIGH 55/100 | Watch |
| 12 | XRP/USD | 0.79256 | 59.22 | +0.27% | 0.78x | MODERATE 60/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 766.96 | 96.13 | +0.22% | 1.83x | 21309 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 59.97 | 75.58 | +0.50% | 2.94x | 40553 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ANTS/USD ⭐ | 0.302 | 75.06 | +0.50% | 1.36x | 11911 | STRONG 88/100 | HIGH 66/100 | Watch |

**Same-run overlap:** ZEC/USD, SOL/USD, ANTS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
