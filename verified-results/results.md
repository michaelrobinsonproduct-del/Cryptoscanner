# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T20:43:13.012209+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49642087674
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ab812d4925803cd6509d68af97875decbd139f58 (atomic ledger/results publication)
**Ledger generation:** 4292 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.154 | 100.854 | 90.099 | +7.59% | +0.15% | 2.00x | 8.6 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.09987 | 93.844 | 96.495 | +9.75% | -0.67% | 1.07x | 7.0 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 3 | LINK/USD | 7.14451 | 88.362 | 79.050 | +3.70% | +0.23% | 1.82x | 3.7 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | CRV/USD | 0.12376 | 87.291 | 74.462 | +6.15% | -0.43% | 5.58x | 10.5 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.3802 | 81.309 | 78.487 | +3.69% | +0.37% | 1.10x | 4.6 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HYPE/USD | 63.93 | 80.537 | 87.239 | +4.94% | -0.02% | 0.34x | 4.7 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | CC/USD | 0.07302 | 75.492 | 67.858 | +4.39% | +0.21% | 1.66x | 5.5 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ADA/USD | 0.121923 | 71.328 | 68.629 | +3.59% | +0.07% | 1.24x | 7.1 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | LTC/USD | 40.56 | 70.319 | 70.556 | +2.40% | -0.61% | 1.28x | 2.5 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 10 | FARTCOIN/USD | 0.05793 | 67.709 | 78.452 | +6.27% | -0.82% | 0.34x | 8.6 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ETH/USD | 1406.99 | 64.918 | 66.819 | +1.69% | -0.10% | 0.86x | 0.1 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75677 | 63.793 | 65.498 | +1.53% | +0.19% | 0.73x | 0.4 | 2026-12-15T20:43:05.382173+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.495 | 0.09987 | -0.67% | 1.07x |
| 2 | VVV/USD | 90.099 | 23.154 | +0.15% | 2.00x |
| 3 | HYPE/USD | 87.239 | 63.93 | -0.02% | 0.34x |
| 4 | LINK/USD | 79.050 | 7.14451 | +0.23% | 1.82x |
| 5 | NEAR/USD | 78.487 | 2.3802 | +0.37% | 1.10x |
| 6 | FARTCOIN/USD | 78.452 | 0.05793 | -0.82% | 0.34x |
| 7 | CRV/USD | 74.462 | 0.12376 | -0.43% | 5.58x |
| 8 | LTC/USD | 70.556 | 40.56 | -0.61% | 1.28x |
| 9 | ADA/USD | 68.629 | 0.121923 | +0.07% | 1.24x |
| 10 | CC/USD | 67.858 | 0.07302 | +0.21% | 1.66x |
| 11 | ETH/USD | 66.819 | 1406.99 | -0.10% | 0.86x |
| 12 | XRP/USD | 65.498 | 0.75677 | +0.19% | 0.73x |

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

- Persisted scans: 4292; predictions: 41416; observations: 2595469.
- Matured sampled outcomes across 1/6/24/48h: 122477; gap abstentions: 38359. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49642087674 · **Generation:** 4292 · **Legacy run:** 49642087674
**Main quote time:** 2026-12-15T20:43:13.012209+00:00 · **Legacy report time:** 2026-12-15T20:43:36.986557+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.154 | 100.85 | +0.15% | 2.00x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ALGO/USD | 0.09987 | 93.84 | -0.67% | 1.07x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 3 | LINK/USD ⭐ | 7.14451 | 88.36 | +0.23% | 1.82x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | CRV/USD | 0.12376 | 87.29 | -0.43% | 5.58x | MODERATE 69/100 | VERY_HIGH 72/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.3802 | 81.31 | +0.37% | 1.10x | STRONG 86/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD | 63.93 | 80.54 | -0.02% | 0.34x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 7 | CC/USD ⭐ | 0.07302 | 75.49 | +0.21% | 1.66x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 8 | ADA/USD ⭐ | 0.121923 | 71.33 | +0.07% | 1.24x | STRONG 71/100 | HIGH 62/100 | Watch |
| 9 | LTC/USD | 40.56 | 70.32 | -0.61% | 1.28x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 10 | FARTCOIN/USD | 0.05793 | 67.71 | -0.82% | 0.34x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | ETH/USD | 1406.99 | 64.92 | -0.10% | 0.86x | WEAK 37/100 | HIGH 68/100 | Watch |
| 12 | XRP/USD | 0.75677 | 63.79 | +0.19% | 0.73x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.38 | 90.06 | +0.37% | 1.10x | 25172 | STRONG 90/100 | HIGH 62/100 | Watch |
| 2 | VVV/USD ⭐ | 23.159 | 86.42 | +0.15% | 2.00x | 9241 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | CC/USD ⭐ | 0.07298 | 85.96 | +0.21% | 1.66x | 7938 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | LINK/USD ⭐ | 7.14451 | 85.31 | +0.23% | 1.82x | 9116 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 5 | INJ/USD | 4.804 | 82.64 | +0.15% | 1.19x | 5339 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 6 | ADA/USD ⭐ | 0.121923 | 78.95 | +0.07% | 1.24x | 7476 | STRONG 74/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, LINK/USD, NEAR/USD, CC/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
