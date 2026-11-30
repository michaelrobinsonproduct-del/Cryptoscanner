# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T20:41:01.855372+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46508466826
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b81aea7ad01100c36e15ace488dc130704a81ec1 (atomic ledger/results publication)
**Ledger generation:** 2491 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XTEN/USD | 0.1439 | 88.088 | 63.806 | +2.64% | +5.49% | 0.93x | 6.9 | 2026-11-30T20:40:53.164351+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | SPACE/USD | 0.005793 | 83.941 | 71.516 | +7.04% | +0.71% | 1.89x | 10.4 | 2026-11-30T20:40:53.164351+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Consider small entry | WATCH |
| 3 | ZEC/USD | 774.35 | 70.762 | 74.088 | +3.19% | +0.70% | 0.32x | 6.5 | 2026-11-30T20:40:53.164351+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | BASED/USD | 0.04272 | 65.219 | 68.950 | +8.45% | +0.54% | 0.36x | 14.0 | 2026-11-30T20:40:53.164351+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.7388 | 63.397 | 59.748 | +4.20% | -0.03% | 1.38x | 10.8 | 2026-11-30T20:40:53.164351+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | XDG/USD | 0.057887 | 56.693 | 59.645 | +0.78% | +0.39% | 0.51x | 0.4 | 2026-11-30T20:40:53.164351+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.9664 | 54.875 | 54.539 | +0.42% | +0.88% | 0.60x | 6.8 | 2026-11-30T20:40:53.164351+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | DOT/USD | 0.6395 | 44.451 | 40.683 | +1.40% | +0.63% | 1.06x | 4.7 | 2026-11-30T20:40:53.164351+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0996 | 41.138 | 33.119 | +0.30% | +0.61% | 1.50x | 10.1 | 2026-11-30T20:40:53.164351+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 10 | AAVE/USD | 93 | 38.203 | 43.150 | +1.52% | +0.46% | 0.27x | 7.5 | 2026-11-30T20:40:53.164351+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | W/USD | 0.0089 | 17.576 | 25.404 | +0.45% | +0.11% | 0.16x | 18.0 | 2026-11-30T20:40:53.164351+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 74.088 | 774.35 | +0.70% | 0.32x |
| 2 | SPACE/USD | 71.516 | 0.005793 | +0.71% | 1.89x |
| 3 | BASED/USD | 68.950 | 0.04272 | +0.54% | 0.36x |
| 4 | XTEN/USD | 63.806 | 0.1439 | +5.49% | 0.93x |
| 5 | TRUMP/USD | 59.748 | 0.7388 | -0.03% | 1.38x |
| 6 | XDG/USD | 59.645 | 0.057887 | +0.39% | 0.51x |
| 7 | NEAR/USD | 54.539 | 2.9664 | +0.88% | 0.60x |
| 8 | AAVE/USD | 43.150 | 93 | +0.46% | 0.27x |
| 9 | DOT/USD | 40.683 | 0.6395 | +0.63% | 1.06x |
| 10 | ENA/USD | 33.119 | 0.0996 | +0.61% | 1.50x |
| 11 | W/USD | 25.404 | 0.0089 | +0.11% | 0.16x |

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

- Persisted scans: 2491; predictions: 22206; observations: 1509458.
- Matured sampled outcomes across 1/6/24/48h: 57882; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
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

**Writer:** 46508466826 · **Generation:** 2491 · **Legacy run:** 46508466826
**Main quote time:** 2026-11-30T20:41:01.855372+00:00 · **Legacy report time:** 2026-11-30T20:41:48.363540+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD | 0.1439 | 88.09 | +5.49% | 0.93x | STRONG 74/100 | VERY_HIGH 72/100 | Watch |
| 2 | SPACE/USD ⭐ | 0.005793 | 83.94 | +0.71% | 1.89x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 3 | ZEC/USD | 774.35 | 70.76 | +0.70% | 0.32x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 4 | BASED/USD | 0.04272 | 65.22 | +0.54% | 0.36x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 5 | TRUMP/USD | 0.7388 | 63.40 | -0.03% | 1.38x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 6 | XDG/USD | 0.057887 | 56.69 | +0.39% | 0.51x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.9664 | 54.87 | +0.88% | 0.60x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 8 | DOT/USD | 0.6395 | 44.45 | +0.63% | 1.06x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 9 | ENA/USD | 0.0996 | 41.14 | +0.61% | 1.50x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 10 | AAVE/USD | 93 | 38.20 | +0.46% | 0.27x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 11 | W/USD | 0.0089 | 17.58 | +0.11% | 0.16x | WEAK 24/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SPACE/USD ⭐ | 0.005793 | 76.70 | +0.71% | 1.89x | 4111 | STRONG 88/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** SPACE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
