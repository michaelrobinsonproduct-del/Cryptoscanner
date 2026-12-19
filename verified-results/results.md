# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T07:31:31.010332+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50459592697
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6ea3ab4502a55a8c9988684245b225e0d8cd1f75 (atomic ledger/results publication)
**Ledger generation:** 4660 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 176.066 | 98.495 | 95.076 | +7.21% | -0.03% | 1.36x | 9.8 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03935 | 93.934 | 95.736 | +9.67% | -0.38% | 1.01x | 2.5 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ETH/USD | 1564.66 | 90.537 | 77.465 | +3.31% | -0.06% | 2.34x | 1.3 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 4.194e-06 | 88.229 | 91.446 | +5.94% | +0.74% | 0.31x | 4.8 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SUI/USD | 0.6147 | 87.956 | 82.751 | +4.08% | -0.32% | 1.68x | 1.6 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0498081 | 87.751 | 75.180 | +4.01% | -0.49% | 3.66x | 0.6 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 60.15 | 81.114 | 84.018 | +4.26% | -0.10% | 0.76x | 1.7 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.435 | 76.035 | 76.827 | +3.44% | -0.34% | 1.09x | 4.5 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XBT/USD | 47059.6 | 75.989 | 75.813 | +2.97% | +0.07% | 0.98x | 0.0 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LTC/USD | 43.07 | 73.998 | 75.452 | +3.09% | -0.09% | 0.90x | 2.3 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XRP/USD | 0.79259 | 71.952 | 75.427 | +2.93% | -0.29% | 0.80x | 0.1 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XLM/USD | 0.12117 | 67.772 | 73.502 | +2.65% | -0.17% | 0.51x | 0.1 | 2026-12-19T07:31:23.264246+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.736 | 0.03935 | -0.38% | 1.01x |
| 2 | TAO/USD | 95.076 | 176.066 | -0.03% | 1.36x |
| 3 | PEPE/USD | 91.446 | 4.194e-06 | +0.74% | 0.31x |
| 4 | SOL/USD | 84.018 | 60.15 | -0.10% | 0.76x |
| 5 | SUI/USD | 82.751 | 0.6147 | -0.32% | 1.68x |
| 6 | ETH/USD | 77.465 | 1564.66 | -0.06% | 2.34x |
| 7 | NEAR/USD | 76.827 | 2.435 | -0.34% | 1.09x |
| 8 | XBT/USD | 75.813 | 47059.6 | +0.07% | 0.98x |
| 9 | LTC/USD | 75.452 | 43.07 | -0.09% | 0.90x |
| 10 | XRP/USD | 75.427 | 0.79259 | -0.29% | 0.80x |
| 11 | XDG/USD | 75.180 | 0.0498081 | -0.49% | 3.66x |
| 12 | XLM/USD | 73.502 | 0.12117 | -0.17% | 0.51x |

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

- Persisted scans: 4660; predictions: 45784; observations: 2816059.
- Matured sampled outcomes across 1/6/24/48h: 135538; gap abstentions: 43699. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50459592697 · **Generation:** 4660 · **Legacy run:** 50459592697
**Main quote time:** 2026-12-19T07:31:31.010332+00:00 · **Legacy report time:** 2026-12-19T07:31:56.388818+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 176.066 | 98.50 | -0.03% | 1.36x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.03935 | 93.93 | -0.38% | 1.01x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 3 | ETH/USD | 1564.66 | 90.54 | -0.06% | 2.34x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD | 4.194e-06 | 88.23 | +0.74% | 0.31x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 5 | SUI/USD | 0.6147 | 87.96 | -0.32% | 1.68x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD | 0.0498081 | 87.75 | -0.49% | 3.66x | STRONG 74/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 60.15 | 81.11 | -0.10% | 0.76x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 8 | NEAR/USD | 2.435 | 76.04 | -0.34% | 1.09x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 9 | XBT/USD | 47059.6 | 75.99 | +0.07% | 0.98x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 10 | LTC/USD | 43.07 | 74.00 | -0.09% | 0.90x | WEAK 42/100 | HIGH 68/100 | Watch |
| 11 | XRP/USD | 0.79259 | 71.95 | -0.29% | 0.80x | WEAK 41/100 | HIGH 68/100 | Watch |
| 12 | XLM/USD | 0.12117 | 67.77 | -0.17% | 0.51x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
