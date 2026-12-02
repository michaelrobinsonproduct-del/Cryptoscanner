# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T01:32:59.621014+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46787629671
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 27404498b80199bd33dd3fe9818586c37ed4be73 (atomic ledger/results publication)
**Ledger generation:** 2664 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | WLFI/USD | 0.01523 | 73.713 | 72.797 | +7.03% | +1.15% | 0.52x | 19.7 | 2026-12-02T01:32:55.288009+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | DRV/USD | 0.42687 | 52.727 | 43.882 | +2.28% | -0.05% | 1.91x | 23.9 | 2026-12-02T01:32:55.288009+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.8273 | 52.075 | 55.123 | +0.45% | -0.57% | 0.98x | 6.0 | 2026-12-02T01:32:55.288009+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | SKY/USD | 0.05138 | 40.139 | 39.637 | +1.18% | +0.35% | 0.87x | 7.8 | 2026-12-02T01:32:55.288009+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 5 | BILL/USD | 0.004288 | 28.493 | 25.580 | +0.56% | -0.53% | 1.56x | 18.7 | 2026-12-02T01:32:55.288009+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | WLFI/USD | 72.797 | 0.01523 | +1.15% | 0.52x |
| 2 | TRUMP/USD | 55.123 | 0.8273 | -0.57% | 0.98x |
| 3 | DRV/USD | 43.882 | 0.42687 | -0.05% | 1.91x |
| 4 | SKY/USD | 39.637 | 0.05138 | +0.35% | 0.87x |
| 5 | BILL/USD | 25.580 | 0.004288 | -0.53% | 1.56x |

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

- Persisted scans: 2664; predictions: 24123; observations: 1615040.
- Matured sampled outcomes across 1/6/24/48h: 65019; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 261 (sampled only; not a success-rate estimate).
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

**Writer:** 46787629671 · **Generation:** 2664 · **Legacy run:** 46787629671
**Main quote time:** 2026-12-02T01:32:59.621014+00:00 · **Legacy report time:** 2026-12-02T01:33:59.834574+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | WLFI/USD | 0.01523 | 73.71 | +1.15% | 0.52x | MODERATE 62/100 | VERY_HIGH 76/100 | Watch |
| 2 | DRV/USD | 0.42687 | 52.73 | -0.05% | 1.91x | WEAK 36/100 | VERY_HIGH 73/100 | Watch |
| 3 | TRUMP/USD | 0.8273 | 52.07 | -0.57% | 0.98x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 4 | SKY/USD | 0.05138 | 40.14 | +0.35% | 0.87x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 5 | BILL/USD | 0.004288 | 28.49 | -0.53% | 1.56x | WEAK 29/100 | VERY_HIGH 79/100 | Do nothing |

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
