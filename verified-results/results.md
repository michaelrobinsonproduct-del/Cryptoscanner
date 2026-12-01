# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T21:57:51.211447+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46754034759
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 68c078bd9c3cd63e7c3f76f1531bdda8c9e7d6fd (atomic ledger/results publication)
**Ledger generation:** 2642 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8342 | 106.518 | 97.305 | +11.87% | +0.08% | 1.88x | 3.6 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CAP/USD | 0.096416 | 91.833 | 74.905 | +7.27% | +0.39% | 2.87x | 6.0 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | XTEN/USD | 0.1422 | 86.151 | 86.053 | +7.00% | +0.78% | 0.62x | 7.0 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SUI/USD | 0.6771 | 69.515 | 62.525 | +1.18% | -0.21% | 1.80x | 1.5 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NEAR/USD | 3.233 | 67.353 | 74.760 | +3.04% | -0.30% | 0.41x | 3.1 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | PYTH/USD | 0.04984 | 65.862 | 70.167 | +7.32% | +0.14% | 0.50x | 12.1 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | SYRUP/USD | 0.07658 | 62.396 | 68.800 | +9.34% | +0.18% | 0.27x | 17.0 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | XBT/USD | 60323.4 | 61.004 | 64.226 | +1.32% | +0.07% | 0.64x | 0.0 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 73.14 | 58.820 | 60.593 | +0.90% | -0.07% | 0.86x | 1.4 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | ENA/USD | 0.1069 | 58.071 | 67.568 | +2.99% | -0.28% | 0.19x | 9.4 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.95671 | 57.959 | 65.962 | +1.57% | +0.08% | 0.16x | 0.1 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ETH/USD | 1677.84 | 54.529 | 61.013 | +0.86% | -0.00% | 0.35x | 0.1 | 2026-12-01T21:57:42.827204+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 97.305 | 0.8342 | +0.08% | 1.88x |
| 2 | XTEN/USD | 86.053 | 0.1422 | +0.78% | 0.62x |
| 3 | CAP/USD | 74.905 | 0.096416 | +0.39% | 2.87x |
| 4 | NEAR/USD | 74.760 | 3.233 | -0.30% | 0.41x |
| 5 | PYTH/USD | 70.167 | 0.04984 | +0.14% | 0.50x |
| 6 | SYRUP/USD | 68.800 | 0.07658 | +0.18% | 0.27x |
| 7 | ENA/USD | 67.568 | 0.1069 | -0.28% | 0.19x |
| 8 | XRP/USD | 65.962 | 0.95671 | +0.08% | 0.16x |
| 9 | XBT/USD | 64.226 | 60323.4 | +0.07% | 0.64x |
| 10 | SUI/USD | 62.525 | 0.6771 | -0.21% | 1.80x |
| 11 | ETH/USD | 61.013 | 1677.84 | -0.00% | 0.35x |
| 12 | SOL/USD | 60.593 | 73.14 | -0.07% | 0.86x |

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

- Persisted scans: 2642; predictions: 23900; observations: 1601598.
- Matured sampled outcomes across 1/6/24/48h: 64104; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 254 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46754034759 · **Generation:** 2642 · **Legacy run:** 46754034759
**Main quote time:** 2026-12-01T21:57:51.211447+00:00 · **Legacy report time:** 2026-12-01T21:58:47.679111+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8342 | 106.52 | +0.08% | 1.88x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD ⭐ | 0.096416 | 91.83 | +0.39% | 2.87x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | XTEN/USD | 0.1422 | 86.15 | +0.78% | 0.62x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | SUI/USD | 0.6771 | 69.52 | -0.21% | 1.80x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 5 | NEAR/USD | 3.233 | 67.35 | -0.30% | 0.41x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 6 | PYTH/USD | 0.04984 | 65.86 | +0.14% | 0.50x | MODERATE 48/100 | EXTREME 88/100 | Do nothing |
| 7 | SYRUP/USD | 0.07658 | 62.40 | +0.18% | 0.27x | MODERATE 46/100 | VERY_HIGH 81/100 | Watch |
| 8 | XBT/USD | 60323.4 | 61.00 | +0.07% | 0.64x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 73.14 | 58.82 | -0.07% | 0.86x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | ENA/USD | 0.1069 | 58.07 | -0.28% | 0.19x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XRP/USD | 0.95671 | 57.96 | +0.08% | 0.16x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | ETH/USD | 1677.84 | 54.53 | -0.00% | 0.35x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.834 | 93.64 | +0.08% | 1.88x | 14105 | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | CAP/USD ⭐ | 0.096368 | 83.17 | +0.39% | 2.87x | 7574 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
