# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T15:32:26.415238+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46679703116
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 7fd00b5d91e24a7489db3566a6eee3104864ea42 (atomic ledger/results publication)
**Ledger generation:** 2604 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.05403 | 86.428 | 72.540 | +8.43% | -0.22% | 3.51x | 16.7 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.05608 | 83.003 | 64.843 | +6.58% | +0.63% | 3.55x | 23.2 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | SENT/USD | 0.026231 | 82.662 | 64.596 | +4.99% | +0.61% | 3.82x | 2.3 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | STRONG 96/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | PUMP/USD | 0.002921 | 74.686 | 82.757 | +4.21% | +0.07% | 0.16x | 3.4 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1082 | 70.565 | 75.186 | +4.24% | +0.28% | 0.40x | 9.2 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1698.27 | 69.590 | 69.610 | +2.09% | +0.32% | 0.84x | 0.1 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | HYPE/USD | 69.47 | 69.514 | 69.010 | +2.21% | +0.46% | 0.82x | 2.9 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NEAR/USD | 3.2173 | 68.806 | 70.158 | +2.54% | +0.83% | 0.45x | 5.3 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 60934.2 | 68.314 | 70.546 | +2.35% | +0.62% | 0.47x | 1.7 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | VVV/USD | 25.084 | 65.173 | 70.770 | +2.91% | -0.04% | 0.46x | 9.2 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | SOL/USD | 73.23 | 62.067 | 61.463 | +1.02% | +0.40% | 0.86x | 1.4 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XLM/USD | 0.125837 | 59.647 | 64.540 | +1.39% | +0.39% | 0.32x | 0.1 | 2026-12-01T15:32:19.444797+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 82.757 | 0.002921 | +0.07% | 0.16x |
| 2 | ENA/USD | 75.186 | 0.1082 | +0.28% | 0.40x |
| 3 | SKY/USD | 72.540 | 0.05403 | -0.22% | 3.51x |
| 4 | VVV/USD | 70.770 | 25.084 | -0.04% | 0.46x |
| 5 | XBT/USD | 70.546 | 60934.2 | +0.62% | 0.47x |
| 6 | NEAR/USD | 70.158 | 3.2173 | +0.83% | 0.45x |
| 7 | ETH/USD | 69.610 | 1698.27 | +0.32% | 0.84x |
| 8 | HYPE/USD | 69.010 | 69.47 | +0.46% | 0.82x |
| 9 | TRUST/USD | 64.843 | 0.05608 | +0.63% | 3.55x |
| 10 | SENT/USD | 64.596 | 0.026231 | +0.61% | 3.82x |
| 11 | XLM/USD | 64.540 | 0.125837 | +0.39% | 0.32x |
| 12 | SOL/USD | 61.463 | 73.23 | +0.40% | 0.86x |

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

- Persisted scans: 2604; predictions: 23444; observations: 1578384.
- Matured sampled outcomes across 1/6/24/48h: 62304; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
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

**Writer:** 46679703116 · **Generation:** 2604 · **Legacy run:** 46679703116
**Main quote time:** 2026-12-01T15:32:26.415238+00:00 · **Legacy report time:** 2026-12-01T15:33:23.488388+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD | 0.05403 | 86.43 | -0.22% | 3.51x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 2 | TRUST/USD | 0.05608 | 83.00 | +0.63% | 3.55x | STRONG 87/100 | VERY_HIGH 79/100 | Watch |
| 3 | SENT/USD ⭐ | 0.026231 | 82.66 | +0.61% | 3.82x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | PUMP/USD | 0.002921 | 74.69 | +0.07% | 0.16x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 5 | ENA/USD | 0.1082 | 70.57 | +0.28% | 0.40x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1698.27 | 69.59 | +0.32% | 0.84x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 7 | HYPE/USD | 69.47 | 69.51 | +0.46% | 0.82x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 8 | NEAR/USD | 3.2173 | 68.81 | +0.83% | 0.45x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 60934.2 | 68.31 | +0.62% | 0.47x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 10 | VVV/USD | 25.084 | 65.17 | -0.04% | 0.46x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 11 | SOL/USD | 73.23 | 62.07 | +0.40% | 0.86x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 12 | XLM/USD | 0.125837 | 59.65 | +0.39% | 0.32x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.026265 | 90.77 | +0.61% | 3.82x | 4428 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | AKE/USD | 0.00095208 | 80.26 | +2.16% | 1.21x | 5999 | MODERATE 60/100 | EXTREME 89/100 | Do nothing |
| 3 | SPACE/USD | 0.006239 | 74.92 | +1.12% | 1.14x | 4598 | STRONG 72/100 | HIGH 67/100 | Watch |

**Same-run overlap:** SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
