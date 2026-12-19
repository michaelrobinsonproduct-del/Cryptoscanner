# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T00:07:09.633606+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50414577495
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4a365c1f2323b715181d3d7184d02c5e39130bb7 (atomic ledger/results publication)
**Ledger generation:** 4630 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1522.24 | 69.837 | 58.498 | +0.50% | +0.16% | 2.05x | 0.1 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 2 | LINK/USD | 7.86713 | 64.654 | 55.029 | +0.41% | +0.33% | 1.80x | 5.7 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 28.392 | 62.307 | 57.826 | +0.73% | +0.70% | 1.10x | 4.6 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 4 | SOL/USD | 57.95 | 61.179 | 57.292 | +0.45% | +0.31% | 1.23x | 1.7 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 5 | AAVE/USD | 97.27 | 60.752 | 41.500 | +0.99% | +0.85% | 7.89x | 7.2 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0480147 | 59.636 | 44.044 | +0.26% | +0.12% | 3.31x | 0.3 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5927 | 58.706 | 56.645 | +0.36% | +0.49% | 0.96x | 1.7 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TAO/USD | 165.0721 | 56.475 | 55.162 | +0.52% | +0.32% | 0.97x | 6.9 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.77252 | 54.763 | 56.792 | +0.32% | +0.26% | 0.67x | 0.9 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ADA/USD | 0.131461 | 54.106 | 46.485 | +0.28% | +0.42% | 1.55x | 7.0 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 11 | AVAX/USD | 6.071 | 53.143 | 37.978 | +0.31% | +0.03% | 8.07x | 6.6 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 12 | UNI/USD | 4.3649 | 45.133 | 39.492 | +0.35% | +0.02% | 1.55x | 7.8 | 2026-12-19T00:07:01.748084+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 58.498 | 1522.24 | +0.16% | 2.05x |
| 2 | VVV/USD | 57.826 | 28.392 | +0.70% | 1.10x |
| 3 | SOL/USD | 57.292 | 57.95 | +0.31% | 1.23x |
| 4 | XRP/USD | 56.792 | 0.77252 | +0.26% | 0.67x |
| 5 | SUI/USD | 56.645 | 0.5927 | +0.49% | 0.96x |
| 6 | TAO/USD | 55.162 | 165.0721 | +0.32% | 0.97x |
| 7 | LINK/USD | 55.029 | 7.86713 | +0.33% | 1.80x |
| 8 | ADA/USD | 46.485 | 0.131461 | +0.42% | 1.55x |
| 9 | XDG/USD | 44.044 | 0.0480147 | +0.12% | 3.31x |
| 10 | AAVE/USD | 41.500 | 97.27 | +0.85% | 7.89x |
| 11 | UNI/USD | 39.492 | 4.3649 | +0.02% | 1.55x |
| 12 | AVAX/USD | 37.978 | 6.071 | +0.03% | 8.07x |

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

- Persisted scans: 4630; predictions: 45424; observations: 2797999.
- Matured sampled outcomes across 1/6/24/48h: 134962; gap abstentions: 42835. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50414577495 · **Generation:** 4630 · **Legacy run:** 50414577495
**Main quote time:** 2026-12-19T00:07:09.633606+00:00 · **Legacy report time:** 2026-12-19T00:07:39.708785+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1522.24 | 69.84 | +0.16% | 2.05x | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | LINK/USD ⭐ | 7.86713 | 64.65 | +0.33% | 1.80x | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 28.392 | 62.31 | +0.70% | 1.10x | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | SOL/USD ⭐ | 57.95 | 61.18 | +0.31% | 1.23x | STRONG 76/100 | HIGH 62/100 | Watch |
| 5 | AAVE/USD | 97.27 | 60.75 | +0.85% | 7.89x | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0480147 | 59.64 | +0.12% | 3.31x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD | 0.5927 | 58.71 | +0.49% | 0.96x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 8 | TAO/USD | 165.0721 | 56.48 | +0.32% | 0.97x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD | 0.77252 | 54.76 | +0.26% | 0.67x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | ADA/USD | 0.131461 | 54.11 | +0.42% | 1.55x | STRONG 72/100 | HIGH 55/100 | Watch |
| 11 | AVAX/USD | 6.071 | 53.14 | +0.03% | 8.07x | STRONG 72/100 | HIGH 55/100 | Watch |
| 12 | UNI/USD | 4.3649 | 45.13 | +0.02% | 1.55x | MODERATE 58/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1522.92 | 63.16 | +0.16% | 2.05x | 53012 | STRONG 87/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 57.95 | 55.82 | +0.31% | 1.23x | 38410 | STRONG 73/100 | HIGH 62/100 | Watch |
| 3 | XBT/USD | 45804.1 | 55.20 | +0.07% | 1.08x | 173674 | MODERATE 53/100 | HIGH 62/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0480073 | 54.18 | +0.12% | 3.31x | 6711 | STRONG 82/100 | HIGH 55/100 | Watch |
| 5 | LTC/USD | 41.84 | 52.74 | +0.19% | 8.66x | 15863 | STRONG 71/100 | HIGH 55/100 | Watch |
| 6 | LINK/USD ⭐ | 7.86713 | 52.39 | +0.33% | 1.80x | 6551 | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 7 | VVV/USD ⭐ | 28.392 | 48.27 | +0.70% | 1.10x | 11503 | MODERATE 69/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ETH/USD, LINK/USD, VVV/USD, SOL/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
