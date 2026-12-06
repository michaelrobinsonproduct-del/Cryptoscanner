# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T02:35:56.011195+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47598488508
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 33add0430f736ca87fe4b18e4fd29ec915bb29f7 (atomic ledger/results publication)
**Ledger generation:** 3190 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 59.01 | 80.651 | 84.603 | +4.35% | +0.22% | 0.49x | 1.7 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | HYPE/USD | 60.36 | 79.288 | 72.768 | +2.78% | +2.08% | 0.61x | 3.3 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | TAO/USD | 146.6991 | 76.277 | 63.436 | +1.78% | +0.44% | 2.06x | 8.1 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1363.11 | 72.932 | 73.530 | +2.65% | +0.20% | 0.84x | 0.1 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 5 | BNB/USD | 434.83 | 68.052 | 67.294 | +2.37% | +0.32% | 0.92x | 2.3 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 6 | LINK/USD | 7.38465 | 66.390 | 63.557 | +1.56% | +0.10% | 1.23x | 4.7 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XMR/USD | 252.49 | 64.991 | 66.253 | +2.00% | +0.32% | 0.71x | 5.5 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | UNI/USD | 3.7949 | 61.427 | 61.992 | +1.34% | +0.28% | 0.81x | 4.7 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XBT/USD | 43687.7 | 61.116 | 65.724 | +1.53% | +0.28% | 0.40x | 0.0 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0450588 | 59.410 | 63.581 | +1.28% | -0.32% | 0.74x | 0.7 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | DCR/USD | 9.106 | 59.327 | 42.508 | +1.73% | +0.36% | 3.95x | 3.3 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | STRONG 85/100 | HIGH 60/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04338 | 56.606 | 55.979 | +0.56% | +1.17% | 0.48x | 4.6 | 2026-12-06T02:35:49.554063+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 84.603 | 59.01 | +0.22% | 0.49x |
| 2 | ETH/USD | 73.530 | 1363.11 | +0.20% | 0.84x |
| 3 | HYPE/USD | 72.768 | 60.36 | +2.08% | 0.61x |
| 4 | BNB/USD | 67.294 | 434.83 | +0.32% | 0.92x |
| 5 | XMR/USD | 66.253 | 252.49 | +0.32% | 0.71x |
| 6 | XBT/USD | 65.724 | 43687.7 | +0.28% | 0.40x |
| 7 | XDG/USD | 63.581 | 0.0450588 | -0.32% | 0.74x |
| 8 | LINK/USD | 63.557 | 7.38465 | +0.10% | 1.23x |
| 9 | TAO/USD | 63.436 | 146.6991 | +0.44% | 2.06x |
| 10 | UNI/USD | 61.992 | 3.7949 | +0.28% | 0.81x |
| 11 | NIGHT/USD | 55.979 | 0.04338 | +1.17% | 0.48x |
| 12 | DCR/USD | 42.508 | 9.106 | +0.36% | 3.95x |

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

- Persisted scans: 3190; predictions: 29241; observations: 1934676.
- Matured sampled outcomes across 1/6/24/48h: 81683; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 459 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47598488508 · **Generation:** 3190 · **Legacy run:** 47598488508
**Main quote time:** 2026-12-06T02:35:56.011195+00:00 · **Legacy report time:** 2026-12-06T02:36:31.267073+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 59.01 | 80.65 | +0.22% | 0.49x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 2 | HYPE/USD | 60.36 | 79.29 | +2.08% | 0.61x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 3 | TAO/USD ⭐ | 146.6991 | 76.28 | +0.44% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1363.11 | 72.93 | +0.20% | 0.84x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 5 | BNB/USD | 434.83 | 68.05 | +0.32% | 0.92x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 6 | LINK/USD ⭐ | 7.38465 | 66.39 | +0.10% | 1.23x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 7 | XMR/USD | 252.49 | 64.99 | +0.32% | 0.71x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 8 | UNI/USD | 3.7949 | 61.43 | +0.28% | 0.81x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 9 | XBT/USD | 43687.7 | 61.12 | +0.28% | 0.40x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0450588 | 59.41 | -0.32% | 0.74x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | DCR/USD | 9.106 | 59.33 | +0.36% | 3.95x | STRONG 85/100 | HIGH 60/100 | Watch |
| 12 | NIGHT/USD | 0.04338 | 56.61 | +1.17% | 0.48x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD | 0.33895 | 69.42 | +0.31% | 2.74x | 8309 | STRONG 85/100 | HIGH 61/100 | Watch |
| 2 | AAVE/USD | 77.96 | 69.01 | +0.15% | 5.75x | 10660 | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD ⭐ | 146.6925 | 63.93 | +0.44% | 2.06x | 20676 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 7.38077 | 57.90 | +0.10% | 1.23x | 21426 | MODERATE 64/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TAO/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
