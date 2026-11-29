# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T05:28:35.242177+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46229022007
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 9b9423bc38dbd6441254cb586334d532ed10d629 (atomic ledger/results publication)
**Ledger generation:** 2257 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05623 | 90.175 | 94.666 | +6.78% | -0.76% | 0.93x | 10.7 | 2026-11-29T05:28:27.929218+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 2 | LINK/USD | 9.16723 | 60.373 | 51.489 | +1.41% | +0.34% | 1.72x | 1.6 | 2026-11-29T05:28:27.929218+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 723.36 | 50.478 | 57.291 | +0.57% | -0.45% | 0.55x | 3.5 | 2026-11-29T05:28:27.929218+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | TRX/USD | 0.300322 | 50.471 | 38.395 | +0.28% | +0.26% | 2.08x | 0.4 | 2026-11-29T05:28:27.929218+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 5 | WLD/USD | 0.2408 | 31.214 | 32.929 | +0.33% | -0.12% | 0.89x | 4.2 | 2026-11-29T05:28:27.929218+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 94.666 | 0.05623 | -0.76% | 0.93x |
| 2 | ZEC/USD | 57.291 | 723.36 | -0.45% | 0.55x |
| 3 | LINK/USD | 51.489 | 9.16723 | +0.34% | 1.72x |
| 4 | TRX/USD | 38.395 | 0.300322 | +0.26% | 2.08x |
| 5 | WLD/USD | 32.929 | 0.2408 | -0.12% | 0.89x |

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

- Persisted scans: 2257; predictions: 19822; observations: 1366927.
- Matured sampled outcomes across 1/6/24/48h: 49453; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 16; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46229022007 · **Generation:** 2257 · **Legacy run:** 46229022007
**Main quote time:** 2026-11-29T05:28:35.242177+00:00 · **Legacy report time:** 2026-11-29T05:29:20.820876+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05623 | 90.18 | -0.76% | 0.93x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 2 | LINK/USD ⭐ | 9.16723 | 60.37 | +0.34% | 1.72x | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 3 | ZEC/USD | 723.36 | 50.48 | -0.45% | 0.55x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | TRX/USD ⭐ | 0.300322 | 50.47 | +0.26% | 2.08x | STRONG 90/100 | HIGH 60/100 | Consider small entry |
| 5 | WLD/USD | 0.2408 | 31.21 | -0.12% | 0.89x | WEAK 21/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 9.16163 | 60.97 | +0.34% | 1.72x | 4416 | STRONG 85/100 | HIGH 55/100 | Consider small entry |
| 2 | TRX/USD ⭐ | 0.300302 | 47.89 | +0.26% | 2.08x | 3603 | STRONG 89/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** LINK/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
