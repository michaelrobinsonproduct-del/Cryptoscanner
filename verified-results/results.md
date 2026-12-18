# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T01:28:57.739019+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50200147322
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c959f0bf8a3b1c711c113002cf083b49ccc1759a (atomic ledger/results publication)
**Ledger generation:** 4542 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.851e-06 | 77.018 | 65.007 | +2.69% | +0.21% | 2.10x | 5.2 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1449.88 | 76.999 | 61.495 | +1.01% | +0.10% | 4.07x | 1.1 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ADA/USD | 0.130138 | 72.428 | 71.227 | +2.50% | +0.38% | 0.93x | 2.6 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 4 | ZEC/USD | 659.02 | 67.144 | 55.885 | +0.42% | -0.01% | 2.13x | 4.1 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5703 | 66.085 | 69.553 | +2.20% | +0.32% | 0.50x | 1.8 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0463369 | 65.807 | 63.449 | +1.56% | +0.12% | 1.17x | 0.5 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 56.28 | 64.791 | 57.234 | +0.45% | -0.04% | 1.77x | 1.8 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XBT/USD | 45278.6 | 63.827 | 62.868 | +1.13% | +0.27% | 0.96x | 0.0 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.0356 | 63.406 | 58.898 | +1.71% | +0.34% | 1.28x | 2.8 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.2593 | 62.230 | 61.163 | +1.32% | +0.48% | 0.87x | 6.2 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 11 | XRP/USD | 0.77188 | 60.802 | 64.645 | +1.39% | +0.08% | 0.57x | 0.1 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DOT/USD | 0.5837 | 59.399 | 55.868 | +2.48% | +0.36% | 1.17x | 3.4 | 2026-12-18T01:28:49.262549+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ADA/USD | 71.227 | 0.130138 | +0.38% | 0.93x |
| 2 | SUI/USD | 69.553 | 0.5703 | +0.32% | 0.50x |
| 3 | PEPE/USD | 65.007 | 3.851e-06 | +0.21% | 2.10x |
| 4 | XRP/USD | 64.645 | 0.77188 | +0.08% | 0.57x |
| 5 | XDG/USD | 63.449 | 0.0463369 | +0.12% | 1.17x |
| 6 | XBT/USD | 62.868 | 45278.6 | +0.27% | 0.96x |
| 7 | ETH/USD | 61.495 | 1449.88 | +0.10% | 4.07x |
| 8 | NEAR/USD | 61.163 | 2.2593 | +0.48% | 0.87x |
| 9 | NIGHT/USD | 58.898 | 0.0356 | +0.34% | 1.28x |
| 10 | SOL/USD | 57.234 | 56.28 | -0.04% | 1.77x |
| 11 | ZEC/USD | 55.885 | 659.02 | -0.01% | 2.13x |
| 12 | DOT/USD | 55.868 | 0.5837 | +0.36% | 1.17x |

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

- Persisted scans: 4542; predictions: 44376; observations: 2745157.
- Matured sampled outcomes across 1/6/24/48h: 132167; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 993 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50200147322 · **Generation:** 4542 · **Legacy run:** 50200147322
**Main quote time:** 2026-12-18T01:28:57.739019+00:00 · **Legacy report time:** 2026-12-18T01:29:27.762319+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.851e-06 | 77.02 | +0.21% | 2.10x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1449.88 | 77.00 | +0.10% | 4.07x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | ADA/USD | 0.130138 | 72.43 | +0.38% | 0.93x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 4 | ZEC/USD | 659.02 | 67.14 | -0.01% | 2.13x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | SUI/USD | 0.5703 | 66.08 | +0.32% | 0.50x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0463369 | 65.81 | +0.12% | 1.17x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 56.28 | 64.79 | -0.04% | 1.77x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 8 | XBT/USD | 45278.6 | 63.83 | +0.27% | 0.96x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 9 | NIGHT/USD ⭐ | 0.0356 | 63.41 | +0.34% | 1.28x | STRONG 77/100 | HIGH 55/100 | Watch |
| 10 | NEAR/USD | 2.2593 | 62.23 | +0.48% | 0.87x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 11 | XRP/USD | 0.77188 | 60.80 | +0.08% | 0.57x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | DOT/USD ⭐ | 0.5837 | 59.40 | +0.36% | 1.17x | STRONG 75/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.84e-06 | 71.63 | +0.21% | 2.10x | 7054 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5837 | 71.20 | +0.36% | 1.17x | 12649 | STRONG 81/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD ⭐ | 1450.15 | 69.99 | +0.10% | 4.07x | 54484 | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0463217 | 69.26 | +0.12% | 1.17x | 9649 | STRONG 70/100 | HIGH 62/100 | Watch |
| 5 | WLD/USD | 0.2272 | 67.99 | +0.71% | 2.00x | 10651 | STRONG 74/100 | HIGH 61/100 | Watch |
| 6 | FET/USD | 0.0918 | 66.88 | +0.33% | 1.67x | 3078 | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 7 | NIGHT/USD ⭐ | 0.0356 | 65.08 | +0.34% | 1.28x | 17894 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, ETH/USD, XDG/USD, NIGHT/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
