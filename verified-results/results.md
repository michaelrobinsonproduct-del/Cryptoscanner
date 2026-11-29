# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T04:18:05.906041+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46223924248
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 5a2e9da01e6847c1ead6502e70c7fe8006e5f791 (atomic ledger/results publication)
**Ledger generation:** 2250 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05679 | 115.219 | 94.713 | +7.84% | +1.10% | 2.59x | 10.6 | 2026-11-29T04:18:00.829239+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 722.29 | 69.573 | 55.694 | +0.43% | -0.22% | 4.69x | 4.6 | 2026-11-29T04:18:00.829239+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | FUN/USD | 0.01042 | 41.764 | 47.774 | +3.07% | +0.10% | 0.35x | 9.6 | 2026-11-29T04:18:00.829239+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | TIA/USD | 0.3319 | 39.069 | 42.836 | +1.84% | -0.21% | 0.73x | 3.0 | 2026-11-29T04:18:00.829239+00:00 | Not calibrated | WEAK 25/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | LINK/USD | 9.10936 | 36.482 | 44.705 | +0.77% | -0.03% | 0.19x | 5.0 | 2026-11-29T04:18:00.829239+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | TRUMP/USD | 0.757 | 31.316 | 29.641 | +0.26% | +0.40% | 0.97x | 26.5 | 2026-11-29T04:18:00.829239+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002556 | 26.875 | 34.677 | +0.67% | -0.35% | 0.40x | 3.9 | 2026-11-29T04:18:00.829239+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | TEL/USD | 0.002325 | 20.209 | 30.519 | +1.13% | -0.69% | 0.31x | 17.2 | 2026-11-29T04:18:00.829239+00:00 | Not calibrated | WEAK 10/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 94.713 | 0.05679 | +1.10% | 2.59x |
| 2 | ZEC/USD | 55.694 | 722.29 | -0.22% | 4.69x |
| 3 | FUN/USD | 47.774 | 0.01042 | +0.10% | 0.35x |
| 4 | LINK/USD | 44.705 | 9.10936 | -0.03% | 0.19x |
| 5 | TIA/USD | 42.836 | 0.3319 | -0.21% | 0.73x |
| 6 | PUMP/USD | 34.677 | 0.002556 | -0.35% | 0.40x |
| 7 | TEL/USD | 30.519 | 0.002325 | -0.69% | 0.31x |
| 8 | TRUMP/USD | 29.641 | 0.757 | +0.40% | 0.97x |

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

- Persisted scans: 2250; predictions: 19780; observations: 1362668.
- Matured sampled outcomes across 1/6/24/48h: 49191; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46223924248 · **Generation:** 2250 · **Legacy run:** 46223924248
**Main quote time:** 2026-11-29T04:18:05.906041+00:00 · **Legacy report time:** 2026-11-29T04:18:55.408809+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05679 | 115.22 | +1.10% | 2.59x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZEC/USD | 722.29 | 69.57 | -0.22% | 4.69x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | FUN/USD | 0.01042 | 41.76 | +0.10% | 0.35x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 4 | TIA/USD | 0.3319 | 39.07 | -0.21% | 0.73x | WEAK 25/100 | EXTREME 88/100 | Do nothing |
| 5 | LINK/USD | 9.10936 | 36.48 | -0.03% | 0.19x | WEAK 23/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | TRUMP/USD | 0.757 | 31.32 | +0.40% | 0.97x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 7 | PUMP/USD | 0.002556 | 26.88 | -0.35% | 0.40x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | TEL/USD | 0.002325 | 20.21 | -0.69% | 0.31x | WEAK 10/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05671 | 94.67 | +1.10% | 2.59x | 21044 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
