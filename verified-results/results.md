# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-02T06:46:47.378744+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53261351933
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 30be237ca3460f598a5d2bc19d8ae7930dd8c463 (atomic ledger/results publication)
**Ledger generation:** 6225 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.07665 | 86.429 | 81.347 | +5.00% | -1.98% | 11.06x | 17.0 | 2027-01-02T06:46:44.088602+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | TAO/USD | 146.6748 | 59.969 | 62.895 | +1.49% | -0.01% | 0.71x | 5.0 | 2027-01-02T06:46:44.088602+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | MON/USD | 0.00906 | 54.220 | 43.627 | +2.84% | -0.44% | 2.28x | 22.1 | 2027-01-02T06:46:44.088602+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.75653 | 42.737 | 36.157 | +0.82% | +1.15% | 1.08x | 29.0 | 2027-01-02T06:46:44.088602+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 81.347 | 0.07665 | -1.98% | 11.06x |
| 2 | TAO/USD | 62.895 | 146.6748 | -0.01% | 0.71x |
| 3 | MON/USD | 43.627 | 0.00906 | -0.44% | 2.28x |
| 4 | DGAI/USD | 36.157 | 0.75653 | +1.15% | 1.08x |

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

- Persisted scans: 6225; predictions: 60339; observations: 3759789.
- Matured sampled outcomes across 1/6/24/48h: 188822; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1409 (sampled only; not a success-rate estimate).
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

**Writer:** 53261351933 · **Generation:** 6225 · **Legacy run:** 53261351933
**Main quote time:** 2027-01-02T06:46:47.378744+00:00 · **Legacy report time:** 2027-01-02T06:47:22.307738+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.07665 | 86.43 | -1.98% | 11.06x | MODERATE 68/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | TAO/USD | 146.6748 | 59.97 | -0.01% | 0.71x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 3 | MON/USD | 0.00906 | 54.22 | -0.44% | 2.28x | MODERATE 47/100 | VERY_HIGH 78/100 | Watch |
| 4 | DGAI/USD ⭐ | 0.75653 | 42.74 | +1.15% | 1.08x | MODERATE 56/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.75583 | 43.44 | +1.15% | 1.08x | 40366 | MODERATE 57/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
