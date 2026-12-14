# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T01:26:12.436762+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49190944916
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9c11c191625481e9a1229f811aab5bf12f14f449 (atomic ledger/results publication)
**Ledger generation:** 4058 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 723.69 | 70.691 | 54.694 | +0.30% | +0.20% | 3.17x | 4.8 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ETH/USD | 1473.48 | 68.669 | 57.034 | +0.30% | +0.02% | 2.15x | 0.1 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XDG/USD | 0.0479961 | 55.817 | 40.587 | +0.27% | +0.05% | 3.07x | 1.0 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.5167 | 54.970 | 55.576 | +0.42% | +0.28% | 0.80x | 4.8 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TAO/USD | 148.7828 | 54.877 | 39.323 | +0.34% | +0.11% | 4.80x | 6.0 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 6 | UNI/USD | 3.9934 | 54.674 | 49.175 | +0.95% | +0.60% | 1.25x | 3.5 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XPL/USD | 0.0268 | 54.517 | 42.494 | +1.94% | +1.25% | 1.58x | 7.5 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04758 | 52.044 | 35.853 | +0.78% | +0.27% | 2.48x | 4.2 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 9 | QNT/USD | 119.67 | 51.152 | 33.970 | +0.28% | +0.44% | 3.44x | 10.0 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CC/USD | 0.07089 | 41.061 | 40.919 | +1.08% | +0.23% | 0.90x | 1.4 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.656e-06 | 37.517 | 42.088 | +1.02% | -0.03% | 0.56x | 2.7 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | ALGO/USD | 0.09361 | 36.902 | 41.737 | +0.71% | +0.47% | 0.28x | 8.6 | 2026-12-14T01:26:03.690875+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 57.034 | 1473.48 | +0.02% | 2.15x |
| 2 | NEAR/USD | 55.576 | 2.5167 | +0.28% | 0.80x |
| 3 | ZEC/USD | 54.694 | 723.69 | +0.20% | 3.17x |
| 4 | UNI/USD | 49.175 | 3.9934 | +0.60% | 1.25x |
| 5 | XPL/USD | 42.494 | 0.0268 | +1.25% | 1.58x |
| 6 | PEPE/USD | 42.088 | 3.656e-06 | -0.03% | 0.56x |
| 7 | ALGO/USD | 41.737 | 0.09361 | +0.47% | 0.28x |
| 8 | CC/USD | 40.919 | 0.07089 | +0.23% | 0.90x |
| 9 | XDG/USD | 40.587 | 0.0479961 | +0.05% | 3.07x |
| 10 | TAO/USD | 39.323 | 148.7828 | +0.11% | 4.80x |
| 11 | HBAR/USD | 35.853 | 0.04758 | +0.27% | 2.48x |
| 12 | QNT/USD | 33.970 | 119.67 | +0.44% | 3.44x |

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

- Persisted scans: 4058; predictions: 38907; observations: 2455272.
- Matured sampled outcomes across 1/6/24/48h: 114927; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 974 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49190944916 · **Generation:** 4058 · **Legacy run:** 49190944916
**Main quote time:** 2026-12-14T01:26:12.436762+00:00 · **Legacy report time:** 2026-12-14T01:26:54.024962+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 723.69 | 70.69 | +0.20% | 3.17x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD | 1473.48 | 68.67 | +0.02% | 2.15x | STRONG 79/100 | HIGH 55/100 | Watch |
| 3 | XDG/USD | 0.0479961 | 55.82 | +0.05% | 3.07x | STRONG 73/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD | 2.5167 | 54.97 | +0.28% | 0.80x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 5 | TAO/USD ⭐ | 148.7828 | 54.88 | +0.11% | 4.80x | STRONG 82/100 | HIGH 55/100 | Watch |
| 6 | UNI/USD ⭐ | 3.9934 | 54.67 | +0.60% | 1.25x | STRONG 72/100 | HIGH 55/100 | Watch |
| 7 | XPL/USD ⭐ | 0.0268 | 54.52 | +1.25% | 1.58x | STRONG 82/100 | HIGH 60/100 | Consider small entry |
| 8 | HBAR/USD | 0.04758 | 52.04 | +0.27% | 2.48x | STRONG 81/100 | HIGH 60/100 | Watch |
| 9 | QNT/USD | 119.67 | 51.15 | +0.44% | 3.44x | STRONG 76/100 | HIGH 61/100 | Watch |
| 10 | CC/USD | 0.07089 | 41.06 | +0.23% | 0.90x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 11 | PEPE/USD | 3.656e-06 | 37.52 | -0.03% | 0.56x | WEAK 24/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | ALGO/USD | 0.09361 | 36.90 | +0.47% | 0.28x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XPL/USD ⭐ | 0.02698 | 61.16 | +1.25% | 1.58x | 4028 | STRONG 81/100 | HIGH 66/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 723.1 | 54.95 | +0.20% | 3.17x | 10164 | STRONG 82/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 57.53 | 53.73 | +0.14% | 1.67x | 25671 | MODERATE 62/100 | HIGH 55/100 | Watch |
| 4 | UNI/USD ⭐ | 3.9885 | 49.74 | +0.60% | 1.25x | 7767 | STRONG 70/100 | HIGH 55/100 | Watch |
| 5 | TAO/USD ⭐ | 148.6814 | 46.52 | +0.11% | 4.80x | 4211 | STRONG 78/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, TAO/USD, UNI/USD, XPL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
