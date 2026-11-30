# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T23:31:41.931530+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46537076103
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 3293b3ac21791dc5adae419b302f36de09a64e38 (atomic ledger/results publication)
**Ledger generation:** 2508 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 67.73 | 91.368 | 73.180 | +2.81% | +0.64% | 6.43x | 3.0 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TRUMP/USD | 0.7521 | 86.738 | 72.606 | +6.08% | +0.13% | 2.35x | 10.6 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0591437 | 86.244 | 75.450 | +2.97% | -0.23% | 2.19x | 0.6 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.002777 | 85.495 | 72.108 | +4.32% | -0.32% | 3.13x | 3.6 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04944 | 84.396 | 71.109 | +5.53% | -0.34% | 7.76x | 8.1 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | STRONG 72/100 | HIGH 66/100 | Watch | WATCH |
| 6 | PEPE/USD | 3.574e-06 | 79.172 | 62.632 | +2.97% | +0.31% | 4.27x | 2.8 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XLM/USD | 0.124276 | 79.171 | 64.646 | +1.85% | -0.09% | 2.53x | 0.1 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 8 | NEAR/USD | 3.0899 | 78.776 | 85.238 | +4.60% | -0.54% | 0.62x | 3.9 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | DRV/USD | 0.40938 | 76.240 | 75.546 | +10.31% | +1.03% | 0.55x | 11.5 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | RE/USD | 0.2201 | 75.107 | 72.433 | +10.91% | -1.34% | 1.94x | 14.1 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SPACE/USD | 0.005988 | 73.864 | 71.960 | +10.64% | -0.13% | 1.26x | 10.0 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | SOL/USD | 72.36 | 72.096 | 64.516 | +1.46% | +0.00% | 1.76x | 1.4 | 2026-11-30T23:31:33.334961+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 85.238 | 3.0899 | -0.54% | 0.62x |
| 2 | DRV/USD | 75.546 | 0.40938 | +1.03% | 0.55x |
| 3 | XDG/USD | 75.450 | 0.0591437 | -0.23% | 2.19x |
| 4 | HYPE/USD | 73.180 | 67.73 | +0.64% | 6.43x |
| 5 | TRUMP/USD | 72.606 | 0.7521 | +0.13% | 2.35x |
| 6 | RE/USD | 72.433 | 0.2201 | -1.34% | 1.94x |
| 7 | PUMP/USD | 72.108 | 0.002777 | -0.32% | 3.13x |
| 8 | SPACE/USD | 71.960 | 0.005988 | -0.13% | 1.26x |
| 9 | SKY/USD | 71.109 | 0.04944 | -0.34% | 7.76x |
| 10 | XLM/USD | 64.646 | 0.124276 | -0.09% | 2.53x |
| 11 | SOL/USD | 64.516 | 72.36 | +0.00% | 1.76x |
| 12 | PEPE/USD | 62.632 | 3.574e-06 | +0.31% | 4.27x |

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

- Persisted scans: 2508; predictions: 22392; observations: 1519828.
- Matured sampled outcomes across 1/6/24/48h: 58553; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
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

**Writer:** 46537076103 · **Generation:** 2508 · **Legacy run:** 46537076103
**Main quote time:** 2026-11-30T23:31:41.931530+00:00 · **Legacy report time:** 2026-11-30T23:32:49.098071+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 67.73 | 91.37 | +0.64% | 6.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.7521 | 86.74 | +0.13% | 2.35x | STRONG 93/100 | HIGH 66/100 | Watch |
| 3 | XDG/USD | 0.0591437 | 86.24 | -0.23% | 2.19x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | PUMP/USD | 0.002777 | 85.50 | -0.32% | 3.13x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | SKY/USD | 0.04944 | 84.40 | -0.34% | 7.76x | STRONG 72/100 | HIGH 66/100 | Watch |
| 6 | PEPE/USD ⭐ | 3.574e-06 | 79.17 | +0.31% | 4.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | XLM/USD | 0.124276 | 79.17 | -0.09% | 2.53x | STRONG 70/100 | HIGH 61/100 | Watch |
| 8 | NEAR/USD | 3.0899 | 78.78 | -0.54% | 0.62x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 9 | DRV/USD | 0.40938 | 76.24 | +1.03% | 0.55x | MODERATE 63/100 | VERY_HIGH 81/100 | Watch |
| 10 | RE/USD | 0.2201 | 75.11 | -1.34% | 1.94x | MODERATE 53/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SPACE/USD | 0.005988 | 73.86 | -0.13% | 1.26x | WEAK 42/100 | VERY_HIGH 72/100 | Watch |
| 12 | SOL/USD | 72.36 | 72.10 | +0.00% | 1.76x | STRONG 71/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 841.37 | 94.47 | +0.54% | 2.31x | 29352 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 67.69 | 88.97 | +0.64% | 6.43x | 21768 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 3.583e-06 | 87.02 | +0.31% | 4.27x | 5671 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TRUMP/USD ⭐ | 0.7526 | 79.01 | +0.13% | 2.35x | 4412 | STRONG 90/100 | HIGH 66/100 | Watch |

**Same-run overlap:** HYPE/USD, TRUMP/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
