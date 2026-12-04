# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T19:31:49.256945+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47407989663
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 122c44dc573263b43443f88cfe68de703e48b15a (atomic ledger/results publication)
**Ledger generation:** 3035 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 601; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDC/USD | 0.02568 | 92.978 | 78.560 | +7.00% | -0.12% | 5.64x | 15.6 | 2026-12-04T19:31:44.477210+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 23.006 | 74.064 | 56.342 | +1.49% | +0.54% | 5.97x | 12.2 | 2026-12-04T19:31:44.477210+00:00 | Not calibrated | STRONG 87/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XAUT/USD | 3757.7 | 68.602 | 53.495 | +1.36% | +0.02% | 9.44x | 0.8 | 2026-12-04T19:31:44.477210+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PAXG/USD | 3755.32 | 55.145 | 58.994 | +1.26% | -0.03% | 0.63x | 1.4 | 2026-12-04T19:31:44.477210+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | PIEVERSE/USD | 2.8472 | 51.645 | 60.866 | +11.04% | -0.57% | 0.36x | 35.6 | 2026-12-04T19:31:44.477210+00:00 | Not calibrated | WEAK 16/100 | EXTREME 93/100 | Do nothing | WATCH |
| 6 | ARB/USD | 0.1223 | 49.035 | 47.561 | +1.92% | -1.45% | 1.87x | 16.4 | 2026-12-04T19:31:44.477210+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 7 | WIF/USD | 0.1368 | 31.908 | 37.718 | +1.33% | -0.58% | 0.71x | 7.3 | 2026-12-04T19:31:44.477210+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 8 | MORPHO/USD | 1.62263 | 17.622 | 30.125 | +0.50% | -0.63% | 0.07x | 15.4 | 2026-12-04T19:31:44.477210+00:00 | Not calibrated | WEAK 9/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDC/USD | 78.560 | 0.02568 | -0.12% | 5.64x |
| 2 | PIEVERSE/USD | 60.866 | 2.8472 | -0.57% | 0.36x |
| 3 | PAXG/USD | 58.994 | 3755.32 | -0.03% | 0.63x |
| 4 | VVV/USD | 56.342 | 23.006 | +0.54% | 5.97x |
| 5 | XAUT/USD | 53.495 | 3757.7 | +0.02% | 9.44x |
| 6 | ARB/USD | 47.561 | 0.1223 | -1.45% | 1.87x |
| 7 | WIF/USD | 37.718 | 0.1368 | -0.58% | 0.71x |
| 8 | MORPHO/USD | 30.125 | 1.62263 | -0.63% | 0.07x |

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

- Persisted scans: 3035; predictions: 27624; observations: 1840765.
- Matured sampled outcomes across 1/6/24/48h: 76183; gap abstentions: 30378. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47407989663 · **Generation:** 3035 · **Legacy run:** 47407989663
**Main quote time:** 2026-12-04T19:31:49.256945+00:00 · **Legacy report time:** 2026-12-04T19:32:21.347043+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD | 0.02568 | 92.98 | -0.12% | 5.64x | STRONG 71/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD ⭐ | 23.006 | 74.06 | +0.54% | 5.97x | STRONG 97/100 | HIGH 61/100 | Consider small entry |
| 3 | XAUT/USD | 3757.7 | 68.60 | +0.02% | 9.44x | STRONG 79/100 | HIGH 55/100 | Watch |
| 4 | PAXG/USD | 3755.32 | 55.15 | -0.03% | 0.63x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | PIEVERSE/USD | 2.8472 | 51.65 | -0.57% | 0.36x | WEAK 16/100 | EXTREME 93/100 | Do nothing |
| 6 | ARB/USD | 0.1223 | 49.03 | -1.45% | 1.87x | WEAK 40/100 | VERY_HIGH 71/100 | Do nothing |
| 7 | WIF/USD | 0.1368 | 31.91 | -0.58% | 0.71x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 8 | MORPHO/USD | 1.62263 | 17.62 | -0.63% | 0.07x | WEAK 9/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.058 | 65.50 | +0.54% | 5.97x | 9986 | STRONG 93/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
