# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T07:11:31.037879+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50245081742
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8b64683641c32537a7ed9551a8e30e7053f8459e (atomic ledger/results publication)
**Ledger generation:** 4566 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 599; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00865 | 116.252 | 90.023 | +8.53% | +2.25% | 4.77x | 11.6 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 63.69 | 82.272 | 67.429 | +1.89% | -0.03% | 24.33x | 1.6 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10304 | 74.975 | 57.831 | +0.96% | +0.43% | 2.71x | 7.8 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | LINK/USD | 7.60973 | 66.897 | 68.215 | +2.15% | +0.38% | 0.68x | 3.7 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.2726 | 65.835 | 66.457 | +1.92% | +0.26% | 0.81x | 4.0 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 6 | DOT/USD | 0.578 | 64.248 | 45.941 | +1.47% | +0.66% | 33.36x | 3.5 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 7 | AUD/USD | 0.64757 | 52.126 | 42.597 | +0.46% | -0.00% | 1.95x | 0.8 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0459555 | 51.198 | 56.872 | +0.72% | +0.35% | 0.26x | 2.1 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | TAO/USD | 159.7493 | 48.390 | 55.377 | +0.40% | -0.06% | 0.33x | 4.9 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.279932 | 46.905 | 44.368 | +0.62% | +0.01% | 1.25x | 0.7 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 11 | CC/USD | 0.07402 | 44.148 | 46.798 | +1.13% | +0.00% | 0.73x | 1.4 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | UNI/USD | 3.9944 | 33.752 | 41.067 | +0.52% | +0.32% | 0.11x | 3.3 | 2026-12-18T07:11:24.670124+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 90.023 | 0.00865 | +2.25% | 4.77x |
| 2 | LINK/USD | 68.215 | 7.60973 | +0.38% | 0.68x |
| 3 | HYPE/USD | 67.429 | 63.69 | -0.03% | 24.33x |
| 4 | NEAR/USD | 66.457 | 2.2726 | +0.26% | 0.81x |
| 5 | ALGO/USD | 57.831 | 0.10304 | +0.43% | 2.71x |
| 6 | XDG/USD | 56.872 | 0.0459555 | +0.35% | 0.26x |
| 7 | TAO/USD | 55.377 | 159.7493 | -0.06% | 0.33x |
| 8 | CC/USD | 46.798 | 0.07402 | +0.00% | 0.73x |
| 9 | DOT/USD | 45.941 | 0.578 | +0.66% | 33.36x |
| 10 | TRX/USD | 44.368 | 0.279932 | +0.01% | 1.25x |
| 11 | AUD/USD | 42.597 | 0.64757 | -0.00% | 1.95x |
| 12 | UNI/USD | 41.067 | 3.9944 | +0.32% | 0.11x |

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

- Persisted scans: 4566; predictions: 44661; observations: 2759533.
- Matured sampled outcomes across 1/6/24/48h: 133412; gap abstentions: 41003. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50245081742 · **Generation:** 4566 · **Legacy run:** 50245081742
**Main quote time:** 2026-12-18T07:11:31.037879+00:00 · **Legacy report time:** 2026-12-18T07:12:06.535068+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00865 | 116.25 | +2.25% | 4.77x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD | 63.69 | 82.27 | -0.03% | 24.33x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.10304 | 74.98 | +0.43% | 2.71x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD | 7.60973 | 66.90 | +0.38% | 0.68x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 5 | NEAR/USD | 2.2726 | 65.83 | +0.26% | 0.81x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 6 | DOT/USD ⭐ | 0.578 | 64.25 | +0.66% | 33.36x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 7 | AUD/USD | 0.64757 | 52.13 | -0.00% | 1.95x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 8 | XDG/USD | 0.0459555 | 51.20 | +0.35% | 0.26x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | TAO/USD | 159.7493 | 48.39 | -0.06% | 0.33x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.279932 | 46.91 | +0.01% | 1.25x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 11 | CC/USD | 0.07402 | 44.15 | +0.00% | 0.73x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 12 | UNI/USD | 3.9944 | 33.75 | +0.32% | 0.11x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00865 | 97.18 | +2.25% | 4.77x | 9909 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | DOT/USD ⭐ | 0.5778 | 65.21 | +0.66% | 33.36x | 10714 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD | 0.03552 | 64.91 | +0.68% | 1.89x | 17556 | STRONG 77/100 | HIGH 55/100 | Watch |

**Same-run overlap:** MON/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
