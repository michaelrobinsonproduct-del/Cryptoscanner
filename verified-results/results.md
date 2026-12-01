# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T00:51:27.416067+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46548362362
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 683f29c7e596000537e5438d67c08a18e553d649 (atomic ledger/results publication)
**Ledger generation:** 2516 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AKE/USD | 0.00091722 | 58.186 | 43.531 | +3.01% | +4.19% | 0.37x | 21.6 | 2026-12-01T00:51:21.935495+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 97/100 | Do nothing | WATCH |
| 2 | TRUMP/USD | 0.7476 | 51.008 | 31.554 | +0.25% | +0.89% | 3.18x | 10.7 | 2026-12-01T00:51:21.935495+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.899 | 41.983 | 21.218 | +0.52% | +1.15% | 25.52x | 31.1 | 2026-12-01T00:51:21.935495+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.07096 | 34.642 | 32.808 | +1.31% | +1.02% | 0.67x | 15.5 | 2026-12-01T00:51:21.935495+00:00 | Not calibrated | WEAK 42/100 | EXTREME 88/100 | Do nothing | WATCH |
| 5 | ASTER/USD | 0.47907 | 34.632 | 34.494 | +0.43% | -0.10% | 1.06x | 4.6 | 2026-12-01T00:51:21.935495+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 6 | XTEN/USD | 0.136 | 32.048 | 44.748 | +2.33% | -0.88% | 0.17x | 44.3 | 2026-12-01T00:51:21.935495+00:00 | Not calibrated | WEAK 6/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XTEN/USD | 44.748 | 0.136 | -0.88% | 0.17x |
| 2 | AKE/USD | 43.531 | 0.00091722 | +4.19% | 0.37x |
| 3 | ASTER/USD | 34.494 | 0.47907 | -0.10% | 1.06x |
| 4 | SYRUP/USD | 32.808 | 0.07096 | +1.02% | 0.67x |
| 5 | TRUMP/USD | 31.554 | 0.7476 | +0.89% | 3.18x |
| 6 | LIGHTER/USD | 21.218 | 2.899 | +1.15% | 25.52x |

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

- Persisted scans: 2516; predictions: 22438; observations: 1524707.
- Matured sampled outcomes across 1/6/24/48h: 58850; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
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

**Writer:** 46548362362 · **Generation:** 2516 · **Legacy run:** 46548362362
**Main quote time:** 2026-12-01T00:51:27.416067+00:00 · **Legacy report time:** 2026-12-01T00:52:23.066521+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00091722 | 58.19 | +4.19% | 0.37x | MODERATE 49/100 | EXTREME 97/100 | Do nothing |
| 2 | TRUMP/USD ⭐ | 0.7476 | 51.01 | +0.89% | 3.18x | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 3 | LIGHTER/USD ⭐ | 2.899 | 41.98 | +1.15% | 25.52x | STRONG 76/100 | VERY_HIGH 72/100 | Watch |
| 4 | SYRUP/USD | 0.07096 | 34.64 | +1.02% | 0.67x | WEAK 42/100 | EXTREME 88/100 | Do nothing |
| 5 | ASTER/USD | 0.47907 | 34.63 | -0.10% | 1.06x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 6 | XTEN/USD | 0.136 | 32.05 | -0.88% | 0.17x | WEAK 6/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.905 | 44.08 | +1.15% | 25.52x | 2748 | STRONG 77/100 | VERY_HIGH 72/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7476 | 38.81 | +0.89% | 3.18x | 4366 | STRONG 84/100 | HIGH 60/100 | Consider small entry |
| 3 | ATOM/USD | 1.1877 | 26.11 | +0.30% | 1.48x | 2458 | MODERATE 53/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** TRUMP/USD, LIGHTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
