# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T21:26:52.095349+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50901643577
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f8f67d9ac406b4fe2a028c7869d33fd2d94742d9 (atomic ledger/results publication)
**Ledger generation:** 4927 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00861 | 66.778 | 70.165 | +7.36% | +0.82% | 0.25x | 11.6 | 2026-12-21T21:26:46.913736+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 2 | CC/USD | 0.07803 | 65.271 | 46.590 | +2.52% | +0.74% | 3.44x | 9.0 | 2026-12-21T21:26:46.913736+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 3 | CAP/USD | 0.092829 | 38.990 | 39.208 | +1.19% | +0.05% | 0.95x | 0.1 | 2026-12-21T21:26:46.913736+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | AUD/USD | 0.64884 | 38.265 | 43.716 | +0.38% | +0.02% | 0.45x | 0.3 | 2026-12-21T21:26:46.913736+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | DRIFT/USD | 0.00599 | 29.097 | 34.204 | +1.51% | +0.39% | 0.30x | 15.0 | 2026-12-21T21:26:46.913736+00:00 | Not calibrated | WEAK 40/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.165 | 0.00861 | +0.82% | 0.25x |
| 2 | CC/USD | 46.590 | 0.07803 | +0.74% | 3.44x |
| 3 | AUD/USD | 43.716 | 0.64884 | +0.02% | 0.45x |
| 4 | CAP/USD | 39.208 | 0.092829 | +0.05% | 0.95x |
| 5 | DRIFT/USD | 34.204 | 0.00599 | +0.39% | 0.30x |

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

- Persisted scans: 4927; predictions: 48067; observations: 2977025.
- Matured sampled outcomes across 1/6/24/48h: 141469; gap abstentions: 48228. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50901643577 · **Generation:** 4927 · **Legacy run:** 50901643577
**Main quote time:** 2026-12-21T21:26:52.095349+00:00 · **Legacy report time:** 2026-12-21T21:27:29.101897+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD | 0.00861 | 66.78 | +0.82% | 0.25x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 2 | CC/USD ⭐ | 0.07803 | 65.27 | +0.74% | 3.44x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 3 | CAP/USD | 0.092829 | 38.99 | +0.05% | 0.95x | WEAK 39/100 | VERY_HIGH 74/100 | Watch |
| 4 | AUD/USD | 0.64884 | 38.26 | +0.02% | 0.45x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 5 | DRIFT/USD | 0.00599 | 29.10 | +0.39% | 0.30x | WEAK 40/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.07803 | 64.53 | +0.74% | 3.44x | 3222 | STRONG 92/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
