# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T20:33:42.567350+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48154368052
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 03b1cc025add900b76161621e7816704f8afae03 (atomic ledger/results publication)
**Ledger generation:** 3450 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 340.81 | 96.258 | 97.941 | +7.91% | +0.06% | 0.80x | 4.1 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 764.49 | 90.462 | 76.042 | +3.36% | -0.12% | 4.67x | 5.0 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | HYPE/USD | 59.63 | 87.451 | 75.735 | +3.20% | -0.15% | 2.25x | 3.4 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.74e-06 | 75.260 | 74.766 | +4.18% | -0.43% | 1.26x | 2.7 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.9802 | 67.942 | 66.066 | +1.80% | +0.01% | 1.18x | 3.0 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79233 | 64.207 | 59.604 | +0.70% | -0.41% | 1.67x | 0.6 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SENT/USD | 0.024007 | 63.454 | 73.379 | +7.71% | -1.08% | 0.55x | 4.6 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | WEAK 37/100 | EXTREME 92/100 | Do nothing | WATCH |
| 8 | SOL/USD | 59.94 | 57.117 | 64.115 | +1.42% | -0.27% | 0.43x | 1.7 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XBT/USD | 47647.9 | 56.842 | 58.651 | +0.52% | -0.03% | 0.84x | 0.0 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0489505 | 50.454 | 60.910 | +0.85% | -0.30% | 0.10x | 0.0 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SUI/USD | 0.5921 | 44.745 | 54.317 | +0.58% | -0.29% | 0.19x | 1.7 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRX/USD | 0.268507 | 44.106 | 43.058 | +0.99% | -0.01% | 1.11x | 1.0 | 2026-12-08T20:33:34.544497+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 97.941 | 340.81 | +0.06% | 0.80x |
| 2 | ZEC/USD | 76.042 | 764.49 | -0.12% | 4.67x |
| 3 | HYPE/USD | 75.735 | 59.63 | -0.15% | 2.25x |
| 4 | PEPE/USD | 74.766 | 3.74e-06 | -0.43% | 1.26x |
| 5 | SENT/USD | 73.379 | 0.024007 | -1.08% | 0.55x |
| 6 | NEAR/USD | 66.066 | 2.9802 | +0.01% | 1.18x |
| 7 | SOL/USD | 64.115 | 59.94 | -0.27% | 0.43x |
| 8 | XDG/USD | 60.910 | 0.0489505 | -0.30% | 0.10x |
| 9 | XRP/USD | 59.604 | 0.79233 | -0.41% | 1.67x |
| 10 | XBT/USD | 58.651 | 47647.9 | -0.03% | 0.84x |
| 11 | SUI/USD | 54.317 | 0.5921 | -0.29% | 0.19x |
| 12 | TRX/USD | 43.058 | 0.268507 | -0.01% | 1.11x |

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

- Persisted scans: 3450; predictions: 32320; observations: 2092001.
- Matured sampled outcomes across 1/6/24/48h: 91867; gap abstentions: 34878. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 48154368052 · **Generation:** 3450 · **Legacy run:** 48154368052
**Main quote time:** 2026-12-08T20:33:42.567350+00:00 · **Legacy report time:** 2026-12-08T20:34:12.241412+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 340.81 | 96.26 | +0.06% | 0.80x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 764.49 | 90.46 | -0.12% | 4.67x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD | 59.63 | 87.45 | -0.15% | 2.25x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD | 3.74e-06 | 75.26 | -0.43% | 1.26x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 5 | NEAR/USD | 2.9802 | 67.94 | +0.01% | 1.18x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD | 0.79233 | 64.21 | -0.41% | 1.67x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | SENT/USD | 0.024007 | 63.45 | -1.08% | 0.55x | WEAK 37/100 | EXTREME 92/100 | Do nothing |
| 8 | SOL/USD | 59.94 | 57.12 | -0.27% | 0.43x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XBT/USD | 47647.9 | 56.84 | -0.03% | 0.84x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 10 | XDG/USD | 0.0489505 | 50.45 | -0.30% | 0.10x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SUI/USD | 0.5921 | 44.75 | -0.29% | 0.19x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRX/USD | 0.268507 | 44.11 | -0.01% | 1.11x | WEAK 32/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02555 | 79.27 | +0.12% | 2.43x | 4386 | STRONG 80/100 | HIGH 66/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
