# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T04:27:55.182931+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46224664530
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** cc93cfa8c8f8477be72e0a573cbecc4625699716 (atomic ledger/results publication)
**Ledger generation:** 2251 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05711 | 116.844 | 95.619 | +8.45% | +1.25% | 5.39x | 8.8 | 2026-11-29T04:27:50.257956+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 721.13 | 72.778 | 56.225 | +0.26% | +0.31% | 13.98x | 1.2 | 2026-11-29T04:27:50.257956+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | FUN/USD | 0.01047 | 48.943 | 51.278 | +3.56% | +0.77% | 0.38x | 9.6 | 2026-11-29T04:27:50.257956+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | LINK/USD | 9.10748 | 37.668 | 45.322 | +0.75% | -0.04% | 0.26x | 3.6 | 2026-11-29T04:27:50.257956+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | TIA/USD | 0.3322 | 33.890 | 41.981 | +1.93% | -0.15% | 0.27x | 6.0 | 2026-11-29T04:27:50.257956+00:00 | Not calibrated | WEAK 22/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | TEL/USD | 0.002314 | 27.331 | 18.460 | +0.65% | -0.56% | 2.17x | 34.6 | 2026-11-29T04:27:50.257956+00:00 | Not calibrated | WEAK 34/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | PUMP/USD | 0.002546 | 24.319 | 31.946 | +0.28% | +0.20% | 0.14x | 3.9 | 2026-11-29T04:27:50.257956+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 75/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.619 | 0.05711 | +1.25% | 5.39x |
| 2 | ZEC/USD | 56.225 | 721.13 | +0.31% | 13.98x |
| 3 | FUN/USD | 51.278 | 0.01047 | +0.77% | 0.38x |
| 4 | LINK/USD | 45.322 | 9.10748 | -0.04% | 0.26x |
| 5 | TIA/USD | 41.981 | 0.3322 | -0.15% | 0.27x |
| 6 | PUMP/USD | 31.946 | 0.002546 | +0.20% | 0.14x |
| 7 | TEL/USD | 18.460 | 0.002314 | -0.56% | 2.17x |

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

- Persisted scans: 2251; predictions: 19787; observations: 1363276.
- Matured sampled outcomes across 1/6/24/48h: 49218; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46224664530 · **Generation:** 2251 · **Legacy run:** 46224664530
**Main quote time:** 2026-11-29T04:27:55.182931+00:00 · **Legacy report time:** 2026-11-29T04:28:33.239767+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05711 | 116.84 | +1.25% | 5.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 721.13 | 72.78 | +0.31% | 13.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | FUN/USD | 0.01047 | 48.94 | +0.77% | 0.38x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 4 | LINK/USD | 9.10748 | 37.67 | -0.04% | 0.26x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | TIA/USD | 0.3322 | 33.89 | -0.15% | 0.27x | WEAK 22/100 | EXTREME 88/100 | Do nothing |
| 6 | TEL/USD | 0.002314 | 27.33 | -0.56% | 2.17x | WEAK 34/100 | EXTREME 85/100 | Do nothing |
| 7 | PUMP/USD | 0.002546 | 24.32 | +0.20% | 0.14x | WEAK 32/100 | VERY_HIGH 75/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0571 | 100.00 | +1.25% | 5.39x | 21106 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 720.88 | 56.75 | +0.31% | 13.98x | 14570 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
