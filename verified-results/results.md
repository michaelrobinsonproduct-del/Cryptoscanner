# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T09:16:38.287270+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53117378249
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d710af76c71b1663af38e1aa28993da65e012c49 (atomic ledger/results publication)
**Ledger generation:** 6136 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0433 | 107.059 | 90.435 | +6.73% | +0.32% | 22.89x | 6.9 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 1025.79 | 80.095 | 63.547 | +1.45% | +0.31% | 3.88x | 3.2 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 35.301 | 80.068 | 62.104 | +1.62% | +0.59% | 3.22x | 5.9 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | STRK/USD | 0.07929 | 79.991 | 65.031 | +2.79% | +0.78% | 2.11x | 19.0 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | SUI/USD | 0.5542 | 77.319 | 60.599 | +0.93% | +0.34% | 26.30x | 1.8 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.74407 | 75.460 | 59.552 | +0.72% | +0.18% | 5.06x | 0.9 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.5835 | 70.275 | 77.032 | +3.45% | -0.26% | 0.46x | 4.3 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XLM/USD | 0.106694 | 62.126 | 57.226 | +0.45% | +0.28% | 1.35x | 1.8 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ETH/USD | 1604.13 | 59.349 | 57.878 | +0.42% | +0.31% | 0.99x | 0.1 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 10 | FARTCOIN/USD | 0.06236 | 58.909 | 65.905 | +4.56% | -0.10% | 0.35x | 12.8 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | AVAX/USD | 5.558 | 58.334 | 42.703 | +0.96% | +0.13% | 9.97x | 1.8 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SOL/USD | 60.26 | 57.757 | 60.381 | +0.89% | +0.08% | 0.70x | 1.7 | 2027-01-01T09:16:31.912129+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 90.435 | 0.0433 | +0.32% | 22.89x |
| 2 | NEAR/USD | 77.032 | 2.5835 | -0.26% | 0.46x |
| 3 | FARTCOIN/USD | 65.905 | 0.06236 | -0.10% | 0.35x |
| 4 | STRK/USD | 65.031 | 0.07929 | +0.78% | 2.11x |
| 5 | ZEC/USD | 63.547 | 1025.79 | +0.31% | 3.88x |
| 6 | VVV/USD | 62.104 | 35.301 | +0.59% | 3.22x |
| 7 | SUI/USD | 60.599 | 0.5542 | +0.34% | 26.30x |
| 8 | SOL/USD | 60.381 | 60.26 | +0.08% | 0.70x |
| 9 | XRP/USD | 59.552 | 0.74407 | +0.18% | 5.06x |
| 10 | ETH/USD | 57.878 | 1604.13 | +0.31% | 0.99x |
| 11 | XLM/USD | 57.226 | 0.106694 | +0.28% | 1.35x |
| 12 | AVAX/USD | 42.703 | 5.558 | +0.13% | 9.97x |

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

- Persisted scans: 6136; predictions: 59523; observations: 3705858.
- Matured sampled outcomes across 1/6/24/48h: 184692; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1396 (sampled only; not a success-rate estimate).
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

**Writer:** 53117378249 · **Generation:** 6136 · **Legacy run:** 53117378249
**Main quote time:** 2027-01-01T09:16:38.287270+00:00 · **Legacy report time:** 2027-01-01T09:17:21.191831+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0433 | 107.06 | +0.32% | 22.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 1025.79 | 80.09 | +0.31% | 3.88x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 35.301 | 80.07 | +0.59% | 3.22x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | STRK/USD ⭐ | 0.07929 | 79.99 | +0.78% | 2.11x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 5 | SUI/USD | 0.5542 | 77.32 | +0.34% | 26.30x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | XRP/USD | 0.74407 | 75.46 | +0.18% | 5.06x | STRONG 83/100 | HIGH 55/100 | Watch |
| 7 | NEAR/USD | 2.5835 | 70.28 | -0.26% | 0.46x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 8 | XLM/USD | 0.106694 | 62.13 | +0.28% | 1.35x | STRONG 76/100 | HIGH 55/100 | Watch |
| 9 | ETH/USD | 1604.13 | 59.35 | +0.31% | 0.99x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 10 | FARTCOIN/USD | 0.06236 | 58.91 | -0.10% | 0.35x | WEAK 29/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | AVAX/USD | 5.558 | 58.33 | +0.13% | 9.97x | STRONG 74/100 | HIGH 55/100 | Watch |
| 12 | SOL/USD | 60.26 | 57.76 | +0.08% | 0.70x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04326 | 100.00 | +0.32% | 22.89x | 16316 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.07929 | 77.21 | +0.78% | 2.11x | 12078 | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 3 | DGAI/USD | 0.75225 | 71.17 | +0.84% | 1.07x | 38463 | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |
| 4 | ZEC/USD ⭐ | 1025.72 | 70.46 | +0.31% | 3.88x | 43950 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, ZEC/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
