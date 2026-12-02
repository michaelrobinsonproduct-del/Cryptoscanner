# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T23:38:28.108723+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46995866562
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 52b68864f20a006549fbdc1670a5e2557410f725 (atomic ledger/results publication)
**Ledger generation:** 2789 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00916 | 83.839 | 83.872 | +6.26% | +0.22% | 0.89x | 10.9 | 2026-12-02T23:38:21.815225+00:00 | Not calibrated | MODERATE 67/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PNUT/USD | 0.02953 | 56.984 | 62.298 | +6.76% | +0.07% | 0.43x | 27.2 | 2026-12-02T23:38:21.815225+00:00 | Not calibrated | WEAK 38/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | XAUT/USD | 3636.4 | 56.174 | 42.093 | +1.31% | -0.18% | 64.48x | 0.3 | 2026-12-02T23:38:21.815225+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 4 | CC/USD | 0.07533 | 47.526 | 36.727 | +0.43% | -0.24% | 2.20x | 4.0 | 2026-12-02T23:38:21.815225+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 5 | TRX/USD | 0.290834 | 46.589 | 44.719 | +0.89% | -0.08% | 1.23x | 0.0 | 2026-12-02T23:38:21.815225+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | PONS/USD | 0.122 | 43.338 | 52.947 | +5.45% | -0.08% | 0.08x | 32.9 | 2026-12-02T23:38:21.815225+00:00 | Not calibrated | WEAK 17/100 | EXTREME 100/100 | Do nothing | WATCH |
| 7 | SYRUP/USD | 0.07508 | 31.986 | 26.599 | +0.87% | +0.17% | 1.45x | 21.3 | 2026-12-02T23:38:21.815225+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | BCH/USD | 213.17 | 30.233 | 36.811 | +0.39% | +0.23% | 0.23x | 1.9 | 2026-12-02T23:38:21.815225+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 83.872 | 0.00916 | +0.22% | 0.89x |
| 2 | PNUT/USD | 62.298 | 0.02953 | +0.07% | 0.43x |
| 3 | PONS/USD | 52.947 | 0.122 | -0.08% | 0.08x |
| 4 | TRX/USD | 44.719 | 0.290834 | -0.08% | 1.23x |
| 5 | XAUT/USD | 42.093 | 3636.4 | -0.18% | 64.48x |
| 6 | BCH/USD | 36.811 | 213.17 | +0.23% | 0.23x |
| 7 | CC/USD | 36.727 | 0.07533 | -0.24% | 2.20x |
| 8 | SYRUP/USD | 26.599 | 0.07508 | +0.17% | 1.45x |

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

- Persisted scans: 2789; predictions: 25525; observations: 1691379.
- Matured sampled outcomes across 1/6/24/48h: 70876; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 353 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46995866562 · **Generation:** 2789 · **Legacy run:** 46995866562
**Main quote time:** 2026-12-02T23:38:28.108723+00:00 · **Legacy report time:** 2026-12-02T23:39:31.708967+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00916 | 83.84 | +0.22% | 0.89x | MODERATE 67/100 | HIGH 68/100 | Watch |
| 2 | PNUT/USD | 0.02953 | 56.98 | +0.07% | 0.43x | WEAK 38/100 | EXTREME 94/100 | Do nothing |
| 3 | XAUT/USD | 3636.4 | 56.17 | -0.18% | 64.48x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 4 | CC/USD | 0.07533 | 47.53 | -0.24% | 2.20x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 5 | TRX/USD | 0.290834 | 46.59 | -0.08% | 1.23x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 6 | PONS/USD | 0.122 | 43.34 | -0.08% | 0.08x | WEAK 17/100 | EXTREME 100/100 | Do nothing |
| 7 | SYRUP/USD | 0.07508 | 31.99 | +0.17% | 1.45x | WEAK 41/100 | VERY_HIGH 79/100 | Watch |
| 8 | BCH/USD | 213.17 | 30.23 | +0.23% | 0.23x | MODERATE 45/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
