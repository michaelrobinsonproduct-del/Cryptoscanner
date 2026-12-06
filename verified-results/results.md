# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T17:57:00.763494+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47681956719
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f10c47d07a6c19a566698b04f9453c436ca81017 (atomic ledger/results publication)
**Ledger generation:** 3277 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 46392.1 | 109.666 | 99.978 | +7.82% | -0.28% | 2.11x | 0.0 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0488673 | 104.287 | 99.223 | +9.84% | -0.15% | 1.58x | 1.6 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1438.68 | 102.608 | 99.965 | +8.34% | -0.16% | 1.34x | 0.1 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | INJ/USD | 5.438 | 102.405 | 97.240 | +11.46% | -0.07% | 1.55x | 5.5 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | AAVE/USD | 83.32 | 93.833 | 88.877 | +9.24% | +0.04% | 1.48x | 1.2 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 61.73 | 92.788 | 99.190 | +9.16% | -0.15% | 0.43x | 1.6 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | UNI/USD | 4.0114 | 91.150 | 95.161 | +7.12% | +0.06% | 0.57x | 5.0 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DRV/USD | 0.36002 | 90.367 | 80.368 | +9.24% | -0.10% | 2.05x | 0.6 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | STRONG 75/100 | HIGH 66/100 | Watch | WATCH |
| 9 | TAO/USD | 155.9964 | 88.732 | 97.119 | +8.23% | -0.34% | 0.33x | 5.8 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5918 | 87.632 | 91.742 | +5.49% | +0.20% | 0.49x | 3.4 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ADA/USD | 0.128825 | 86.555 | 90.477 | +5.54% | -0.10% | 0.66x | 6.7 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XRP/USD | 0.77171 | 81.991 | 87.823 | +4.70% | -0.63% | 0.73x | 0.1 | 2026-12-06T17:56:51.816372+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.978 | 46392.1 | -0.28% | 2.11x |
| 2 | ETH/USD | 99.965 | 1438.68 | -0.16% | 1.34x |
| 3 | XDG/USD | 99.223 | 0.0488673 | -0.15% | 1.58x |
| 4 | SOL/USD | 99.190 | 61.73 | -0.15% | 0.43x |
| 5 | INJ/USD | 97.240 | 5.438 | -0.07% | 1.55x |
| 6 | TAO/USD | 97.119 | 155.9964 | -0.34% | 0.33x |
| 7 | UNI/USD | 95.161 | 4.0114 | +0.06% | 0.57x |
| 8 | SUI/USD | 91.742 | 0.5918 | +0.20% | 0.49x |
| 9 | ADA/USD | 90.477 | 0.128825 | -0.10% | 0.66x |
| 10 | AAVE/USD | 88.877 | 83.32 | +0.04% | 1.48x |
| 11 | XRP/USD | 87.823 | 0.77171 | -0.63% | 0.73x |
| 12 | DRV/USD | 80.368 | 0.36002 | -0.10% | 2.05x |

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

- Persisted scans: 3277; predictions: 30285; observations: 1987485.
- Matured sampled outcomes across 1/6/24/48h: 85109; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 567 (sampled only; not a success-rate estimate).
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

**Writer:** 47681956719 · **Generation:** 3277 · **Legacy run:** 47681956719
**Main quote time:** 2026-12-06T17:57:00.763494+00:00 · **Legacy report time:** 2026-12-06T17:57:34.491742+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 46392.1 | 109.67 | -0.28% | 2.11x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XDG/USD | 0.0488673 | 104.29 | -0.15% | 1.58x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1438.68 | 102.61 | -0.16% | 1.34x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | INJ/USD | 5.438 | 102.41 | -0.07% | 1.55x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | AAVE/USD | 83.32 | 93.83 | +0.04% | 1.48x | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | SOL/USD | 61.73 | 92.79 | -0.15% | 0.43x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 7 | UNI/USD | 4.0114 | 91.15 | +0.06% | 0.57x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 8 | DRV/USD | 0.36002 | 90.37 | -0.10% | 2.05x | STRONG 75/100 | HIGH 66/100 | Watch |
| 9 | TAO/USD | 155.9964 | 88.73 | -0.34% | 0.33x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 10 | SUI/USD | 0.5918 | 87.63 | +0.20% | 0.49x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 11 | ADA/USD | 0.128825 | 86.55 | -0.10% | 0.66x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 12 | XRP/USD | 0.77171 | 81.99 | -0.63% | 0.73x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.9467 | 94.06 | +0.20% | 1.57x | 26006 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
