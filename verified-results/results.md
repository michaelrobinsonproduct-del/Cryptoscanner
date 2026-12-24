# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T22:56:09.259346+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51681225001
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e81658bd3530850d84366f5b5deb8de8bf11ddd7 (atomic ledger/results publication)
**Ledger generation:** 5319 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.003122 | 99.532 | 84.692 | +11.82% | -0.03% | 3.60x | 9.6 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.81197 | 85.944 | 88.591 | +4.87% | +0.11% | 0.68x | 1.0 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XBT/USD | 49174.3 | 85.131 | 87.301 | +4.62% | +0.21% | 0.68x | 0.0 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 61.08 | 80.498 | 76.899 | +3.25% | +0.23% | 1.25x | 1.6 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0500107 | 75.404 | 58.828 | +0.55% | +0.32% | 55.26x | 0.0 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LIGHTER/USD | 2.492 | 75.168 | 76.286 | +8.02% | +0.32% | 0.73x | 8.0 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | XLM/USD | 0.11932 | 74.486 | 73.072 | +3.57% | +0.32% | 0.98x | 3.3 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 8 | MON/USD | 0.00903 | 72.703 | 74.421 | +8.01% | -0.33% | 0.99x | 11.1 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | HYPE/USD | 70.33 | 72.201 | 76.182 | +3.23% | +0.14% | 0.53x | 2.8 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CAP/USD | 0.095179 | 68.343 | 55.831 | +3.08% | -0.50% | 7.33x | 0.1 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | MODERATE 64/100 | HIGH 66/100 | Watch | WATCH |
| 11 | ETH/USD | 1560.29 | 68.326 | 70.096 | +2.34% | +0.08% | 0.78x | 2.6 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | ENA/USD | 0.1311 | 68.299 | 75.700 | +4.05% | -0.08% | 0.30x | 15.3 | 2026-12-24T22:56:02.894982+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 88.591 | 0.81197 | +0.11% | 0.68x |
| 2 | XBT/USD | 87.301 | 49174.3 | +0.21% | 0.68x |
| 3 | PUMP/USD | 84.692 | 0.003122 | -0.03% | 3.60x |
| 4 | SOL/USD | 76.899 | 61.08 | +0.23% | 1.25x |
| 5 | LIGHTER/USD | 76.286 | 2.492 | +0.32% | 0.73x |
| 6 | HYPE/USD | 76.182 | 70.33 | +0.14% | 0.53x |
| 7 | ENA/USD | 75.700 | 0.1311 | -0.08% | 0.30x |
| 8 | MON/USD | 74.421 | 0.00903 | -0.33% | 0.99x |
| 9 | XLM/USD | 73.072 | 0.11932 | +0.32% | 0.98x |
| 10 | ETH/USD | 70.096 | 1560.29 | +0.08% | 0.78x |
| 11 | XDG/USD | 58.828 | 0.0500107 | +0.32% | 55.26x |
| 12 | CAP/USD | 55.831 | 0.095179 | -0.50% | 7.33x |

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

- Persisted scans: 5319; predictions: 51570; observations: 3212169.
- Matured sampled outcomes across 1/6/24/48h: 153052; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51681225001 · **Generation:** 5319 · **Legacy run:** 51681225001
**Main quote time:** 2026-12-24T22:56:09.259346+00:00 · **Legacy report time:** 2026-12-24T22:56:36.110562+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.003122 | 99.53 | -0.03% | 3.60x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD | 0.81197 | 85.94 | +0.11% | 0.68x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 3 | XBT/USD | 49174.3 | 85.13 | +0.21% | 0.68x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD ⭐ | 61.08 | 80.50 | +0.23% | 1.25x | STRONG 85/100 | HIGH 62/100 | Watch |
| 5 | XDG/USD | 0.0500107 | 75.40 | +0.32% | 55.26x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 6 | LIGHTER/USD | 2.492 | 75.17 | +0.32% | 0.73x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 7 | XLM/USD | 0.11932 | 74.49 | +0.32% | 0.98x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 8 | MON/USD | 0.00903 | 72.70 | -0.33% | 0.99x | WEAK 36/100 | VERY_HIGH 79/100 | Watch |
| 9 | HYPE/USD | 70.33 | 72.20 | +0.14% | 0.53x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | CAP/USD | 0.095179 | 68.34 | -0.50% | 7.33x | MODERATE 64/100 | HIGH 66/100 | Watch |
| 11 | ETH/USD | 1560.29 | 68.33 | +0.08% | 0.78x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 12 | ENA/USD | 0.1311 | 68.30 | -0.08% | 0.30x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 809.57 | 97.24 | +2.41% | 2.26x | 50735 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 61.04 | 88.52 | +0.23% | 1.25x | 33250 | STRONG 89/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD | 33.431 | 76.71 | +0.31% | 1.61x | 9436 | STRONG 83/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
