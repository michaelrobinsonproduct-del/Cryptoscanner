# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T09:54:05.552114+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51302055466
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 103b8f480ce28f444a69f4caf95daa33ae2d0758 (atomic ledger/results publication)
**Ledger generation:** 5138 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00829 | 67.578 | 53.097 | +3.75% | +0.85% | 2.02x | 24.2 | 2026-12-23T09:53:59.016275+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.7839 | 52.123 | 60.507 | +4.96% | -1.42% | 0.87x | 38.0 | 2026-12-23T09:53:59.016275+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 3 | ONDO/USD | 0.15751 | 38.482 | 44.111 | +0.44% | -0.27% | 0.57x | 8.9 | 2026-12-23T09:53:59.016275+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | VIRTUAL/USD | 0.2983 | 35.737 | 32.574 | +0.88% | -0.27% | 1.45x | 10.1 | 2026-12-23T09:53:59.016275+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 5 | TRX/USD | 0.283686 | 34.663 | 43.793 | +0.26% | +0.00% | 0.08x | 0.0 | 2026-12-23T09:53:59.016275+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | GWEI/USD | 0.012271 | 33.620 | 28.331 | +0.59% | -0.06% | 1.56x | 13.1 | 2026-12-23T09:53:59.016275+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | TRUMP/USD | 0.7684 | 27.794 | 34.168 | +1.07% | -0.05% | 0.39x | 10.4 | 2026-12-23T09:53:59.016275+00:00 | Not calibrated | WEAK 14/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 60.507 | 0.7839 | -1.42% | 0.87x |
| 2 | MON/USD | 53.097 | 0.00829 | +0.85% | 2.02x |
| 3 | ONDO/USD | 44.111 | 0.15751 | -0.27% | 0.57x |
| 4 | TRX/USD | 43.793 | 0.283686 | +0.00% | 0.08x |
| 5 | TRUMP/USD | 34.168 | 0.7684 | -0.05% | 0.39x |
| 6 | VIRTUAL/USD | 32.574 | 0.2983 | -0.27% | 1.45x |
| 7 | GWEI/USD | 28.331 | 0.012271 | -0.06% | 1.56x |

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

- Persisted scans: 5138; predictions: 49813; observations: 3103190.
- Matured sampled outcomes across 1/6/24/48h: 146359; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1036 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51302055466 · **Generation:** 5138 · **Legacy run:** 51302055466
**Main quote time:** 2026-12-23T09:54:05.552114+00:00 · **Legacy report time:** 2026-12-23T09:54:53.640756+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00829 | 67.58 | +0.85% | 2.02x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 2 | DGAI/USD | 0.7839 | 52.12 | -1.42% | 0.87x | WEAK 16/100 | VERY_HIGH 84/100 | Do nothing |
| 3 | ONDO/USD | 0.15751 | 38.48 | -0.27% | 0.57x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | VIRTUAL/USD | 0.2983 | 35.74 | -0.27% | 1.45x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |
| 5 | TRX/USD | 0.283686 | 34.66 | +0.00% | 0.08x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 6 | GWEI/USD | 0.012271 | 33.62 | -0.06% | 1.56x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | TRUMP/USD | 0.7684 | 27.79 | -0.05% | 0.39x | WEAK 14/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00826 | 74.53 | +0.85% | 2.02x | 5804 | STRONG 92/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
