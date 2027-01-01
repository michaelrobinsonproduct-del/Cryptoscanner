# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2027-01-01T05:18:26.889653+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53092626030
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 41f8227fe4bf47311545c4b95468e41d18d0de90 (atomic ledger/results publication)
**Ledger generation:** 6120 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 606; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04112 | 84.567 | 56.753 | +1.36% | +2.56% | 51.45x | 2.4 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 2.5222 | 73.097 | 60.988 | +1.00% | +0.33% | 2.05x | 2.0 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ZAMA/USD | 0.0395 | 64.734 | 48.846 | +2.09% | +0.18% | 4.84x | 2.5 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 4 | VVV/USD | 35.232 | 63.664 | 61.360 | +1.42% | -0.17% | 1.31x | 6.5 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | MON/USD | 0.00906 | 63.160 | 64.765 | +4.62% | +0.11% | 0.78x | 11.0 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 6 | DRIFT/USD | 0.006321 | 62.706 | 64.462 | +5.68% | +0.48% | 0.59x | 12.7 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.5232 | 54.335 | 38.953 | +0.33% | +0.08% | 22.08x | 1.9 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ONDO/USD | 0.13745 | 50.921 | 48.652 | +2.31% | +0.59% | 0.93x | 10.9 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 9 | TAO/USD | 153.0215 | 49.161 | 52.847 | +0.34% | +0.25% | 0.51x | 9.1 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | STRK/USD | 0.07876 | 47.963 | 59.489 | +2.10% | -1.41% | 0.55x | 20.4 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | WEAK 19/100 | EXTREME 92/100 | Do nothing | WATCH |
| 11 | XMR/USD | 397.52 | 46.959 | 46.914 | +0.48% | -0.01% | 1.01x | 6.3 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | SHIB/USD | 2.967e-06 | 46.796 | 33.001 | +0.30% | +0.27% | 2.24x | 6.7 | 2027-01-01T05:18:18.371823+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 64.765 | 0.00906 | +0.11% | 0.78x |
| 2 | DRIFT/USD | 64.462 | 0.006321 | +0.48% | 0.59x |
| 3 | VVV/USD | 61.360 | 35.232 | -0.17% | 1.31x |
| 4 | NEAR/USD | 60.988 | 2.5222 | +0.33% | 2.05x |
| 5 | STRK/USD | 59.489 | 0.07876 | -1.41% | 0.55x |
| 6 | NIGHT/USD | 56.753 | 0.04112 | +2.56% | 51.45x |
| 7 | TAO/USD | 52.847 | 153.0215 | +0.25% | 0.51x |
| 8 | ZAMA/USD | 48.846 | 0.0395 | +0.18% | 4.84x |
| 9 | ONDO/USD | 48.652 | 0.13745 | +0.59% | 0.93x |
| 10 | XMR/USD | 46.914 | 397.52 | -0.01% | 1.01x |
| 11 | DOT/USD | 38.953 | 0.5232 | +0.08% | 22.08x |
| 12 | SHIB/USD | 33.001 | 2.967e-06 | +0.27% | 2.24x |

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

- Persisted scans: 6120; predictions: 59335; observations: 3696163.
- Matured sampled outcomes across 1/6/24/48h: 183926; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1378 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 53092626030 · **Generation:** 6120 · **Legacy run:** 53092626030
**Main quote time:** 2027-01-01T05:18:26.889653+00:00 · **Legacy report time:** 2027-01-01T05:19:09.027585+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04112 | 84.57 | +2.56% | 51.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.5222 | 73.10 | +0.33% | 2.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ZAMA/USD ⭐ | 0.0395 | 64.73 | +0.18% | 4.84x | STRONG 87/100 | HIGH 60/100 | Watch |
| 4 | VVV/USD | 35.232 | 63.66 | -0.17% | 1.31x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | MON/USD | 0.00906 | 63.16 | +0.11% | 0.78x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 6 | DRIFT/USD | 0.006321 | 62.71 | +0.48% | 0.59x | MODERATE 56/100 | EXTREME 88/100 | Do nothing |
| 7 | DOT/USD | 0.5232 | 54.34 | +0.08% | 22.08x | STRONG 72/100 | HIGH 55/100 | Watch |
| 8 | ONDO/USD | 0.13745 | 50.92 | +0.59% | 0.93x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 9 | TAO/USD | 153.0215 | 49.16 | +0.25% | 0.51x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | STRK/USD | 0.07876 | 47.96 | -1.41% | 0.55x | WEAK 19/100 | EXTREME 92/100 | Do nothing |
| 11 | XMR/USD | 397.52 | 46.96 | -0.01% | 1.01x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | SHIB/USD | 2.967e-06 | 46.80 | +0.27% | 2.24x | STRONG 78/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04113 | 75.47 | +2.56% | 51.45x | 18073 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZAMA/USD ⭐ | 0.0395 | 63.78 | +0.18% | 4.84x | 5374 | STRONG 87/100 | HIGH 60/100 | Watch |
| 3 | NEAR/USD ⭐ | 2.5222 | 62.79 | +0.33% | 2.05x | 19835 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD | 59.82 | 52.38 | +0.13% | 1.38x | 34500 | MODERATE 61/100 | HIGH 55/100 | Watch |
| 5 | PENGU/USD | 0.003591 | 50.54 | +0.69% | 1.04x | 3199 | MODERATE 60/100 | HIGH 67/100 | Watch |

**Same-run overlap:** NIGHT/USD, NEAR/USD, ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
