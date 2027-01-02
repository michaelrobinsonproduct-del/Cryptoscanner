# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T06:17:53.860616+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53258293068
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5b131396906f765f886035813cfd1db692f2fdc0 (atomic ledger/results publication)
**Ledger generation:** 6223 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.07599 | 71.034 | 74.732 | +4.10% | +1.01% | 0.13x | 15.8 | 2027-01-02T06:17:50.389013+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | TAO/USD | 146.3249 | 57.732 | 57.757 | +1.24% | +0.26% | 0.87x | 11.9 | 2027-01-02T06:17:50.389013+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 3 | MON/USD | 0.0091 | 45.368 | 46.757 | +3.29% | +0.66% | 0.53x | 22.0 | 2027-01-02T06:17:50.389013+00:00 | Not calibrated | WEAK 43/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | SKY/USD | 0.04316 | 34.655 | 33.490 | +0.70% | +0.56% | 0.84x | 7.0 | 2027-01-02T06:17:50.389013+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 5 | CAP/USD | 0.088841 | 27.288 | 27.242 | +0.39% | -0.75% | 1.38x | 19.9 | 2027-01-02T06:17:50.389013+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 74.732 | 0.07599 | +1.01% | 0.13x |
| 2 | TAO/USD | 57.757 | 146.3249 | +0.26% | 0.87x |
| 3 | MON/USD | 46.757 | 0.0091 | +0.66% | 0.53x |
| 4 | SKY/USD | 33.490 | 0.04316 | +0.56% | 0.84x |
| 5 | CAP/USD | 27.242 | 0.088841 | -0.75% | 1.38x |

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

- Persisted scans: 6223; predictions: 60331; observations: 3758577.
- Matured sampled outcomes across 1/6/24/48h: 188749; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53258293068 · **Generation:** 6223 · **Legacy run:** 53258293068
**Main quote time:** 2027-01-02T06:17:53.860616+00:00 · **Legacy report time:** 2027-01-02T06:18:31.360418+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.07599 | 71.03 | +1.01% | 0.13x | MODERATE 61/100 | VERY_HIGH 76/100 | Watch |
| 2 | TAO/USD | 146.3249 | 57.73 | +0.26% | 0.87x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 3 | MON/USD | 0.0091 | 45.37 | +0.66% | 0.53x | WEAK 43/100 | EXTREME 87/100 | Do nothing |
| 4 | SKY/USD | 0.04316 | 34.66 | +0.56% | 0.84x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 5 | CAP/USD | 0.088841 | 27.29 | -0.75% | 1.38x | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing |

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
