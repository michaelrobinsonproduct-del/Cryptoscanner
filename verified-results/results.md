# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T05:37:40.171386+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46583951369
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** fffc7f0be6aa52cf1b8efb83b0962054cd4a5880 (atomic ledger/results publication)
**Ledger generation:** 2545 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.347 | 90.181 | 95.446 | +8.09% | +0.38% | 0.28x | 9.1 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2775 | 88.821 | 84.404 | +4.46% | -0.14% | 1.51x | 3.7 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.792e-06 | 87.415 | 79.195 | +5.33% | +0.03% | 1.81x | 5.3 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 69.53 | 83.863 | 70.347 | +2.30% | +0.30% | 2.20x | 1.4 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | TRUMP/USD | 0.7803 | 79.822 | 66.224 | +4.64% | -0.28% | 5.61x | 6.4 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XTEN/USD | 0.14 | 77.714 | 73.282 | +5.34% | +2.29% | 0.30x | 35.7 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.00294 | 77.203 | 78.877 | +4.89% | -0.17% | 0.92x | 10.2 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6762 | 75.258 | 61.583 | +1.05% | -0.27% | 3.22x | 1.5 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XRP/USD | 0.95014 | 74.640 | 60.816 | +0.88% | -0.23% | 3.37x | 0.6 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 10 | USELESS/USD | 0.09201 | 69.629 | 69.791 | +10.22% | +0.07% | 0.95x | 25.0 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0595293 | 69.254 | 57.486 | +0.41% | -0.65% | 3.24x | 0.8 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XBT/USD | 60383.8 | 68.725 | 64.936 | +1.42% | -0.32% | 1.54x | 0.0 | 2026-12-01T05:37:32.207096+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.446 | 26.347 | +0.38% | 0.28x |
| 2 | NEAR/USD | 84.404 | 3.2775 | -0.14% | 1.51x |
| 3 | PEPE/USD | 79.195 | 3.792e-06 | +0.03% | 1.81x |
| 4 | PUMP/USD | 78.877 | 0.00294 | -0.17% | 0.92x |
| 5 | XTEN/USD | 73.282 | 0.14 | +2.29% | 0.30x |
| 6 | HYPE/USD | 70.347 | 69.53 | +0.30% | 2.20x |
| 7 | USELESS/USD | 69.791 | 0.09201 | +0.07% | 0.95x |
| 8 | TRUMP/USD | 66.224 | 0.7803 | -0.28% | 5.61x |
| 9 | XBT/USD | 64.936 | 60383.8 | -0.32% | 1.54x |
| 10 | SUI/USD | 61.583 | 0.6762 | -0.27% | 3.22x |
| 11 | XRP/USD | 60.816 | 0.95014 | -0.23% | 3.37x |
| 12 | XDG/USD | 57.486 | 0.0595293 | -0.65% | 3.24x |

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

- Persisted scans: 2545; predictions: 22736; observations: 1542395.
- Matured sampled outcomes across 1/6/24/48h: 59917; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 196 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46583951369 · **Generation:** 2545 · **Legacy run:** 46583951369
**Main quote time:** 2026-12-01T05:37:40.171386+00:00 · **Legacy report time:** 2026-12-01T05:38:47.877398+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.347 | 90.18 | +0.38% | 0.28x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | NEAR/USD | 3.2775 | 88.82 | -0.14% | 1.51x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD | 3.792e-06 | 87.42 | +0.03% | 1.81x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD ⭐ | 69.53 | 83.86 | +0.30% | 2.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | TRUMP/USD | 0.7803 | 79.82 | -0.28% | 5.61x | STRONG 70/100 | HIGH 61/100 | Watch |
| 6 | XTEN/USD | 0.14 | 77.71 | +2.29% | 0.30x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 7 | PUMP/USD | 0.00294 | 77.20 | -0.17% | 0.92x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 8 | SUI/USD | 0.6762 | 75.26 | -0.27% | 3.22x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 9 | XRP/USD | 0.95014 | 74.64 | -0.23% | 3.37x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 10 | USELESS/USD | 0.09201 | 69.63 | +0.07% | 0.95x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 11 | XDG/USD | 0.0595293 | 69.25 | -0.65% | 3.24x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 12 | XBT/USD | 60383.8 | 68.73 | -0.32% | 1.54x | MODERATE 54/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.51 | 82.02 | +0.30% | 2.20x | 20549 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
