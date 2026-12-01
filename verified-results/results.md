# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T03:01:17.935702+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46565205012
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** fbaf2831b76ae9f1dd40d53690c7fe54cd3d73f5 (atomic ledger/results publication)
**Ledger generation:** 2529 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8076 | 99.675 | 74.219 | +8.30% | +2.09% | 2.94x | 14.8 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | STRONG 100/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 25.627 | 89.656 | 88.808 | +5.14% | +1.32% | 0.42x | 4.3 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XTEN/USD | 0.1392 | 86.719 | 66.996 | +4.74% | +0.94% | 3.05x | 36.0 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | XDG/USD | 0.0603954 | 75.637 | 67.785 | +1.87% | +0.08% | 1.75x | 0.7 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ZEC/USD | 859.81 | 75.503 | 65.218 | +1.99% | +1.37% | 1.34x | 7.4 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.002957 | 74.578 | 84.114 | +5.49% | -0.17% | 0.13x | 6.8 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NEAR/USD | 3.2667 | 74.046 | 80.459 | +4.12% | +0.27% | 0.22x | 6.7 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.95325 | 73.789 | 62.918 | +1.21% | +0.15% | 2.01x | 1.0 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | HYPE/USD | 69.1 | 70.906 | 65.191 | +1.66% | +0.09% | 1.53x | 2.9 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ADA/USD | 0.151088 | 65.510 | 65.313 | +2.66% | +0.29% | 0.88x | 6.6 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SOL/USD | 73.66 | 65.218 | 65.619 | +1.61% | +0.20% | 0.86x | 1.4 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6788 | 63.886 | 64.305 | +1.43% | +0.01% | 0.95x | 1.5 | 2026-12-01T03:01:11.548381+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 88.808 | 25.627 | +1.32% | 0.42x |
| 2 | PUMP/USD | 84.114 | 0.002957 | -0.17% | 0.13x |
| 3 | NEAR/USD | 80.459 | 3.2667 | +0.27% | 0.22x |
| 4 | TRUMP/USD | 74.219 | 0.8076 | +2.09% | 2.94x |
| 5 | XDG/USD | 67.785 | 0.0603954 | +0.08% | 1.75x |
| 6 | XTEN/USD | 66.996 | 0.1392 | +0.94% | 3.05x |
| 7 | SOL/USD | 65.619 | 73.66 | +0.20% | 0.86x |
| 8 | ADA/USD | 65.313 | 0.151088 | +0.29% | 0.88x |
| 9 | ZEC/USD | 65.218 | 859.81 | +1.37% | 1.34x |
| 10 | HYPE/USD | 65.191 | 69.1 | +0.09% | 1.53x |
| 11 | SUI/USD | 64.305 | 0.6788 | +0.01% | 0.95x |
| 12 | XRP/USD | 62.918 | 0.95325 | +0.15% | 2.01x |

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

- Persisted scans: 2529; predictions: 22544; observations: 1532635.
- Matured sampled outcomes across 1/6/24/48h: 59270; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 46565205012 · **Generation:** 2529 · **Legacy run:** 46565205012
**Main quote time:** 2026-12-01T03:01:17.935702+00:00 · **Legacy report time:** 2026-12-01T03:02:01.615960+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8076 | 99.67 | +2.09% | 2.94x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | VVV/USD | 25.627 | 89.66 | +1.32% | 0.42x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 3 | XTEN/USD ⭐ | 0.1392 | 86.72 | +0.94% | 3.05x | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 4 | XDG/USD ⭐ | 0.0603954 | 75.64 | +0.08% | 1.75x | STRONG 83/100 | HIGH 55/100 | Watch |
| 5 | ZEC/USD | 859.81 | 75.50 | +1.37% | 1.34x | STRONG 83/100 | HIGH 55/100 | Watch |
| 6 | PUMP/USD | 0.002957 | 74.58 | -0.17% | 0.13x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 7 | NEAR/USD | 3.2667 | 74.05 | +0.27% | 0.22x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.95325 | 73.79 | +0.15% | 2.01x | STRONG 82/100 | HIGH 55/100 | Watch |
| 9 | HYPE/USD ⭐ | 69.1 | 70.91 | +0.09% | 1.53x | STRONG 80/100 | HIGH 55/100 | Watch |
| 10 | ADA/USD | 0.151088 | 65.51 | +0.29% | 0.88x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 11 | SOL/USD | 73.66 | 65.22 | +0.20% | 0.86x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.6788 | 63.89 | +0.01% | 0.95x | MODERATE 52/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD ⭐ | 0.1392 | 93.94 | +0.94% | 3.05x | 12745 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.8101 | 88.02 | +2.09% | 2.94x | 5146 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | SYRUP/USD | 0.07361 | 74.35 | +0.38% | 1.53x | 2825 | STRONG 77/100 | HIGH 66/100 | Consider small entry |
| 4 | HYPE/USD ⭐ | 69.16 | 72.49 | +0.09% | 1.53x | 20639 | STRONG 81/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0603846 | 68.97 | +0.08% | 1.75x | 8097 | STRONG 79/100 | HIGH 55/100 | Watch |
| 6 | XLM/USD | 0.12583 | 68.31 | +0.14% | 1.06x | 9076 | MODERATE 59/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TRUMP/USD, XTEN/USD, XDG/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
