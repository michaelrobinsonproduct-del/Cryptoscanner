# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T01:53:00.480857+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46790275004
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** b61054ce7f07cb29d27c4eb804c5000bf2994c58 (atomic ledger/results publication)
**Ledger generation:** 2666 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 390.6 | 53.265 | 56.692 | +0.63% | +0.53% | 0.39x | 5.4 | 2026-12-02T01:52:54.182239+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.9167 | 43.704 | 36.207 | +2.76% | +1.67% | 0.91x | 37.7 | 2026-12-02T01:52:54.182239+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | TRX/USD | 0.289178 | 43.398 | 47.150 | +0.31% | +0.09% | 0.58x | 0.0 | 2026-12-02T01:52:54.182239+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SKY/USD | 0.05139 | 42.554 | 39.772 | +1.20% | -0.25% | 1.40x | 7.8 | 2026-12-02T01:52:54.182239+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 5 | WLFI/USD | 0.0148 | 41.804 | 55.293 | +4.01% | -1.60% | 0.45x | 20.3 | 2026-12-02T01:52:54.182239+00:00 | Not calibrated | WEAK 16/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | AKE/USD | 0.00095059 | 41.748 | 38.581 | +2.06% | +1.35% | 0.64x | 21.6 | 2026-12-02T01:52:54.182239+00:00 | Not calibrated | WEAK 41/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | CSPR/USD | 0.0017408 | 39.301 | 43.845 | +2.72% | -1.16% | 1.13x | 12.1 | 2026-12-02T01:52:54.182239+00:00 | Not calibrated | WEAK 25/100 | EXTREME 90/100 | Do nothing | WATCH |
| 8 | DRV/USD | 0.42231 | 29.029 | 26.846 | +1.19% | +0.79% | 0.82x | 43.0 | 2026-12-02T01:52:54.182239+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 9 | BILL/USD | 0.004288 | 22.802 | 25.593 | +0.56% | +0.42% | 0.51x | 18.7 | 2026-12-02T01:52:54.182239+00:00 | Not calibrated | WEAK 36/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | SYRUP/USD | 0.07477 | 22.771 | 28.533 | +0.46% | +0.03% | 0.41x | 13.4 | 2026-12-02T01:52:54.182239+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 56.692 | 390.6 | +0.53% | 0.39x |
| 2 | WLFI/USD | 55.293 | 0.0148 | -1.60% | 0.45x |
| 3 | TRX/USD | 47.150 | 0.289178 | +0.09% | 0.58x |
| 4 | CSPR/USD | 43.845 | 0.0017408 | -1.16% | 1.13x |
| 5 | SKY/USD | 39.772 | 0.05139 | -0.25% | 1.40x |
| 6 | AKE/USD | 38.581 | 0.00095059 | +1.35% | 0.64x |
| 7 | PIEVERSE/USD | 36.207 | 2.9167 | +1.67% | 0.91x |
| 8 | SYRUP/USD | 28.533 | 0.07477 | +0.03% | 0.41x |
| 9 | DRV/USD | 26.846 | 0.42231 | +0.79% | 0.82x |
| 10 | BILL/USD | 25.593 | 0.004288 | +0.42% | 0.51x |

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

- Persisted scans: 2666; predictions: 24140; observations: 1616262.
- Matured sampled outcomes across 1/6/24/48h: 65093; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 262 (sampled only; not a success-rate estimate).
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

**Writer:** 46790275004 · **Generation:** 2666 · **Legacy run:** 46790275004
**Main quote time:** 2026-12-02T01:53:00.480857+00:00 · **Legacy report time:** 2026-12-02T01:53:59.699596+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 390.6 | 53.27 | +0.53% | 0.39x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 2 | PIEVERSE/USD | 2.9167 | 43.70 | +1.67% | 0.91x | WEAK 37/100 | VERY_HIGH 79/100 | Watch |
| 3 | TRX/USD | 0.289178 | 43.40 | +0.09% | 0.58x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 4 | SKY/USD | 0.05139 | 42.55 | -0.25% | 1.40x | WEAK 41/100 | HIGH 66/100 | Watch |
| 5 | WLFI/USD | 0.0148 | 41.80 | -1.60% | 0.45x | WEAK 16/100 | EXTREME 92/100 | Do nothing |
| 6 | AKE/USD | 0.00095059 | 41.75 | +1.35% | 0.64x | WEAK 41/100 | EXTREME 87/100 | Do nothing |
| 7 | CSPR/USD | 0.0017408 | 39.30 | -1.16% | 1.13x | WEAK 25/100 | EXTREME 90/100 | Do nothing |
| 8 | DRV/USD | 0.42231 | 29.03 | +0.79% | 0.82x | WEAK 30/100 | VERY_HIGH 84/100 | Do nothing |
| 9 | BILL/USD | 0.004288 | 22.80 | +0.42% | 0.51x | WEAK 36/100 | EXTREME 88/100 | Do nothing |
| 10 | SYRUP/USD | 0.07477 | 22.77 | +0.03% | 0.41x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |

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
