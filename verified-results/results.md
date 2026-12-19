# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T00:37:25.722030+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50418413680
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a3f8933e2c6e6296e1307a6576952622815a83a3 (atomic ledger/results publication)
**Ledger generation:** 4632 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 4.115e-06 | 109.596 | 72.752 | +3.94% | +4.37% | 2.89x | 12.2 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | SOL/USD | 59.15 | 99.027 | 71.870 | +2.53% | +2.43% | 3.00x | 1.7 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1543.62 | 90.806 | 65.495 | +1.92% | +2.23% | 2.42x | 5.8 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 7.9617 | 84.633 | 63.114 | +1.62% | +1.30% | 3.29x | 6.5 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | XRP/USD | 0.77847 | 82.546 | 62.269 | +1.09% | +1.06% | 2.65x | 0.8 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | SUI/USD | 0.5981 | 82.362 | 61.380 | +1.27% | +1.20% | 6.56x | 5.0 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | VVV/USD | 28.619 | 81.327 | 64.879 | +1.54% | +0.83% | 2.23x | 1.7 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | XBT/USD | 46051.2 | 78.937 | 59.020 | +0.77% | +1.07% | 2.45x | 2.7 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | TAO/USD | 167.0864 | 77.106 | 63.374 | +1.74% | +1.08% | 1.83x | 7.7 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | XMR/USD | 361.78 | 71.120 | 60.792 | +1.06% | +0.49% | 1.79x | 3.3 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XLM/USD | 0.118928 | 68.270 | 57.765 | +0.75% | +0.91% | 1.60x | 5.0 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 12 | LTC/USD | 42.53 | 64.329 | 64.036 | +1.80% | +1.31% | 0.37x | 7.1 | 2026-12-19T00:37:19.620954+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 72.752 | 4.115e-06 | +4.37% | 2.89x |
| 2 | SOL/USD | 71.870 | 59.15 | +2.43% | 3.00x |
| 3 | ETH/USD | 65.495 | 1543.62 | +2.23% | 2.42x |
| 4 | VVV/USD | 64.879 | 28.619 | +0.83% | 2.23x |
| 5 | LTC/USD | 64.036 | 42.53 | +1.31% | 0.37x |
| 6 | TAO/USD | 63.374 | 167.0864 | +1.08% | 1.83x |
| 7 | LINK/USD | 63.114 | 7.9617 | +1.30% | 3.29x |
| 8 | XRP/USD | 62.269 | 0.77847 | +1.06% | 2.65x |
| 9 | SUI/USD | 61.380 | 0.5981 | +1.20% | 6.56x |
| 10 | XMR/USD | 60.792 | 361.78 | +0.49% | 1.79x |
| 11 | XBT/USD | 59.020 | 46051.2 | +1.07% | 2.45x |
| 12 | XLM/USD | 57.765 | 0.118928 | +0.91% | 1.60x |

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

- Persisted scans: 4632; predictions: 45448; observations: 2799203.
- Matured sampled outcomes across 1/6/24/48h: 134998; gap abstentions: 42895. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50418413680 · **Generation:** 4632 · **Legacy run:** 50418413680
**Main quote time:** 2026-12-19T00:37:25.722030+00:00 · **Legacy report time:** 2026-12-19T00:38:03.694191+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.115e-06 | 109.60 | +4.37% | 2.89x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | SOL/USD ⭐ | 59.15 | 99.03 | +2.43% | 3.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1543.62 | 90.81 | +2.23% | 2.42x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 7.9617 | 84.63 | +1.30% | 3.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.77847 | 82.55 | +1.06% | 2.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.5981 | 82.36 | +1.20% | 6.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | VVV/USD | 28.619 | 81.33 | +0.83% | 2.23x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 8 | XBT/USD ⭐ | 46051.2 | 78.94 | +1.07% | 2.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | TAO/USD | 167.0864 | 77.11 | +1.08% | 1.83x | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 10 | XMR/USD ⭐ | 361.78 | 71.12 | +0.49% | 1.79x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 11 | XLM/USD | 0.118928 | 68.27 | +0.91% | 1.60x | STRONG 79/100 | HIGH 55/100 | Watch |
| 12 | LTC/USD | 42.53 | 64.33 | +1.31% | 0.37x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 4.116e-06 | 97.92 | +4.37% | 2.89x | 6893 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | SOL/USD ⭐ | 59.16 | 94.49 | +2.43% | 3.00x | 39210 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1543.93 | 87.46 | +2.23% | 2.42x | 54378 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 7.9617 | 72.46 | +1.30% | 3.29x | 7019 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.7788 | 71.80 | +1.06% | 2.65x | 42389 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.5978 | 71.53 | +1.20% | 6.56x | 6235 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | AAVE/USD | 98.77 | 68.37 | +0.32% | 9.06x | 4311 | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | USELESS/USD | 0.09428 | 67.03 | +1.48% | 5.22x | 2798 | STRONG 79/100 | HIGH 67/100 | Watch |
| 9 | XBT/USD ⭐ | 46054 | 66.47 | +1.07% | 2.45x | 173798 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 10 | ADA/USD | 0.13307 | 66.20 | +1.04% | 4.58x | 8141 | STRONG 88/100 | HIGH 55/100 | Watch |
| 11 | XMR/USD ⭐ | 362.34 | 61.88 | +0.49% | 1.79x | 10800 | STRONG 86/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** PEPE/USD, SOL/USD, ETH/USD, LINK/USD, XRP/USD, SUI/USD, XBT/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
