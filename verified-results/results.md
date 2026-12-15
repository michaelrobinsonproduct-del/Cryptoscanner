# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T02:49:10.899715+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49449270741
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bd6020bff1cf4868afdeef50bd96d0961a58c2e0 (atomic ledger/results publication)
**Ledger generation:** 4194 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00766 | 78.341 | 72.856 | +5.36% | +0.79% | 1.15x | 13.0 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.32 | 70.682 | 57.965 | +0.66% | -0.46% | 5.86x | 3.3 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1387.5 | 58.283 | 56.957 | +0.28% | -0.51% | 1.39x | 0.1 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.74956 | 58.125 | 58.792 | +0.56% | +0.10% | 0.88x | 0.3 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TRX/USD | 0.27939 | 56.635 | 40.426 | +0.41% | +0.24% | 2.90x | 3.2 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ADA/USD | 0.118011 | 49.667 | 42.954 | +0.26% | -0.00% | 1.67x | 6.6 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 7 | QNT/USD | 113.78 | 48.806 | 56.566 | +2.33% | +0.37% | 0.04x | 5.3 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.09156 | 40.350 | 45.743 | +0.62% | +0.07% | 0.43x | 7.6 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CAP/USD | 0.129129 | 39.336 | 39.327 | +0.54% | -0.04% | 1.02x | 4.5 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XAUT/USD | 3674.7 | 33.403 | 37.760 | +0.76% | +0.01% | 0.56x | 1.1 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.4631 | 25.189 | 27.644 | +0.61% | -0.71% | 1.11x | 23.3 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | WEAK 13/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | FIGHT/USD | 0.04187 | 24.121 | 39.657 | +1.77% | -1.84% | 0.37x | 14.3 | 2026-12-15T02:49:02.974224+00:00 | Not calibrated | WEAK 12/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 72.856 | 0.00766 | +0.79% | 1.15x |
| 2 | XRP/USD | 58.792 | 0.74956 | +0.10% | 0.88x |
| 3 | HYPE/USD | 57.965 | 61.32 | -0.46% | 5.86x |
| 4 | ETH/USD | 56.957 | 1387.5 | -0.51% | 1.39x |
| 5 | QNT/USD | 56.566 | 113.78 | +0.37% | 0.04x |
| 6 | ALGO/USD | 45.743 | 0.09156 | +0.07% | 0.43x |
| 7 | ADA/USD | 42.954 | 0.118011 | -0.00% | 1.67x |
| 8 | TRX/USD | 40.426 | 0.27939 | +0.24% | 2.90x |
| 9 | FIGHT/USD | 39.657 | 0.04187 | -1.84% | 0.37x |
| 10 | CAP/USD | 39.327 | 0.129129 | -0.04% | 1.02x |
| 11 | XAUT/USD | 37.760 | 3674.7 | +0.01% | 0.56x |
| 12 | PEARL/USD | 27.644 | 1.4631 | -0.71% | 1.11x |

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

- Persisted scans: 4194; predictions: 40284; observations: 2537134.
- Matured sampled outcomes across 1/6/24/48h: 120239; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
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

**Writer:** 49449270741 · **Generation:** 4194 · **Legacy run:** 49449270741
**Main quote time:** 2026-12-15T02:49:10.899715+00:00 · **Legacy report time:** 2026-12-15T02:49:32.966834+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00766 | 78.34 | +0.79% | 1.15x | STRONG 79/100 | HIGH 68/100 | Watch |
| 2 | HYPE/USD | 61.32 | 70.68 | -0.46% | 5.86x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1387.5 | 58.28 | -0.51% | 1.39x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.74956 | 58.12 | +0.10% | 0.88x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 5 | TRX/USD ⭐ | 0.27939 | 56.64 | +0.24% | 2.90x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | ADA/USD | 0.118011 | 49.67 | -0.00% | 1.67x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 7 | QNT/USD | 113.78 | 48.81 | +0.37% | 0.04x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 8 | ALGO/USD | 0.09156 | 40.35 | +0.07% | 0.43x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 9 | CAP/USD | 0.129129 | 39.34 | -0.04% | 1.02x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 10 | XAUT/USD | 3674.7 | 33.40 | +0.01% | 0.56x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 11 | PEARL/USD | 1.4631 | 25.19 | -0.71% | 1.11x | WEAK 13/100 | EXTREME 85/100 | Do nothing |
| 12 | FIGHT/USD | 0.04187 | 24.12 | -1.84% | 0.37x | WEAK 12/100 | EXTREME 91/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00767 | 80.10 | +0.79% | 1.15x | 7070 | STRONG 80/100 | HIGH 68/100 | Watch |
| 2 | TRX/USD ⭐ | 0.279376 | 53.80 | +0.24% | 2.90x | 4402 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** MON/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
