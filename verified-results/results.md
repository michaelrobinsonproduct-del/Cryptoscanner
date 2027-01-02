# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T12:37:32.581488+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53297519335
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2456ff3980ce5343dc4e1fdeb19c7bb51c7eb306 (atomic ledger/results publication)
**Ledger generation:** 6249 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLD/USD | 0.2206 | 66.673 | 48.023 | +2.56% | +0.73% | 3.69x | 13.7 | 2027-01-02T12:37:29.526720+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 2 | CAP/USD | 0.091254 | 62.804 | 56.761 | +3.12% | -0.08% | 1.64x | 1.0 | 2027-01-02T12:37:29.526720+00:00 | Not calibrated | MODERATE 51/100 | HIGH 66/100 | Watch | WATCH |
| 3 | STRK/USD | 0.074 | 56.208 | 59.865 | +1.37% | -0.88% | 1.08x | 9.4 | 2027-01-02T12:37:29.526720+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.36 | 52.782 | 61.328 | +5.70% | -0.08% | 0.19x | 22.3 | 2027-01-02T12:37:29.526720+00:00 | Not calibrated | WEAK 21/100 | EXTREME 93/100 | Do nothing | WATCH |
| 5 | DGAI/USD | 0.75435 | 49.428 | 47.444 | +0.53% | +0.27% | 1.06x | 1.7 | 2027-01-02T12:37:29.526720+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.10754 | 49.230 | 58.377 | +0.88% | +0.04% | 0.07x | 5.6 | 2027-01-02T12:37:29.526720+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 61.328 | 0.36 | -0.08% | 0.19x |
| 2 | STRK/USD | 59.865 | 0.074 | -0.88% | 1.08x |
| 3 | ALGO/USD | 58.377 | 0.10754 | +0.04% | 0.07x |
| 4 | CAP/USD | 56.761 | 0.091254 | -0.08% | 1.64x |
| 5 | WLD/USD | 48.023 | 0.2206 | +0.73% | 3.69x |
| 6 | DGAI/USD | 47.444 | 0.75435 | +0.27% | 1.06x |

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

- Persisted scans: 6249; predictions: 60492; observations: 3774333.
- Matured sampled outcomes across 1/6/24/48h: 189610; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 53297519335 · **Generation:** 6249 · **Legacy run:** 53297519335
**Main quote time:** 2027-01-02T12:37:32.581488+00:00 · **Legacy report time:** 2027-01-02T12:38:10.894721+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2206 | 66.67 | +0.73% | 3.69x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | CAP/USD | 0.091254 | 62.80 | -0.08% | 1.64x | MODERATE 51/100 | HIGH 66/100 | Watch |
| 3 | STRK/USD | 0.074 | 56.21 | -0.88% | 1.08x | WEAK 38/100 | HIGH 68/100 | Watch |
| 4 | GRASS/USD | 0.36 | 52.78 | -0.08% | 0.19x | WEAK 21/100 | EXTREME 93/100 | Do nothing |
| 5 | DGAI/USD ⭐ | 0.75435 | 49.43 | +0.27% | 1.06x | STRONG 70/100 | HIGH 62/100 | Watch |
| 6 | ALGO/USD | 0.10754 | 49.23 | +0.04% | 0.07x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WLD/USD ⭐ | 0.2196 | 61.46 | +0.73% | 3.69x | 4178 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 2 | DGAI/USD ⭐ | 0.75478 | 40.88 | +0.27% | 1.06x | 41338 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** WLD/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
