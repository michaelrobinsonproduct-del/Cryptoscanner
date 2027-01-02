# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T10:51:32.856403+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53286371717
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d9f3cec89bb3b740811e5bc896397b7ea4a89120 (atomic ledger/results publication)
**Ledger generation:** 6241 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.01651 | 79.188 | 55.532 | +9.12% | +5.35% | 0.87x | 42.6 | 2027-01-02T10:51:28.846613+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 99/100 | Do nothing | WATCH |
| 2 | PUMP/USD | 0.003546 | 48.798 | 50.224 | +0.60% | -1.09% | 1.40x | 8.5 | 2027-01-02T10:51:28.846613+00:00 | Not calibrated | WEAK 44/100 | HIGH 65/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.75637 | 40.316 | 39.423 | +0.80% | +0.20% | 0.99x | 21.6 | 2027-01-02T10:51:28.846613+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | CAP/USD | 0.089601 | 38.786 | 41.625 | +1.25% | -0.07% | 0.75x | 5.1 | 2027-01-02T10:51:28.846613+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | NIGHT/USD | 0.04124 | 35.059 | 43.634 | +1.18% | +0.02% | 0.13x | 2.4 | 2027-01-02T10:51:28.846613+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FIGHT/USD | 55.532 | 0.01651 | +5.35% | 0.87x |
| 2 | PUMP/USD | 50.224 | 0.003546 | -1.09% | 1.40x |
| 3 | NIGHT/USD | 43.634 | 0.04124 | +0.02% | 0.13x |
| 4 | CAP/USD | 41.625 | 0.089601 | -0.07% | 0.75x |
| 5 | DGAI/USD | 39.423 | 0.75637 | +0.20% | 0.99x |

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

- Persisted scans: 6241; predictions: 60436; observations: 3769485.
- Matured sampled outcomes across 1/6/24/48h: 189354; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53286371717 · **Generation:** 6241 · **Legacy run:** 53286371717
**Main quote time:** 2027-01-02T10:51:32.856403+00:00 · **Legacy report time:** 2027-01-02T10:52:07.282635+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.01651 | 79.19 | +5.35% | 0.87x | MODERATE 55/100 | EXTREME 99/100 | Do nothing |
| 2 | PUMP/USD | 0.003546 | 48.80 | -1.09% | 1.40x | WEAK 44/100 | HIGH 65/100 | Watch |
| 3 | DGAI/USD | 0.75637 | 40.32 | +0.20% | 0.99x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 4 | CAP/USD | 0.089601 | 38.79 | -0.07% | 0.75x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |
| 5 | NIGHT/USD | 0.04124 | 35.06 | +0.02% | 0.13x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |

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
