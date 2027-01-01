# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T02:53:43.650073+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53077690507
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c680c1cf1ddec104e84ba8ed0b2e1865c53e2750 (atomic ledger/results publication)
**Ledger generation:** 6110 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRIFT/USD | 0.006358 | 69.709 | 71.000 | +6.30% | +0.22% | 0.76x | 7.9 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.1384 | 62.085 | 54.136 | +3.02% | +0.15% | 1.72x | 9.4 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07774 | 61.764 | 53.366 | +0.78% | +2.14% | 0.77x | 14.2 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 4 | HYPE/USD | 70.38 | 61.375 | 58.291 | +0.57% | +0.46% | 1.08x | 1.4 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 5 | VVV/USD | 34.944 | 55.097 | 54.709 | +0.59% | +0.62% | 0.73x | 8.9 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TIA/USD | 0.248 | 55.063 | 43.173 | +2.27% | +0.08% | 2.15x | 8.1 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 7 | TAO/USD | 154.0823 | 53.946 | 55.519 | +1.04% | -0.00% | 0.84x | 13.5 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | SOL/USD | 59.97 | 53.289 | 56.979 | +0.40% | +0.22% | 0.52x | 1.7 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4055 | 52.644 | 36.395 | +0.39% | +0.25% | 3.56x | 4.3 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 10 | UNI/USD | 4.8304 | 45.541 | 48.604 | +0.82% | +0.77% | 0.31x | 3.1 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | WLD/USD | 0.2302 | 43.566 | 47.304 | +2.04% | +0.22% | 0.52x | 8.7 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XMR/USD | 397.68 | 42.866 | 48.016 | +0.52% | +0.10% | 0.43x | 4.8 | 2027-01-01T02:53:35.855719+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DRIFT/USD | 71.000 | 0.006358 | +0.22% | 0.76x |
| 2 | HYPE/USD | 58.291 | 70.38 | +0.46% | 1.08x |
| 3 | SOL/USD | 56.979 | 59.97 | +0.22% | 0.52x |
| 4 | TAO/USD | 55.519 | 154.0823 | -0.00% | 0.84x |
| 5 | VVV/USD | 54.709 | 34.944 | +0.62% | 0.73x |
| 6 | ONDO/USD | 54.136 | 0.1384 | +0.15% | 1.72x |
| 7 | STRK/USD | 53.366 | 0.07774 | +2.14% | 0.77x |
| 8 | UNI/USD | 48.604 | 4.8304 | +0.77% | 0.31x |
| 9 | XMR/USD | 48.016 | 397.68 | +0.10% | 0.43x |
| 10 | WLD/USD | 47.304 | 0.2302 | +0.22% | 0.52x |
| 11 | TIA/USD | 43.173 | 0.248 | +0.08% | 2.15x |
| 12 | PEARL/USD | 36.395 | 1.4055 | +0.25% | 3.56x |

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

- Persisted scans: 6110; predictions: 59225; observations: 3690103.
- Matured sampled outcomes across 1/6/24/48h: 183417; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1356 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53077690507 · **Generation:** 6110 · **Legacy run:** 53077690507
**Main quote time:** 2027-01-01T02:53:43.650073+00:00 · **Legacy report time:** 2027-01-01T02:54:34.173775+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRIFT/USD | 0.006358 | 69.71 | +0.22% | 0.76x | MODERATE 65/100 | VERY_HIGH 74/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.1384 | 62.08 | +0.15% | 1.72x | STRONG 76/100 | HIGH 55/100 | Watch |
| 3 | STRK/USD | 0.07774 | 61.76 | +2.14% | 0.77x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 4 | HYPE/USD ⭐ | 70.38 | 61.38 | +0.46% | 1.08x | STRONG 76/100 | HIGH 62/100 | Watch |
| 5 | VVV/USD | 34.944 | 55.10 | +0.62% | 0.73x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | TIA/USD ⭐ | 0.248 | 55.06 | +0.08% | 2.15x | STRONG 83/100 | HIGH 67/100 | Watch |
| 7 | TAO/USD | 154.0823 | 53.95 | -0.00% | 0.84x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | SOL/USD | 59.97 | 53.29 | +0.22% | 0.52x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEARL/USD | 1.4055 | 52.64 | +0.25% | 3.56x | STRONG 81/100 | HIGH 60/100 | Watch |
| 10 | UNI/USD | 4.8304 | 45.54 | +0.77% | 0.31x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | WLD/USD | 0.2302 | 43.57 | +0.22% | 0.52x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 12 | XMR/USD | 397.68 | 42.87 | +0.10% | 0.43x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.13841 | 66.29 | +0.15% | 1.72x | 8670 | STRONG 73/100 | HIGH 61/100 | Watch |
| 2 | TIA/USD ⭐ | 0.248 | 61.78 | +0.08% | 2.15x | 2669 | STRONG 86/100 | HIGH 67/100 | Watch |
| 3 | HYPE/USD ⭐ | 70.43 | 55.72 | +0.46% | 1.08x | 16196 | STRONG 73/100 | HIGH 62/100 | Watch |
| 4 | LTC/USD | 40.05 | 50.71 | +0.18% | 1.49x | 12924 | MODERATE 60/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ONDO/USD, HYPE/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
