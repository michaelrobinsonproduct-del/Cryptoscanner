# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T00:48:38.467783+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47005763489
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 2c510693a1aea0eab028572baabb2df71c71f35f (atomic ledger/results publication)
**Ledger generation:** 2796 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 390.63 | 71.230 | 56.114 | +0.53% | +0.02% | 3.40x | 5.1 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 771.93 | 67.963 | 54.941 | +0.26% | -0.40% | 4.83x | 3.8 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.1597 | 66.431 | 57.790 | +0.58% | -0.86% | 2.30x | 2.5 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 59157.6 | 58.585 | 58.460 | +0.50% | +0.09% | 0.97x | 0.0 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XRP/USD | 0.92955 | 58.294 | 57.387 | +0.35% | -0.19% | 1.19x | 0.1 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | SOL/USD | 70.91 | 55.947 | 58.566 | +0.61% | +0.06% | 0.71x | 1.4 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ETH/USD | 1656.08 | 54.745 | 59.526 | +0.65% | +0.06% | 0.49x | 0.1 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | TAO/USD | 182.5793 | 51.761 | 50.581 | +0.52% | -0.09% | 1.16x | 5.6 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | QNT/USD | 142.59 | 50.047 | 42.669 | +0.49% | -0.25% | 1.86x | 4.9 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 10 | BNB/USD | 560.72 | 49.825 | 42.028 | +0.40% | -0.01% | 1.79x | 0.7 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 11 | AVAX/USD | 6.413 | 48.836 | 36.979 | +0.58% | +0.09% | 2.14x | 3.1 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6607 | 47.384 | 50.267 | +0.38% | -0.21% | 0.82x | 3.0 | 2026-12-03T00:48:31.928644+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 59.526 | 1656.08 | +0.06% | 0.49x |
| 2 | SOL/USD | 58.566 | 70.91 | +0.06% | 0.71x |
| 3 | XBT/USD | 58.460 | 59157.6 | +0.09% | 0.97x |
| 4 | NEAR/USD | 57.790 | 3.1597 | -0.86% | 2.30x |
| 5 | XRP/USD | 57.387 | 0.92955 | -0.19% | 1.19x |
| 6 | XMR/USD | 56.114 | 390.63 | +0.02% | 3.40x |
| 7 | ZEC/USD | 54.941 | 771.93 | -0.40% | 4.83x |
| 8 | TAO/USD | 50.581 | 182.5793 | -0.09% | 1.16x |
| 9 | SUI/USD | 50.267 | 0.6607 | -0.21% | 0.82x |
| 10 | QNT/USD | 42.669 | 142.59 | -0.25% | 1.86x |
| 11 | BNB/USD | 42.028 | 560.72 | -0.01% | 1.79x |
| 12 | AVAX/USD | 36.979 | 6.413 | +0.09% | 2.14x |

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

- Persisted scans: 2796; predictions: 25593; observations: 1695649.
- Matured sampled outcomes across 1/6/24/48h: 71169; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 358 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47005763489 · **Generation:** 2796 · **Legacy run:** 47005763489
**Main quote time:** 2026-12-03T00:48:38.467783+00:00 · **Legacy report time:** 2026-12-03T00:49:51.579174+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 390.63 | 71.23 | +0.02% | 3.40x | STRONG 81/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 771.93 | 67.96 | -0.40% | 4.83x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 3.1597 | 66.43 | -0.86% | 2.30x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 59157.6 | 58.59 | +0.09% | 0.97x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 5 | XRP/USD | 0.92955 | 58.29 | -0.19% | 1.19x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | SOL/USD | 70.91 | 55.95 | +0.06% | 0.71x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 7 | ETH/USD | 1656.08 | 54.75 | +0.06% | 0.49x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | TAO/USD | 182.5793 | 51.76 | -0.09% | 1.16x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | QNT/USD | 142.59 | 50.05 | -0.25% | 1.86x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 10 | BNB/USD | 560.72 | 49.83 | -0.01% | 1.79x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 11 | AVAX/USD | 6.413 | 48.84 | +0.09% | 2.14x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 12 | SUI/USD | 0.6607 | 47.38 | -0.21% | 0.82x | WEAK 29/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MEME/USD | 0.0006255 | 63.10 | +6.03% | 5.94x | 3205 | STRONG 72/100 | EXTREME 92/100 | Do nothing |
| 2 | NIGHT/USD | 0.04794 | 53.38 | +0.63% | 2.01x | 12644 | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | BILL/USD | 0.0058 | 50.66 | +0.57% | 1.04x | 5953 | MODERATE 55/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
