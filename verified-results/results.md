# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T04:24:03.063800+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47034393177
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** 143911793a8cd14eed54fe1fc940a402b71b867e (atomic ledger/results publication)
**Ledger generation:** 2817 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PRO/USD | 0.2159 | 103.321 | 74.424 | +6.99% | +4.91% | 1.43x | 4.6 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2708 | 99.717 | 82.280 | +4.12% | +0.49% | 3.65x | 3.1 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | BILL/USD | 0.006009 | 77.450 | 71.278 | +5.62% | +0.75% | 1.24x | 11.6 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 4 | TAO/USD | 183.1291 | 64.840 | 50.589 | +0.83% | -0.15% | 2.96x | 8.8 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04849 | 58.808 | 51.712 | +1.70% | +0.19% | 1.62x | 8.3 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 6 | UNI/USD | 4.7979 | 58.336 | 45.200 | +1.38% | -0.37% | 4.26x | 3.8 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | INJ/USD | 6.178 | 56.114 | 51.283 | +2.56% | +0.24% | 1.36x | 6.5 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 8 | BNB/USD | 561.09 | 55.602 | 41.322 | +0.47% | -0.14% | 3.51x | 2.1 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 393.19 | 55.360 | 62.591 | +1.18% | +0.01% | 0.27x | 0.3 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1654.29 | 52.934 | 58.765 | +0.54% | -0.39% | 0.61x | 0.1 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SOL/USD | 70.91 | 52.408 | 58.566 | +0.61% | -0.36% | 0.57x | 1.4 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | HYPE/USD | 64.49 | 52.369 | 56.721 | +0.47% | -0.31% | 0.72x | 3.1 | 2026-12-03T04:23:56.624473+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 82.280 | 3.2708 | +0.49% | 3.65x |
| 2 | PRO/USD | 74.424 | 0.2159 | +4.91% | 1.43x |
| 3 | BILL/USD | 71.278 | 0.006009 | +0.75% | 1.24x |
| 4 | XMR/USD | 62.591 | 393.19 | +0.01% | 0.27x |
| 5 | ETH/USD | 58.765 | 1654.29 | -0.39% | 0.61x |
| 6 | SOL/USD | 58.566 | 70.91 | -0.36% | 0.57x |
| 7 | HYPE/USD | 56.721 | 64.49 | -0.31% | 0.72x |
| 8 | NIGHT/USD | 51.712 | 0.04849 | +0.19% | 1.62x |
| 9 | INJ/USD | 51.283 | 6.178 | +0.24% | 1.36x |
| 10 | TAO/USD | 50.589 | 183.1291 | -0.15% | 2.96x |
| 11 | UNI/USD | 45.200 | 4.7979 | -0.37% | 4.26x |
| 12 | BNB/USD | 41.322 | 561.09 | -0.14% | 3.51x |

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

- Persisted scans: 2817; predictions: 25845; observations: 1708459.
- Matured sampled outcomes across 1/6/24/48h: 71990; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 376 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47034393177 · **Generation:** 2817 · **Legacy run:** 47034393177
**Main quote time:** 2026-12-03T04:24:03.063800+00:00 · **Legacy report time:** 2026-12-03T04:25:02.445520+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PRO/USD ⭐ | 0.2159 | 103.32 | +4.91% | 1.43x | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 2 | NEAR/USD ⭐ | 3.2708 | 99.72 | +0.49% | 3.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | BILL/USD ⭐ | 0.006009 | 77.45 | +0.75% | 1.24x | STRONG 79/100 | HIGH 68/100 | Watch |
| 4 | TAO/USD | 183.1291 | 64.84 | -0.15% | 2.96x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | NIGHT/USD | 0.04849 | 58.81 | +0.19% | 1.62x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD | 4.7979 | 58.34 | -0.37% | 4.26x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | INJ/USD | 6.178 | 56.11 | +0.24% | 1.36x | STRONG 73/100 | HIGH 60/100 | Watch |
| 8 | BNB/USD | 561.09 | 55.60 | -0.14% | 3.51x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 393.19 | 55.36 | +0.01% | 0.27x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1654.29 | 52.93 | -0.39% | 0.61x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SOL/USD | 70.91 | 52.41 | -0.36% | 0.57x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | HYPE/USD | 64.49 | 52.37 | -0.31% | 0.72x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2706 | 100.00 | +0.49% | 3.65x | 18323 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PRO/USD ⭐ | 0.2158 | 88.20 | +4.20% | 1.86x | 41676 | STRONG 99/100 | VERY_HIGH 70/100 | Watch |
| 3 | BILL/USD ⭐ | 0.005987 | 77.84 | +0.75% | 1.24x | 7592 | MODERATE 69/100 | VERY_HIGH 84/100 | Watch |
| 4 | CT/USD | 0.1402 | 73.92 | +0.29% | 3.71x | 1963 | STRONG 82/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** PRO/USD, NEAR/USD, BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
