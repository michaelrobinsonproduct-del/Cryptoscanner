# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T04:46:35.706183+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53089641991
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b939dfaba3131ba46a945b1fa10fcb63fc733249 (atomic ledger/results publication)
**Ledger generation:** 6118 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.08044 | 86.625 | 73.738 | +4.28% | -0.42% | 5.23x | 22.4 | 2027-01-01T04:46:27.653830+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.5168 | 62.649 | 58.676 | +0.78% | +0.36% | 1.22x | 3.6 | 2027-01-01T04:46:27.653830+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 3 | MON/USD | 0.00906 | 60.715 | 64.581 | +4.62% | -0.33% | 0.78x | 11.0 | 2027-01-01T04:46:27.653830+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | HYPE/USD | 70.3 | 54.827 | 57.490 | +0.46% | -0.07% | 0.77x | 1.4 | 2027-01-01T04:46:27.653830+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | VVV/USD | 35.103 | 53.410 | 57.395 | +1.05% | +0.07% | 0.57x | 9.4 | 2027-01-01T04:46:27.653830+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ONDO/USD | 0.13696 | 51.703 | 47.809 | +1.95% | -0.16% | 1.47x | 7.3 | 2027-01-01T04:46:27.653830+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DRIFT/USD | 0.00634 | 43.410 | 66.691 | +6.00% | -3.23% | 0.29x | 12.6 | 2027-01-01T04:46:27.653830+00:00 | Not calibrated | WEAK 22/100 | EXTREME 98/100 | Do nothing | WATCH |
| 8 | XMR/USD | 398.69 | 41.371 | 48.616 | +0.78% | +0.16% | 0.20x | 7.3 | 2027-01-01T04:46:27.653830+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 73.738 | 0.08044 | -0.42% | 5.23x |
| 2 | DRIFT/USD | 66.691 | 0.00634 | -3.23% | 0.29x |
| 3 | MON/USD | 64.581 | 0.00906 | -0.33% | 0.78x |
| 4 | NEAR/USD | 58.676 | 2.5168 | +0.36% | 1.22x |
| 5 | HYPE/USD | 57.490 | 70.3 | -0.07% | 0.77x |
| 6 | VVV/USD | 57.395 | 35.103 | +0.07% | 0.57x |
| 7 | XMR/USD | 48.616 | 398.69 | +0.16% | 0.20x |
| 8 | ONDO/USD | 47.809 | 0.13696 | -0.16% | 1.47x |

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

- Persisted scans: 6118; predictions: 59313; observations: 3694951.
- Matured sampled outcomes across 1/6/24/48h: 183798; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1374 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53089641991 · **Generation:** 6118 · **Legacy run:** 53089641991
**Main quote time:** 2027-01-01T04:46:35.706183+00:00 · **Legacy report time:** 2027-01-01T04:47:17.070825+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.08044 | 86.62 | -0.42% | 5.23x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 2 | NEAR/USD ⭐ | 2.5168 | 62.65 | +0.36% | 1.22x | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | MON/USD | 0.00906 | 60.71 | -0.33% | 0.78x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | HYPE/USD | 70.3 | 54.83 | -0.07% | 0.77x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 5 | VVV/USD | 35.103 | 53.41 | +0.07% | 0.57x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | ONDO/USD | 0.13696 | 51.70 | -0.16% | 1.47x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 7 | DRIFT/USD | 0.00634 | 43.41 | -3.23% | 0.29x | WEAK 22/100 | EXTREME 98/100 | Do nothing |
| 8 | XMR/USD | 398.69 | 41.37 | +0.16% | 0.20x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.5134 | 54.52 | +0.36% | 1.22x | 19994 | STRONG 72/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
