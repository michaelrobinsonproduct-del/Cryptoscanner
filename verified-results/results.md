# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T21:27:49.625066+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46748499232
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 0175e4dbd419cda1b83f9a942087a0a87c9d8753 (atomic ledger/results publication)
**Ledger generation:** 2639 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002951 | 93.254 | 87.396 | +5.28% | +0.00% | 1.59x | 6.8 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.257 | 92.572 | 80.587 | +3.81% | -0.26% | 2.33x | 2.1 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1073 | 86.801 | 70.399 | +3.37% | +0.28% | 7.35x | 9.3 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | WLFI/USD | 0.01459 | 78.997 | 75.366 | +11.54% | +0.83% | 0.95x | 13.7 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | MODERATE 64/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ETH/USD | 1678.42 | 77.099 | 61.257 | +0.90% | +0.17% | 3.79x | 0.1 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 6 | BILL/USD | 0.004594 | 73.766 | 65.099 | +11.40% | -0.11% | 1.92x | 21.8 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 85/100 | Do nothing | WATCH |
| 7 | XBT/USD | 60257.9 | 72.939 | 63.456 | +1.21% | +0.17% | 1.87x | 0.0 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 8 | HYPE/USD | 68.16 | 71.003 | 56.223 | +0.28% | -0.04% | 3.63x | 1.5 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 73.25 | 66.929 | 61.656 | +1.05% | -0.01% | 1.53x | 1.4 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CAP/USD | 0.096013 | 64.760 | 66.224 | +6.82% | +1.33% | 0.19x | 23.4 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | XLM/USD | 0.125502 | 63.645 | 59.215 | +1.12% | -0.16% | 1.52x | 1.3 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XRP/USD | 0.95686 | 61.532 | 66.073 | +1.59% | +0.01% | 0.54x | 0.1 | 2026-12-01T21:27:41.269598+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 87.396 | 0.002951 | +0.00% | 1.59x |
| 2 | NEAR/USD | 80.587 | 3.257 | -0.26% | 2.33x |
| 3 | WLFI/USD | 75.366 | 0.01459 | +0.83% | 0.95x |
| 4 | ENA/USD | 70.399 | 0.1073 | +0.28% | 7.35x |
| 5 | CAP/USD | 66.224 | 0.096013 | +1.33% | 0.19x |
| 6 | XRP/USD | 66.073 | 0.95686 | +0.01% | 0.54x |
| 7 | BILL/USD | 65.099 | 0.004594 | -0.11% | 1.92x |
| 8 | XBT/USD | 63.456 | 60257.9 | +0.17% | 1.87x |
| 9 | SOL/USD | 61.656 | 73.25 | -0.01% | 1.53x |
| 10 | ETH/USD | 61.257 | 1678.42 | +0.17% | 3.79x |
| 11 | XLM/USD | 59.215 | 0.125502 | -0.16% | 1.52x |
| 12 | HYPE/USD | 56.223 | 68.16 | -0.04% | 3.63x |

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

- Persisted scans: 2639; predictions: 23864; observations: 1599765.
- Matured sampled outcomes across 1/6/24/48h: 63967; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 250 (sampled only; not a success-rate estimate).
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

**Writer:** 46748499232 · **Generation:** 2639 · **Legacy run:** 46748499232
**Main quote time:** 2026-12-01T21:27:49.625066+00:00 · **Legacy report time:** 2026-12-01T21:28:54.048645+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002951 | 93.25 | +0.00% | 1.59x | STRONG 82/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD | 3.257 | 92.57 | -0.26% | 2.33x | STRONG 76/100 | HIGH 61/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1073 | 86.80 | +0.28% | 7.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | WLFI/USD | 0.01459 | 79.00 | +0.83% | 0.95x | MODERATE 64/100 | HIGH 68/100 | Watch |
| 5 | ETH/USD | 1678.42 | 77.10 | +0.17% | 3.79x | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | BILL/USD | 0.004594 | 73.77 | -0.11% | 1.92x | MODERATE 47/100 | EXTREME 85/100 | Do nothing |
| 7 | XBT/USD | 60257.9 | 72.94 | +0.17% | 1.87x | STRONG 71/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD | 68.16 | 71.00 | -0.04% | 3.63x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 73.25 | 66.93 | -0.01% | 1.53x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 10 | CAP/USD | 0.096013 | 64.76 | +1.33% | 0.19x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 11 | XLM/USD | 0.125502 | 63.64 | -0.16% | 1.52x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 12 | XRP/USD | 0.95686 | 61.53 | +0.01% | 0.54x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1073 | 84.18 | +0.28% | 7.35x | 5352 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEARL/USD | 1.7319 | 79.70 | +1.31% | 1.72x | 5288 | STRONG 80/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** ENA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
