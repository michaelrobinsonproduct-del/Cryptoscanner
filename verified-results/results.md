# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T01:11:05.279452+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50198001653
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8469542b3ccff3837a29c398b3e293d237fd0465 (atomic ledger/results publication)
**Ledger generation:** 4541 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1181 | 78.125 | 62.276 | +2.25% | +0.17% | 2.63x | 17.0 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ADA/USD | 0.129938 | 67.005 | 69.429 | +2.35% | +0.46% | 0.53x | 4.0 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5688 | 61.904 | 67.669 | +1.94% | +0.32% | 0.26x | 1.8 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03535 | 61.608 | 54.004 | +1.00% | +0.06% | 1.73x | 2.8 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TAO/USD | 160.9736 | 61.062 | 60.756 | +1.17% | -0.05% | 1.05x | 4.9 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 6 | LINK/USD | 7.56322 | 60.872 | 64.181 | +1.53% | +0.36% | 0.49x | 3.1 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0462926 | 60.486 | 62.843 | +1.46% | +0.15% | 0.69x | 0.3 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77073 | 59.897 | 63.587 | +1.24% | +0.04% | 0.61x | 0.1 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.836e-06 | 57.991 | 63.580 | +2.29% | +0.50% | 0.19x | 2.6 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 56.28 | 57.112 | 57.235 | +0.45% | -0.02% | 1.00x | 1.8 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.120331 | 56.666 | 63.518 | +1.53% | +0.00% | 0.31x | 4.3 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NEAR/USD | 2.2519 | 56.294 | 60.162 | +0.99% | -0.16% | 0.70x | 3.6 | 2026-12-18T01:10:57.187551+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ADA/USD | 69.429 | 0.129938 | +0.46% | 0.53x |
| 2 | SUI/USD | 67.669 | 0.5688 | +0.32% | 0.26x |
| 3 | LINK/USD | 64.181 | 7.56322 | +0.36% | 0.49x |
| 4 | XRP/USD | 63.587 | 0.77073 | +0.04% | 0.61x |
| 5 | PEPE/USD | 63.580 | 3.836e-06 | +0.50% | 0.19x |
| 6 | XLM/USD | 63.518 | 0.120331 | +0.00% | 0.31x |
| 7 | XDG/USD | 62.843 | 0.0462926 | +0.15% | 0.69x |
| 8 | ENA/USD | 62.276 | 0.1181 | +0.17% | 2.63x |
| 9 | TAO/USD | 60.756 | 160.9736 | -0.05% | 1.05x |
| 10 | NEAR/USD | 60.162 | 2.2519 | -0.16% | 0.70x |
| 11 | SOL/USD | 57.235 | 56.28 | -0.02% | 1.00x |
| 12 | NIGHT/USD | 54.004 | 0.03535 | +0.06% | 1.73x |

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

- Persisted scans: 4541; predictions: 44364; observations: 2744558.
- Matured sampled outcomes across 1/6/24/48h: 132108; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 992 (sampled only; not a success-rate estimate).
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

**Writer:** 50198001653 · **Generation:** 4541 · **Legacy run:** 50198001653
**Main quote time:** 2026-12-18T01:11:05.279452+00:00 · **Legacy report time:** 2026-12-18T01:11:31.250243+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1181 | 78.12 | +0.17% | 2.63x | STRONG 89/100 | HIGH 61/100 | Watch |
| 2 | ADA/USD | 0.129938 | 67.01 | +0.46% | 0.53x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 3 | SUI/USD | 0.5688 | 61.90 | +0.32% | 0.26x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD | 0.03535 | 61.61 | +0.06% | 1.73x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD | 160.9736 | 61.06 | -0.05% | 1.05x | WEAK 41/100 | HIGH 68/100 | Watch |
| 6 | LINK/USD | 7.56322 | 60.87 | +0.36% | 0.49x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | XDG/USD | 0.0462926 | 60.49 | +0.15% | 0.69x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.77073 | 59.90 | +0.04% | 0.61x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEPE/USD | 3.836e-06 | 57.99 | +0.50% | 0.19x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 56.28 | 57.11 | -0.02% | 1.00x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 11 | XLM/USD | 0.120331 | 56.67 | +0.00% | 0.31x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 12 | NEAR/USD | 2.2519 | 56.29 | -0.16% | 0.70x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1181 | 71.04 | +0.17% | 2.63x | 8669 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
