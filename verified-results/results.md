# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T04:31:59.895938+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53088100537
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 563b8d92d94f7f05b2570c396f7c5b6864fb12dc (atomic ledger/results publication)
**Ledger generation:** 6117 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.08025 | 106.020 | 81.974 | +4.03% | +1.81% | 15.78x | 2.5 | 2027-01-01T04:31:53.365516+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00909 | 73.597 | 67.100 | +4.97% | +1.45% | 0.92x | 11.0 | 2027-01-01T04:31:53.365516+00:00 | Not calibrated | MODERATE 62/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.13709 | 63.034 | 48.502 | +2.05% | +0.00% | 2.45x | 7.3 | 2027-01-01T04:31:53.365516+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.725e-06 | 54.665 | 39.397 | +0.27% | +0.05% | 2.58x | 2.7 | 2027-01-01T04:31:53.365516+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 70.39 | 53.401 | 57.681 | +0.59% | +0.31% | 0.42x | 2.8 | 2027-01-01T04:31:53.365516+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | VVV/USD | 35.082 | 50.057 | 57.514 | +0.99% | +0.29% | 0.11x | 8.8 | 2027-01-01T04:31:53.365516+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DRIFT/USD | 0.006535 | 49.814 | 67.583 | +9.26% | -3.54% | 1.00x | 16.8 | 2027-01-01T04:31:53.365516+00:00 | Not calibrated | WEAK 25/100 | EXTREME 90/100 | Do nothing | WATCH |
| 8 | NEAR/USD | 2.5141 | 48.189 | 57.321 | +0.67% | -0.18% | 0.18x | 4.8 | 2027-01-01T04:31:53.365516+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | XMR/USD | 398.59 | 43.091 | 49.210 | +0.75% | -0.01% | 0.39x | 6.0 | 2027-01-01T04:31:53.365516+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.5238 | 33.377 | 39.684 | +0.44% | -0.13% | 0.44x | 1.9 | 2027-01-01T04:31:53.365516+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 81.974 | 0.08025 | +1.81% | 15.78x |
| 2 | DRIFT/USD | 67.583 | 0.006535 | -3.54% | 1.00x |
| 3 | MON/USD | 67.100 | 0.00909 | +1.45% | 0.92x |
| 4 | HYPE/USD | 57.681 | 70.39 | +0.31% | 0.42x |
| 5 | VVV/USD | 57.514 | 35.082 | +0.29% | 0.11x |
| 6 | NEAR/USD | 57.321 | 2.5141 | -0.18% | 0.18x |
| 7 | XMR/USD | 49.210 | 398.59 | -0.01% | 0.39x |
| 8 | ONDO/USD | 48.502 | 0.13709 | +0.00% | 2.45x |
| 9 | DOT/USD | 39.684 | 0.5238 | -0.13% | 0.44x |
| 10 | PEPE/USD | 39.397 | 3.725e-06 | +0.05% | 2.58x |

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

- Persisted scans: 6117; predictions: 59305; observations: 3694345.
- Matured sampled outcomes across 1/6/24/48h: 183740; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1372 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53088100537 · **Generation:** 6117 · **Legacy run:** 53088100537
**Main quote time:** 2027-01-01T04:31:59.895938+00:00 · **Legacy report time:** 2027-01-01T04:32:50.387013+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.08025 | 106.02 | +1.81% | 15.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.00909 | 73.60 | +1.45% | 0.92x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 3 | ONDO/USD | 0.13709 | 63.03 | +0.00% | 2.45x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD | 3.725e-06 | 54.66 | +0.05% | 2.58x | STRONG 72/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 70.39 | 53.40 | +0.31% | 0.42x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | VVV/USD | 35.082 | 50.06 | +0.29% | 0.11x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 7 | DRIFT/USD | 0.006535 | 49.81 | -3.54% | 1.00x | WEAK 25/100 | EXTREME 90/100 | Do nothing |
| 8 | NEAR/USD | 2.5141 | 48.19 | -0.18% | 0.18x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | XMR/USD | 398.59 | 43.09 | -0.01% | 0.39x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | DOT/USD | 0.5238 | 33.38 | -0.13% | 0.44x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.08025 | 98.43 | +1.81% | 15.78x | 13751 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XRP/USD | 0.73982 | 61.18 | +0.07% | 2.88x | 25099 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
