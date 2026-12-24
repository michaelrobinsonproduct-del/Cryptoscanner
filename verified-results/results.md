# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T04:40:16.308848+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51510213700
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b3b165cbd813e8d7cb343c564d1a98780ec1a80f (atomic ledger/results publication)
**Ledger generation:** 5235 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47143 | 71.859 | 57.050 | +0.29% | -0.04% | 2.66x | 0.0 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ETH/USD | 1530.65 | 69.942 | 57.768 | +0.40% | +0.03% | 2.20x | 0.1 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TAO/USD | 171.0057 | 68.979 | 62.584 | +1.33% | +0.29% | 1.49x | 3.4 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0499519 | 68.274 | 57.970 | +0.43% | -0.11% | 2.09x | 0.1 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | CC/USD | 0.08056 | 64.538 | 48.791 | +1.97% | +0.15% | 3.31x | 1.2 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 6 | XRP/USD | 0.77993 | 61.494 | 59.604 | +0.73% | -0.06% | 1.22x | 1.0 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 7 | HYPE/USD | 68.51 | 59.039 | 58.174 | +0.56% | +0.00% | 1.09x | 1.5 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.16395 | 46.658 | 44.693 | +1.46% | -0.99% | 1.69x | 9.1 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XTEN/USD | 0.1746 | 44.246 | 43.385 | +3.87% | +0.17% | 1.00x | 28.7 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | WEAK 37/100 | EXTREME 86/100 | Do nothing | WATCH |
| 10 | UNI/USD | 4.3852 | 41.220 | 36.986 | +0.62% | -0.01% | 1.43x | 5.7 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 11 | TRX/USD | 0.285173 | 38.027 | 41.956 | +0.30% | +0.00% | 0.61x | 0.0 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AUD/USD | 0.65198 | 30.308 | 39.019 | +0.30% | -0.00% | 0.13x | 2.0 | 2026-12-24T04:40:09.993128+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 62.584 | 171.0057 | +0.29% | 1.49x |
| 2 | XRP/USD | 59.604 | 0.77993 | -0.06% | 1.22x |
| 3 | HYPE/USD | 58.174 | 68.51 | +0.00% | 1.09x |
| 4 | XDG/USD | 57.970 | 0.0499519 | -0.11% | 2.09x |
| 5 | ETH/USD | 57.768 | 1530.65 | +0.03% | 2.20x |
| 6 | XBT/USD | 57.050 | 47143 | -0.04% | 2.66x |
| 7 | CC/USD | 48.791 | 0.08056 | +0.15% | 3.31x |
| 8 | ONDO/USD | 44.693 | 0.16395 | -0.99% | 1.69x |
| 9 | XTEN/USD | 43.385 | 0.1746 | +0.17% | 1.00x |
| 10 | TRX/USD | 41.956 | 0.285173 | +0.00% | 0.61x |
| 11 | AUD/USD | 39.019 | 0.65198 | -0.00% | 0.13x |
| 12 | UNI/USD | 36.986 | 4.3852 | -0.01% | 1.43x |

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

- Persisted scans: 5235; predictions: 50562; observations: 3161518.
- Matured sampled outcomes across 1/6/24/48h: 149281; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1085 (sampled only; not a success-rate estimate).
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

**Writer:** 51510213700 · **Generation:** 5235 · **Legacy run:** 51510213700
**Main quote time:** 2026-12-24T04:40:16.308848+00:00 · **Legacy report time:** 2026-12-24T04:41:03.801128+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 47143 | 71.86 | -0.04% | 2.66x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | ETH/USD | 1530.65 | 69.94 | +0.03% | 2.20x | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD ⭐ | 171.0057 | 68.98 | +0.29% | 1.49x | STRONG 89/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD | 0.0499519 | 68.27 | -0.11% | 2.09x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | CC/USD ⭐ | 0.08056 | 64.54 | +0.15% | 3.31x | STRONG 87/100 | HIGH 60/100 | Watch |
| 6 | XRP/USD | 0.77993 | 61.49 | -0.06% | 1.22x | WEAK 41/100 | HIGH 68/100 | Watch |
| 7 | HYPE/USD | 68.51 | 59.04 | +0.00% | 1.09x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 8 | ONDO/USD | 0.16395 | 46.66 | -0.99% | 1.69x | WEAK 43/100 | HIGH 61/100 | Watch |
| 9 | XTEN/USD | 0.1746 | 44.25 | +0.17% | 1.00x | WEAK 37/100 | EXTREME 86/100 | Do nothing |
| 10 | UNI/USD | 4.3852 | 41.22 | -0.01% | 1.43x | WEAK 41/100 | HIGH 66/100 | Watch |
| 11 | TRX/USD | 0.285173 | 38.03 | +0.00% | 0.61x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 12 | AUD/USD | 0.65198 | 30.31 | -0.00% | 0.13x | WEAK 20/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08067 | 64.27 | +0.15% | 3.31x | 5580 | STRONG 87/100 | HIGH 60/100 | Watch |
| 2 | TAO/USD ⭐ | 170.8401 | 58.42 | +0.29% | 1.49x | 9690 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** TAO/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
