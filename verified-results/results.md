# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T00:12:43.744988+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46776391613
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** a2094cf560f5fb3958c49d813d054c2f8d29c648 (atomic ledger/results publication)
**Ledger generation:** 2656 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRV/USD | 0.42341 | 58.182 | 43.510 | +1.45% | +1.34% | 1.80x | 12.1 | 2026-12-02T00:12:41.000577+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XMR/USD | 390.05 | 57.664 | 57.621 | +0.48% | +0.60% | 0.70x | 1.5 | 2026-12-02T00:12:41.000577+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | LTC/USD | 42.96 | 53.036 | 49.478 | +0.33% | +0.14% | 1.29x | 4.7 | 2026-12-02T00:12:41.000577+00:00 | Not calibrated | MODERATE 52/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 67.97 | 50.010 | 56.848 | +0.37% | +0.06% | 0.29x | 1.5 | 2026-12-02T00:12:41.000577+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | BNB/USD | 567.02 | 43.237 | 37.839 | +0.26% | +0.24% | 1.42x | 2.1 | 2026-12-02T00:12:41.000577+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 57.621 | 390.05 | +0.60% | 0.70x |
| 2 | HYPE/USD | 56.848 | 67.97 | +0.06% | 0.29x |
| 3 | LTC/USD | 49.478 | 42.96 | +0.14% | 1.29x |
| 4 | DRV/USD | 43.510 | 0.42341 | +1.34% | 1.80x |
| 5 | BNB/USD | 37.839 | 567.02 | +0.24% | 1.42x |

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

- Persisted scans: 2656; predictions: 24054; observations: 1610152.
- Matured sampled outcomes across 1/6/24/48h: 64710; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 259 (sampled only; not a success-rate estimate).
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

**Writer:** 46776391613 · **Generation:** 2656 · **Legacy run:** 46776391613
**Main quote time:** 2026-12-02T00:12:43.744988+00:00 · **Legacy report time:** 2026-12-02T00:13:41.983539+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.42341 | 58.18 | +1.34% | 1.80x | STRONG 79/100 | HIGH 61/100 | Consider small entry |
| 2 | XMR/USD | 390.05 | 57.66 | +0.60% | 0.70x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 3 | LTC/USD ⭐ | 42.96 | 53.04 | +0.14% | 1.29x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 67.97 | 50.01 | +0.06% | 0.29x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 5 | BNB/USD ⭐ | 567.02 | 43.24 | +0.24% | 1.42x | STRONG 77/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 59773.6 | 56.64 | +0.10% | 1.40x | 161515 | MODERATE 63/100 | HIGH 55/100 | Watch |
| 2 | DRV/USD ⭐ | 0.42341 | 54.01 | +1.34% | 1.80x | 3940 | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 42.98 | 45.45 | +0.14% | 1.29x | 11462 | MODERATE 58/100 | HIGH 55/100 | Watch |
| 4 | BNB/USD ⭐ | 566.65 | 40.31 | +0.24% | 1.42x | 4009 | STRONG 75/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DRV/USD, LTC/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
