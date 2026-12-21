# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T21:12:01.885308+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50899706064
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1847cb5bdc0b53c05490ba761fbe9641cb03e1de (atomic ledger/results publication)
**Ledger generation:** 4926 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.00854 | 74.344 | 70.091 | +6.48% | +0.12% | 1.37x | 11.7 | 2026-12-21T21:11:56.260872+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | CC/USD | 0.07737 | 62.205 | 42.379 | +1.66% | +0.97% | 4.54x | 5.2 | 2026-12-21T21:11:56.260872+00:00 | Not calibrated | STRONG 86/100 | HIGH 60/100 | Watch | WATCH |
| 3 | CAP/USD | 0.092832 | 47.952 | 39.007 | +1.19% | -0.10% | 1.94x | 0.5 | 2026-12-21T21:11:56.260872+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | AUD/USD | 0.64874 | 46.585 | 43.367 | +0.37% | -0.01% | 1.33x | 0.9 | 2026-12-21T21:11:56.260872+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XTEN/USD | 0.1757 | 33.262 | 40.928 | +3.47% | -0.85% | 0.66x | 28.5 | 2026-12-21T21:11:56.260872+00:00 | Not calibrated | WEAK 12/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FUN/USD | 70.091 | 0.00854 | +0.12% | 1.37x |
| 2 | AUD/USD | 43.367 | 0.64874 | -0.01% | 1.33x |
| 3 | CC/USD | 42.379 | 0.07737 | +0.97% | 4.54x |
| 4 | XTEN/USD | 40.928 | 0.1757 | -0.85% | 0.66x |
| 5 | CAP/USD | 39.007 | 0.092832 | -0.10% | 1.94x |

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

- Persisted scans: 4926; predictions: 48062; observations: 2976421.
- Matured sampled outcomes across 1/6/24/48h: 141450; gap abstentions: 48205. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50899706064 · **Generation:** 4926 · **Legacy run:** 50899706064
**Main quote time:** 2026-12-21T21:12:01.885308+00:00 · **Legacy report time:** 2026-12-21T21:12:36.556729+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00854 | 74.34 | +0.12% | 1.37x | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 2 | CC/USD ⭐ | 0.07737 | 62.20 | +0.97% | 4.54x | STRONG 96/100 | HIGH 60/100 | Consider small entry |
| 3 | CAP/USD | 0.092832 | 47.95 | -0.10% | 1.94x | WEAK 44/100 | VERY_HIGH 73/100 | Watch |
| 4 | AUD/USD | 0.64874 | 46.59 | -0.01% | 1.33x | WEAK 43/100 | HIGH 61/100 | Watch |
| 5 | XTEN/USD | 0.1757 | 33.26 | -0.85% | 0.66x | WEAK 12/100 | EXTREME 100/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.00854 | 72.39 | +0.12% | 1.37x | 3329 | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 2 | CC/USD ⭐ | 0.07735 | 66.88 | +0.97% | 4.54x | 3205 | STRONG 98/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** FUN/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
