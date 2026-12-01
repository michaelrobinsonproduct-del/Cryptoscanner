# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T15:12:42.888132+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46675732674
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 635b5e257016ce8b88b807f75f55f1309cd72699 (atomic ledger/results publication)
**Ledger generation:** 2602 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002916 | 89.027 | 79.788 | +4.03% | -1.15% | 17.42x | 6.9 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | STRONG 75/100 | HIGH 65/100 | Watch | WATCH |
| 2 | VVV/USD | 25.289 | 83.860 | 77.490 | +3.75% | -1.73% | 6.19x | 7.5 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | STRONG 72/100 | HIGH 65/100 | Do nothing | WATCH |
| 3 | SKY/USD | 0.05394 | 81.345 | 75.326 | +8.25% | -1.20% | 2.20x | 11.1 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | WLFI/USD | 0.01453 | 73.272 | 66.372 | +11.09% | +1.40% | 0.99x | 27.9 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | XBT/USD | 60778.6 | 72.500 | 69.578 | +2.08% | -0.61% | 1.60x | 0.0 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ETH/USD | 1697.84 | 72.052 | 69.429 | +2.07% | -0.82% | 1.67x | 0.1 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1081 | 69.395 | 74.486 | +4.14% | -1.63% | 1.31x | 9.3 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | MODERATE 55/100 | HIGH 65/100 | Do nothing | WATCH |
| 8 | HYPE/USD | 69.43 | 62.734 | 69.316 | +2.15% | -1.60% | 1.14x | 1.4 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 9 | XLM/USD | 0.125421 | 60.146 | 60.490 | +1.05% | -0.43% | 1.18x | 3.5 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | SOL/USD | 73.16 | 59.801 | 60.786 | +0.92% | -0.57% | 1.19x | 1.4 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 11 | NEAR/USD | 3.2069 | 59.379 | 68.145 | +2.21% | -1.24% | 0.75x | 4.7 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | DOT/USD | 0.6725 | 59.283 | 47.973 | +1.91% | -0.74% | 2.56x | 1.5 | 2026-12-01T15:12:37.085516+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 79.788 | 0.002916 | -1.15% | 17.42x |
| 2 | VVV/USD | 77.490 | 25.289 | -1.73% | 6.19x |
| 3 | SKY/USD | 75.326 | 0.05394 | -1.20% | 2.20x |
| 4 | ENA/USD | 74.486 | 0.1081 | -1.63% | 1.31x |
| 5 | XBT/USD | 69.578 | 60778.6 | -0.61% | 1.60x |
| 6 | ETH/USD | 69.429 | 1697.84 | -0.82% | 1.67x |
| 7 | HYPE/USD | 69.316 | 69.43 | -1.60% | 1.14x |
| 8 | NEAR/USD | 68.145 | 3.2069 | -1.24% | 0.75x |
| 9 | WLFI/USD | 66.372 | 0.01453 | +1.40% | 0.99x |
| 10 | SOL/USD | 60.786 | 73.16 | -0.57% | 1.19x |
| 11 | XLM/USD | 60.490 | 0.125421 | -0.43% | 1.18x |
| 12 | DOT/USD | 47.973 | 0.6725 | -0.74% | 2.56x |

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

- Persisted scans: 2602; predictions: 23420; observations: 1577164.
- Matured sampled outcomes across 1/6/24/48h: 62220; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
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

**Writer:** 46675732674 · **Generation:** 2602 · **Legacy run:** 46675732674
**Main quote time:** 2026-12-01T15:12:42.888132+00:00 · **Legacy report time:** 2026-12-01T15:13:50.916788+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002916 | 89.03 | -1.15% | 17.42x | STRONG 75/100 | HIGH 65/100 | Watch |
| 2 | VVV/USD | 25.289 | 83.86 | -1.73% | 6.19x | STRONG 72/100 | HIGH 65/100 | Do nothing |
| 3 | SKY/USD | 0.05394 | 81.34 | -1.20% | 2.20x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 4 | WLFI/USD | 0.01453 | 73.27 | +1.40% | 0.99x | MODERATE 57/100 | VERY_HIGH 79/100 | Watch |
| 5 | XBT/USD | 60778.6 | 72.50 | -0.61% | 1.60x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 6 | ETH/USD | 1697.84 | 72.05 | -0.82% | 1.67x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 7 | ENA/USD | 0.1081 | 69.39 | -1.63% | 1.31x | MODERATE 55/100 | HIGH 65/100 | Do nothing |
| 8 | HYPE/USD | 69.43 | 62.73 | -1.60% | 1.14x | WEAK 41/100 | VERY_HIGH 72/100 | Do nothing |
| 9 | XLM/USD | 0.125421 | 60.15 | -0.43% | 1.18x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | SOL/USD | 73.16 | 59.80 | -0.57% | 1.19x | WEAK 40/100 | HIGH 68/100 | Watch |
| 11 | NEAR/USD | 3.2069 | 59.38 | -1.24% | 0.75x | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | DOT/USD | 0.6725 | 59.28 | -0.74% | 2.56x | MODERATE 60/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
