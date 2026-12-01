# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T10:07:24.876404+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46622909613
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 8ba33c549b62e5749551605f5aecc950c49b4494 (atomic ledger/results publication)
**Ledger generation:** 2572 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.299 | 93.049 | 88.456 | +5.15% | -0.46% | 1.69x | 5.2 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 25.925 | 89.223 | 96.616 | +6.36% | -0.81% | 0.67x | 5.8 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | LINK/USD | 9.33117 | 78.269 | 64.982 | +1.43% | -0.34% | 3.87x | 0.0 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SKY/USD | 0.05295 | 76.874 | 75.861 | +6.26% | +0.42% | 0.89x | 9.5 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002941 | 74.403 | 82.647 | +4.92% | -0.61% | 0.48x | 10.2 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 6 | ADA/USD | 0.151526 | 69.046 | 71.937 | +2.95% | -0.09% | 0.76x | 3.3 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1704.73 | 66.003 | 71.860 | +2.48% | -0.34% | 0.59x | 1.0 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SOL/USD | 73.46 | 64.785 | 63.686 | +1.34% | -0.29% | 1.25x | 1.4 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | WEAK 42/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 60954 | 64.238 | 71.640 | +2.38% | -0.40% | 0.46x | 0.0 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XRP/USD | 0.95873 | 63.157 | 67.463 | +1.79% | -0.25% | 0.70x | 0.1 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6816 | 62.894 | 67.237 | +1.85% | -0.22% | 0.68x | 1.5 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | QNT/USD | 145.75 | 62.781 | 67.605 | +4.14% | -0.55% | 0.79x | 5.5 | 2026-12-01T10:07:17.089872+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 96.616 | 25.925 | -0.81% | 0.67x |
| 2 | NEAR/USD | 88.456 | 3.299 | -0.46% | 1.69x |
| 3 | PUMP/USD | 82.647 | 0.002941 | -0.61% | 0.48x |
| 4 | SKY/USD | 75.861 | 0.05295 | +0.42% | 0.89x |
| 5 | ADA/USD | 71.937 | 0.151526 | -0.09% | 0.76x |
| 6 | ETH/USD | 71.860 | 1704.73 | -0.34% | 0.59x |
| 7 | XBT/USD | 71.640 | 60954 | -0.40% | 0.46x |
| 8 | QNT/USD | 67.605 | 145.75 | -0.55% | 0.79x |
| 9 | XRP/USD | 67.463 | 0.95873 | -0.25% | 0.70x |
| 10 | SUI/USD | 67.237 | 0.6816 | -0.22% | 0.68x |
| 11 | LINK/USD | 64.982 | 9.33117 | -0.34% | 3.87x |
| 12 | SOL/USD | 63.686 | 73.46 | -0.29% | 1.25x |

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

- Persisted scans: 2572; predictions: 23060; observations: 1558864.
- Matured sampled outcomes across 1/6/24/48h: 60946; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 199 (sampled only; not a success-rate estimate).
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

**Writer:** 46622909613 · **Generation:** 2572 · **Legacy run:** 46622909613
**Main quote time:** 2026-12-01T10:07:24.876404+00:00 · **Legacy report time:** 2026-12-01T10:08:32.505569+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.299 | 93.05 | -0.46% | 1.69x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 25.925 | 89.22 | -0.81% | 0.67x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | LINK/USD | 9.33117 | 78.27 | -0.34% | 3.87x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | SKY/USD | 0.05295 | 76.87 | +0.42% | 0.89x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 5 | PUMP/USD | 0.002941 | 74.40 | -0.61% | 0.48x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 6 | ADA/USD | 0.151526 | 69.05 | -0.09% | 0.76x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD | 1704.73 | 66.00 | -0.34% | 0.59x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | SOL/USD | 73.46 | 64.79 | -0.29% | 1.25x | WEAK 42/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 60954 | 64.24 | -0.40% | 0.46x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 10 | XRP/USD | 0.95873 | 63.16 | -0.25% | 0.70x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | SUI/USD | 0.6816 | 62.89 | -0.22% | 0.68x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 12 | QNT/USD | 145.75 | 62.78 | -0.55% | 0.79x | WEAK 36/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02602 | 81.61 | +0.50% | 1.76x | 2635 | STRONG 86/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
