# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T23:22:38.418917+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46201041330
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 135aab74750188ad81048c95614b15693803d4e2 (atomic ledger/results publication)
**Ledger generation:** 2220 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 434 | 99.096 | 99.885 | +6.56% | -0.21% | 1.03x | 0.2 | 2026-11-28T23:22:34.972378+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05276 | 85.657 | 84.471 | +5.02% | +0.30% | 0.97x | 5.7 | 2026-11-28T23:22:34.972378+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SENT/USD | 0.02531 | 84.221 | 72.395 | +6.73% | +0.56% | 1.90x | 7.9 | 2026-11-28T23:22:34.972378+00:00 | Not calibrated | STRONG 87/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | VVV/USD | 26.009 | 58.566 | 42.023 | +1.01% | +0.31% | 5.32x | 7.3 | 2026-11-28T23:22:34.972378+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 5 | BCH/USD | 211.53 | 42.479 | 49.381 | +2.19% | -0.06% | 0.34x | 4.7 | 2026-11-28T23:22:34.972378+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 99.885 | 434 | -0.21% | 1.03x |
| 2 | NIGHT/USD | 84.471 | 0.05276 | +0.30% | 0.97x |
| 3 | SENT/USD | 72.395 | 0.02531 | +0.56% | 1.90x |
| 4 | BCH/USD | 49.381 | 211.53 | -0.06% | 0.34x |
| 5 | VVV/USD | 42.023 | 26.009 | +0.31% | 5.32x |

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

- Persisted scans: 2220; predictions: 19563; observations: 1344428.
- Matured sampled outcomes across 1/6/24/48h: 48171; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46201041330 · **Generation:** 2220 · **Legacy run:** 46201041330
**Main quote time:** 2026-11-28T23:22:38.418917+00:00 · **Legacy report time:** 2026-11-28T23:23:17.806930+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 434 | 99.10 | -0.21% | 1.03x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 2 | NIGHT/USD | 0.05276 | 85.66 | +0.30% | 0.97x | STRONG 73/100 | HIGH 62/100 | Watch |
| 3 | SENT/USD ⭐ | 0.02531 | 84.22 | +0.56% | 1.90x | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 4 | VVV/USD ⭐ | 26.009 | 58.57 | +0.31% | 5.32x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 5 | BCH/USD | 211.53 | 42.48 | -0.06% | 0.34x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.02531 | 84.78 | +0.56% | 1.90x | 6462 | STRONG 97/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 26.009 | 50.11 | +0.31% | 5.32x | 5553 | STRONG 90/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SENT/USD, VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
