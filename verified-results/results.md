# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T02:44:41.404508+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46342237348
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 8e88a5ac214e8958030f080d6a5d9c59b7cde494 (atomic ledger/results publication)
**Ledger generation:** 2386 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1668.6 | 78.365 | 60.259 | +0.85% | +1.02% | 2.30x | 1.4 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 71.71 | 76.566 | 58.131 | +0.55% | +0.69% | 2.72x | 1.4 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 766.53 | 75.667 | 67.158 | +2.15% | +1.11% | 1.30x | 5.7 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.94116 | 75.109 | 57.492 | +0.36% | +0.52% | 4.18x | 0.1 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SUI/USD | 0.658 | 74.553 | 56.802 | +0.37% | +0.55% | 4.28x | 1.5 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 60328.7 | 71.835 | 59.367 | +0.62% | +0.72% | 1.89x | 0.0 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | TAO/USD | 185.8807 | 71.230 | 53.153 | +0.34% | +0.62% | 3.72x | 8.5 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ZAMA/USD | 0.05535 | 69.246 | 70.831 | +6.73% | +1.42% | 0.13x | 10.8 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.546e-06 | 66.492 | 59.464 | +2.16% | +0.83% | 1.29x | 5.6 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.9812 | 63.910 | 60.080 | +0.92% | +0.87% | 0.95x | 2.7 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 11 | AVAX/USD | 6.419 | 62.392 | 43.626 | +0.52% | +0.75% | 3.34x | 1.6 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 12 | QNT/USD | 137.37 | 59.901 | 42.455 | +0.98% | +0.49% | 3.39x | 5.1 | 2026-11-30T02:44:33.198416+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZAMA/USD | 70.831 | 0.05535 | +1.42% | 0.13x |
| 2 | ZEC/USD | 67.158 | 766.53 | +1.11% | 1.30x |
| 3 | ETH/USD | 60.259 | 1668.6 | +1.02% | 2.30x |
| 4 | NEAR/USD | 60.080 | 2.9812 | +0.87% | 0.95x |
| 5 | PEPE/USD | 59.464 | 3.546e-06 | +0.83% | 1.29x |
| 6 | XBT/USD | 59.367 | 60328.7 | +0.72% | 1.89x |
| 7 | SOL/USD | 58.131 | 71.71 | +0.69% | 2.72x |
| 8 | XRP/USD | 57.492 | 0.94116 | +0.52% | 4.18x |
| 9 | SUI/USD | 56.802 | 0.658 | +0.55% | 4.28x |
| 10 | TAO/USD | 53.153 | 185.8807 | +0.62% | 3.72x |
| 11 | AVAX/USD | 43.626 | 6.419 | +0.75% | 3.34x |
| 12 | QNT/USD | 42.455 | 137.37 | +0.49% | 3.39x |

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

- Persisted scans: 2386; predictions: 20981; observations: 1445488.
- Matured sampled outcomes across 1/6/24/48h: 53851; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46342237348 · **Generation:** 2386 · **Legacy run:** 46342237348
**Main quote time:** 2026-11-30T02:44:41.404508+00:00 · **Legacy report time:** 2026-11-30T02:45:36.346690+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1668.6 | 78.36 | +1.02% | 2.30x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 71.71 | 76.57 | +0.69% | 2.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD ⭐ | 766.53 | 75.67 | +1.11% | 1.30x | STRONG 83/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.94116 | 75.11 | +0.52% | 4.18x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD | 0.658 | 74.55 | +0.55% | 4.28x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 60328.7 | 71.83 | +0.72% | 1.89x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 7 | TAO/USD | 185.8807 | 71.23 | +0.62% | 3.72x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 8 | ZAMA/USD | 0.05535 | 69.25 | +1.42% | 0.13x | MODERATE 60/100 | EXTREME 88/100 | Do nothing |
| 9 | PEPE/USD ⭐ | 3.546e-06 | 66.49 | +0.83% | 1.29x | STRONG 78/100 | HIGH 55/100 | Watch |
| 10 | NEAR/USD | 2.9812 | 63.91 | +0.87% | 0.95x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 11 | AVAX/USD | 6.419 | 62.39 | +0.75% | 3.34x | STRONG 86/100 | HIGH 55/100 | Watch |
| 12 | QNT/USD | 137.37 | 59.90 | +0.49% | 3.39x | STRONG 85/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 767.38 | 74.54 | +0.48% | 1.45x | 25841 | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.55e-06 | 73.36 | +0.68% | 3.00x | 8293 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1669.72 | 70.43 | +0.66% | 2.39x | 41219 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 60341.2 | 67.77 | +0.52% | 2.63x | 147067 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.94177 | 65.45 | +0.46% | 4.49x | 21232 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD ⭐ | 71.71 | 62.69 | +0.53% | 2.33x | 38464 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ETH/USD, SOL/USD, ZEC/USD, XRP/USD, XBT/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
