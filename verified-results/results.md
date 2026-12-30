# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T06:19:22.443514+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52693008216
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2048a99f540f127a518e2399ebd4bef1f88dc372 (atomic ledger/results publication)
**Ledger generation:** 5905 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09655 | 102.325 | 98.297 | +7.78% | +0.85% | 0.98x | 1.0 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | STRK/USD | 0.06327 | 91.914 | 87.890 | +7.82% | -1.77% | 2.29x | 11.1 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | PENGU/USD | 0.003549 | 89.374 | 88.459 | +8.30% | +0.76% | 0.71x | 5.6 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEC/USD | 935.56 | 86.715 | 96.739 | +8.18% | -0.26% | 0.13x | 6.5 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.3527 | 78.467 | 74.072 | +3.21% | +1.59% | 0.65x | 6.8 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DASH/USD | 31.041 | 69.022 | 72.740 | +6.29% | +0.58% | 0.34x | 13.3 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.04291 | 68.280 | 79.804 | +5.15% | -0.65% | 0.17x | 7.0 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 48726.1 | 67.956 | 65.238 | +1.46% | +0.07% | 1.24x | 0.0 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1577.16 | 67.004 | 73.637 | +2.67% | +0.08% | 0.30x | 0.1 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HYPE/USD | 65.89 | 58.547 | 66.236 | +1.71% | -0.21% | 0.34x | 1.5 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | UNI/USD | 4.6324 | 57.953 | 66.388 | +2.64% | +0.02% | 0.15x | 6.9 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75693 | 56.833 | 61.628 | +0.98% | -0.00% | 0.52x | 0.4 | 2026-12-30T06:19:14.304879+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.297 | 0.09655 | +0.85% | 0.98x |
| 2 | ZEC/USD | 96.739 | 935.56 | -0.26% | 0.13x |
| 3 | PENGU/USD | 88.459 | 0.003549 | +0.76% | 0.71x |
| 4 | STRK/USD | 87.890 | 0.06327 | -1.77% | 2.29x |
| 5 | NIGHT/USD | 79.804 | 0.04291 | -0.65% | 0.17x |
| 6 | NEAR/USD | 74.072 | 2.3527 | +1.59% | 0.65x |
| 7 | ETH/USD | 73.637 | 1577.16 | +0.08% | 0.30x |
| 8 | DASH/USD | 72.740 | 31.041 | +0.58% | 0.34x |
| 9 | UNI/USD | 66.388 | 4.6324 | +0.02% | 0.15x |
| 10 | HYPE/USD | 66.236 | 65.89 | -0.21% | 0.34x |
| 11 | XBT/USD | 65.238 | 48726.1 | +0.07% | 1.24x |
| 12 | XRP/USD | 61.628 | 0.75693 | -0.00% | 0.52x |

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

- Persisted scans: 5905; predictions: 56890; observations: 3566096.
- Matured sampled outcomes across 1/6/24/48h: 173372; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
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

**Writer:** 52693008216 · **Generation:** 5905 · **Legacy run:** 52693008216
**Main quote time:** 2026-12-30T06:19:22.443514+00:00 · **Legacy report time:** 2026-12-30T06:20:02.212308+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09655 | 102.33 | +0.85% | 0.98x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | STRK/USD | 0.06327 | 91.91 | -1.77% | 2.29x | STRONG 71/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | PENGU/USD | 0.003549 | 89.37 | +0.76% | 0.71x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEC/USD | 935.56 | 86.71 | -0.26% | 0.13x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.3527 | 78.47 | +1.59% | 0.65x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 6 | DASH/USD | 31.041 | 69.02 | +0.58% | 0.34x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 7 | NIGHT/USD | 0.04291 | 68.28 | -0.65% | 0.17x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD ⭐ | 48726.1 | 67.96 | +0.07% | 1.24x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1577.16 | 67.00 | +0.08% | 0.30x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 10 | HYPE/USD | 65.89 | 58.55 | -0.21% | 0.34x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | UNI/USD | 4.6324 | 57.95 | +0.02% | 0.15x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 12 | XRP/USD | 0.75693 | 56.83 | -0.00% | 0.52x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.3527 | 85.58 | +1.64% | 1.30x | 17186 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD | 0.122 | 84.22 | +0.74% | 7.02x | 3269 | STRONG 97/100 | HIGH 60/100 | Consider small entry |
| 3 | WLD/USD | 0.2484 | 73.42 | +0.24% | 2.26x | 2704 | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 48742.5 | 71.09 | +0.07% | 1.24x | 127539 | STRONG 71/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NEAR/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
