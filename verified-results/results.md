# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T03:49:36.196911+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51503012490
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9036e141cd29bd895704f89cded281d62ea24f34 (atomic ledger/results publication)
**Ledger generation:** 5231 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00854 | 66.436 | 46.877 | +2.15% | +1.43% | 2.24x | 11.7 | 2026-12-24T03:49:30.144059+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.16467 | 65.410 | 48.484 | +1.91% | +0.39% | 5.85x | 7.9 | 2026-12-24T03:49:30.144059+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XRP/USD | 0.77722 | 54.811 | 57.603 | +0.38% | +0.09% | 0.68x | 0.1 | 2026-12-24T03:49:30.144059+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | TAO/USD | 170.4566 | 52.733 | 60.060 | +1.00% | -0.18% | 0.36x | 3.9 | 2026-12-24T03:49:30.144059+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | USELESS/USD | 0.11777 | 46.372 | 34.495 | +1.45% | -0.62% | 4.07x | 22.1 | 2026-12-24T03:49:30.144059+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | XTEN/USD | 0.174 | 44.056 | 40.937 | +3.51% | +0.17% | 1.23x | 28.8 | 2026-12-24T03:49:30.144059+00:00 | Not calibrated | WEAK 37/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | NIGHT/USD | 0.03656 | 40.074 | 41.167 | +0.33% | -0.19% | 0.99x | 2.7 | 2026-12-24T03:49:30.144059+00:00 | Not calibrated | WEAK 25/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | UNI/USD | 4.3878 | 37.438 | 37.729 | +0.68% | +0.08% | 0.93x | 5.0 | 2026-12-24T03:49:30.144059+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 9 | CC/USD | 0.07952 | 31.197 | 38.936 | +0.66% | -0.46% | 0.46x | 2.5 | 2026-12-24T03:49:30.144059+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 60.060 | 170.4566 | -0.18% | 0.36x |
| 2 | XRP/USD | 57.603 | 0.77722 | +0.09% | 0.68x |
| 3 | ONDO/USD | 48.484 | 0.16467 | +0.39% | 5.85x |
| 4 | MON/USD | 46.877 | 0.00854 | +1.43% | 2.24x |
| 5 | NIGHT/USD | 41.167 | 0.03656 | -0.19% | 0.99x |
| 6 | XTEN/USD | 40.937 | 0.174 | +0.17% | 1.23x |
| 7 | CC/USD | 38.936 | 0.07952 | -0.46% | 0.46x |
| 8 | UNI/USD | 37.729 | 4.3878 | +0.08% | 0.93x |
| 9 | USELESS/USD | 34.495 | 0.11777 | -0.62% | 4.07x |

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

- Persisted scans: 5231; predictions: 50516; observations: 3159108.
- Matured sampled outcomes across 1/6/24/48h: 149133; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1080 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51503012490 · **Generation:** 5231 · **Legacy run:** 51503012490
**Main quote time:** 2026-12-24T03:49:36.196911+00:00 · **Legacy report time:** 2026-12-24T03:50:13.907138+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00854 | 66.44 | +1.43% | 2.24x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.16467 | 65.41 | +0.39% | 5.85x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD | 0.77722 | 54.81 | +0.09% | 0.68x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 4 | TAO/USD | 170.4566 | 52.73 | -0.18% | 0.36x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | USELESS/USD ⭐ | 0.11777 | 46.37 | -0.62% | 4.07x | MODERATE 53/100 | VERY_HIGH 78/100 | Watch |
| 6 | XTEN/USD | 0.174 | 44.06 | +0.17% | 1.23x | WEAK 37/100 | EXTREME 86/100 | Do nothing |
| 7 | NIGHT/USD | 0.03656 | 40.07 | -0.19% | 0.99x | WEAK 25/100 | HIGH 68/100 | Do nothing |
| 8 | UNI/USD | 4.3878 | 37.44 | +0.08% | 0.93x | WEAK 39/100 | HIGH 67/100 | Watch |
| 9 | CC/USD | 0.07952 | 31.20 | -0.46% | 0.46x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00854 | 61.55 | +0.95% | 2.57x | 5748 | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 2 | ONDO/USD ⭐ | 0.16473 | 61.14 | +0.79% | 7.19x | 8318 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD | 0.0498337 | 54.95 | +0.19% | 1.31x | 9745 | MODERATE 62/100 | HIGH 55/100 | Watch |
| 4 | TRX/USD | 0.284844 | 52.72 | +0.06% | 6.40x | 4930 | STRONG 71/100 | HIGH 55/100 | Watch |
| 5 | USELESS/USD ⭐ | 0.11777 | 51.16 | +0.18% | 4.07x | 3422 | STRONG 71/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** MON/USD, ONDO/USD, USELESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
