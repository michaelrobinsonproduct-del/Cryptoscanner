# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T12:48:25.887821+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46263848422
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** df487684f349d7ef0bd5816e87186478663b865f (atomic ledger/results publication)
**Ledger generation:** 2302 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 20.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05321 | 57.125 | 60.432 | +1.04% | -0.91% | 1.13x | 3.8 | 2026-11-29T12:48:19.400254+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 2 | LIGHTER/USD | 2.64 | 53.722 | 44.520 | +3.41% | -0.64% | 2.24x | 22.7 | 2026-11-29T12:48:19.400254+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | LINK/USD | 9.13111 | 47.878 | 49.995 | +1.01% | -0.06% | 0.82x | 3.2 | 2026-11-29T12:48:19.400254+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | SENT/USD | 0.02555 | 47.081 | 37.793 | +1.34% | +0.90% | 1.48x | 5.5 | 2026-11-29T12:48:19.400254+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SYRUP/USD | 0.06581 | 33.589 | 25.264 | +0.58% | +0.02% | 1.82x | 19.8 | 2026-11-29T12:48:19.400254+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 60.432 | 0.05321 | -0.91% | 1.13x |
| 2 | LINK/USD | 49.995 | 9.13111 | -0.06% | 0.82x |
| 3 | LIGHTER/USD | 44.520 | 2.64 | -0.64% | 2.24x |
| 4 | SENT/USD | 37.793 | 0.02555 | +0.90% | 1.48x |
| 5 | SYRUP/USD | 25.264 | 0.06581 | +0.02% | 1.82x |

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

- Persisted scans: 2302; predictions: 20046; observations: 1394332.
- Matured sampled outcomes across 1/6/24/48h: 50818; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46263848422 · **Generation:** 2302 · **Legacy run:** 46263848422
**Main quote time:** 2026-11-29T12:48:25.887821+00:00 · **Legacy report time:** 2026-11-29T12:49:09.759623+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05321 | 57.13 | -0.91% | 1.13x | WEAK 39/100 | HIGH 68/100 | Watch |
| 2 | LIGHTER/USD | 2.64 | 53.72 | -0.64% | 2.24x | MODERATE 47/100 | VERY_HIGH 78/100 | Watch |
| 3 | LINK/USD | 9.13111 | 47.88 | -0.06% | 0.82x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 4 | SENT/USD ⭐ | 0.02555 | 47.08 | +0.90% | 1.48x | STRONG 79/100 | HIGH 67/100 | Watch |
| 5 | SYRUP/USD | 0.06581 | 33.59 | +0.02% | 1.82x | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.025494 | 47.10 | +0.90% | 1.48x | 5151 | STRONG 79/100 | HIGH 67/100 | Watch |

**Same-run overlap:** SENT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
