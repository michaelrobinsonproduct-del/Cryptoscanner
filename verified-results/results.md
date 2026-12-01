# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T03:21:56.170151+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46567678634
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** ebae7924199fe2d59a15d304b2b21732ef669096 (atomic ledger/results publication)
**Ledger generation:** 2531 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.18 | 114.097 | 96.942 | +7.41% | +0.43% | 2.89x | 6.1 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.2953 | 92.549 | 87.021 | +5.03% | -0.28% | 1.69x | 6.4 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002969 | 77.533 | 84.320 | +5.92% | -0.20% | 0.42x | 13.5 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | SUI/USD | 0.6815 | 71.851 | 67.133 | +1.84% | +0.04% | 1.45x | 1.5 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.808 | 71.789 | 76.756 | +8.35% | -0.15% | 0.58x | 9.9 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | LINK/USD | 9.398 | 71.403 | 69.407 | +2.15% | +0.17% | 1.12x | 1.3 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0601353 | 66.635 | 64.712 | +1.43% | -0.59% | 1.49x | 0.7 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1695.48 | 64.982 | 68.436 | +1.92% | +0.18% | 0.57x | 0.1 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 73.71 | 59.520 | 66.103 | +1.68% | -0.16% | 0.42x | 1.4 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | AUD/USD | 0.66345 | 58.786 | 43.922 | +0.34% | -0.03% | 3.19x | 2.4 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XRP/USD | 0.95433 | 56.858 | 63.721 | +1.32% | -0.15% | 0.39x | 1.0 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XLM/USD | 0.125888 | 55.780 | 64.504 | +1.43% | -0.27% | 0.26x | 0.1 | 2026-12-01T03:21:49.071878+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.942 | 26.18 | +0.43% | 2.89x |
| 2 | NEAR/USD | 87.021 | 3.2953 | -0.28% | 1.69x |
| 3 | PUMP/USD | 84.320 | 0.002969 | -0.20% | 0.42x |
| 4 | TRUMP/USD | 76.756 | 0.808 | -0.15% | 0.58x |
| 5 | LINK/USD | 69.407 | 9.398 | +0.17% | 1.12x |
| 6 | ETH/USD | 68.436 | 1695.48 | +0.18% | 0.57x |
| 7 | SUI/USD | 67.133 | 0.6815 | +0.04% | 1.45x |
| 8 | SOL/USD | 66.103 | 73.71 | -0.16% | 0.42x |
| 9 | XDG/USD | 64.712 | 0.0601353 | -0.59% | 1.49x |
| 10 | XLM/USD | 64.504 | 0.125888 | -0.27% | 0.26x |
| 11 | XRP/USD | 63.721 | 0.95433 | -0.15% | 0.39x |
| 12 | AUD/USD | 43.922 | 0.66345 | -0.03% | 3.19x |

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

- Persisted scans: 2531; predictions: 22568; observations: 1533855.
- Matured sampled outcomes across 1/6/24/48h: 59329; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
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

**Writer:** 46567678634 · **Generation:** 2531 · **Legacy run:** 46567678634
**Main quote time:** 2026-12-01T03:21:56.170151+00:00 · **Legacy report time:** 2026-12-01T03:23:04.989569+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.18 | 114.10 | +0.43% | 2.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 3.2953 | 92.55 | -0.28% | 1.69x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | PUMP/USD | 0.002969 | 77.53 | -0.20% | 0.42x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 4 | SUI/USD | 0.6815 | 71.85 | +0.04% | 1.45x | STRONG 71/100 | HIGH 55/100 | Watch |
| 5 | TRUMP/USD | 0.808 | 71.79 | -0.15% | 0.58x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 6 | LINK/USD ⭐ | 9.398 | 71.40 | +0.17% | 1.12x | STRONG 71/100 | HIGH 62/100 | Watch |
| 7 | XDG/USD | 0.0601353 | 66.63 | -0.59% | 1.49x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1695.48 | 64.98 | +0.18% | 0.57x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 73.71 | 59.52 | -0.16% | 0.42x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | AUD/USD | 0.66345 | 58.79 | -0.03% | 3.19x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 11 | XRP/USD | 0.95433 | 56.86 | -0.15% | 0.39x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XLM/USD | 0.125888 | 55.78 | -0.27% | 0.26x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.204 | 93.85 | +0.43% | 2.89x | 10073 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ENA/USD | 0.1079 | 81.21 | +0.09% | 16.24x | 2392 | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD ⭐ | 9.398 | 70.40 | +0.17% | 1.12x | 6048 | STRONG 70/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
