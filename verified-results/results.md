# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T16:43:09.349754+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46693848716
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** c7f31f3914df8bf66e53d6e34234a901ca8fd589 (atomic ledger/results publication)
**Ledger generation:** 2611 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.126206 | 81.243 | 65.461 | +1.69% | +0.16% | 3.03x | 0.1 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1686.97 | 79.573 | 64.855 | +1.41% | -0.06% | 2.79x | 0.1 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SKY/USD | 0.0525 | 76.986 | 70.741 | +5.36% | +0.21% | 1.52x | 5.7 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 3.2385 | 74.947 | 75.373 | +3.22% | +0.08% | 0.92x | 4.3 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1082 | 72.485 | 75.165 | +4.24% | +0.09% | 0.69x | 9.2 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 60755 | 70.244 | 69.300 | +2.04% | -0.06% | 1.12x | 0.0 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 7 | BASED/USD | 0.04594 | 69.953 | 67.525 | +7.59% | +1.12% | 0.68x | 17.5 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | MODERATE 60/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | PUMP/USD | 0.002908 | 68.116 | 77.791 | +3.75% | -0.34% | 0.20x | 6.9 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | SOL/USD | 73.37 | 65.959 | 62.816 | +1.21% | +0.21% | 1.21x | 1.4 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ZEC/USD | 845.62 | 65.806 | 54.913 | +0.31% | +0.44% | 1.87x | 4.5 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XRP/USD | 0.95159 | 64.170 | 62.156 | +1.03% | -0.06% | 1.23x | 0.1 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6814 | 62.990 | 67.028 | +1.82% | +0.13% | 0.53x | 1.5 | 2026-12-01T16:43:00.750942+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 77.791 | 0.002908 | -0.34% | 0.20x |
| 2 | NEAR/USD | 75.373 | 3.2385 | +0.08% | 0.92x |
| 3 | ENA/USD | 75.165 | 0.1082 | +0.09% | 0.69x |
| 4 | SKY/USD | 70.741 | 0.0525 | +0.21% | 1.52x |
| 5 | XBT/USD | 69.300 | 60755 | -0.06% | 1.12x |
| 6 | BASED/USD | 67.525 | 0.04594 | +1.12% | 0.68x |
| 7 | SUI/USD | 67.028 | 0.6814 | +0.13% | 0.53x |
| 8 | XLM/USD | 65.461 | 0.126206 | +0.16% | 3.03x |
| 9 | ETH/USD | 64.855 | 1686.97 | -0.06% | 2.79x |
| 10 | SOL/USD | 62.816 | 73.37 | +0.21% | 1.21x |
| 11 | XRP/USD | 62.156 | 0.95159 | -0.06% | 1.23x |
| 12 | ZEC/USD | 54.913 | 845.62 | +0.44% | 1.87x |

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

- Persisted scans: 2611; predictions: 23528; observations: 1582657.
- Matured sampled outcomes across 1/6/24/48h: 62639; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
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

**Writer:** 46693848716 · **Generation:** 2611 · **Legacy run:** 46693848716
**Main quote time:** 2026-12-01T16:43:09.349754+00:00 · **Legacy report time:** 2026-12-01T16:44:00.887246+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD | 0.126206 | 81.24 | +0.16% | 3.03x | STRONG 86/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1686.97 | 79.57 | -0.06% | 2.79x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | SKY/USD ⭐ | 0.0525 | 76.99 | +0.21% | 1.52x | STRONG 93/100 | HIGH 60/100 | Consider small entry |
| 4 | NEAR/USD | 3.2385 | 74.95 | +0.08% | 0.92x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 5 | ENA/USD | 0.1082 | 72.48 | +0.09% | 0.69x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 60755 | 70.24 | -0.06% | 1.12x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 7 | BASED/USD | 0.04594 | 69.95 | +1.12% | 0.68x | MODERATE 60/100 | EXTREME 88/100 | Do nothing |
| 8 | PUMP/USD | 0.002908 | 68.12 | -0.34% | 0.20x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 9 | SOL/USD | 73.37 | 65.96 | +0.21% | 1.21x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 10 | ZEC/USD | 845.62 | 65.81 | +0.44% | 1.87x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | XRP/USD | 0.95159 | 64.17 | -0.06% | 1.23x | WEAK 42/100 | HIGH 68/100 | Watch |
| 12 | SUI/USD | 0.6814 | 62.99 | +0.13% | 0.53x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.05244 | 79.91 | +0.21% | 1.52x | 6418 | STRONG 95/100 | HIGH 60/100 | Consider small entry |
| 2 | DOT/USD | 0.6777 | 77.80 | +0.07% | 3.14x | 9182 | STRONG 84/100 | HIGH 60/100 | Watch |

**Same-run overlap:** SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
