# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T07:48:36.188527+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46239374239
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 3e84c15d543ccc368a4672cdd420c900467fb029 (atomic ledger/results publication)
**Ledger generation:** 2272 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05651 | 90.436 | 95.572 | +7.31% | -0.48% | 0.73x | 8.9 | 2026-11-29T07:48:28.851369+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | LINK/USD | 9.26014 | 66.542 | 59.374 | +2.44% | +0.18% | 1.63x | 2.6 | 2026-11-29T07:48:28.851369+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1650.21 | 65.441 | 56.734 | +0.25% | +0.03% | 1.85x | 0.1 | 2026-11-29T07:48:28.851369+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.94 | 54.451 | 55.866 | +0.35% | -0.14% | 0.93x | 3.2 | 2026-11-29T07:48:28.851369+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | SOL/USD | 70.79 | 49.695 | 57.373 | +0.44% | -0.10% | 0.28x | 1.4 | 2026-11-29T07:48:28.851369+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | SENT/USD | 0.02582 | 47.318 | 47.858 | +2.41% | +0.31% | 0.79x | 0.4 | 2026-11-29T07:48:28.851369+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.572 | 0.05651 | -0.48% | 0.73x |
| 2 | LINK/USD | 59.374 | 9.26014 | +0.18% | 1.63x |
| 3 | SOL/USD | 57.373 | 70.79 | -0.10% | 0.28x |
| 4 | ETH/USD | 56.734 | 1650.21 | +0.03% | 1.85x |
| 5 | HYPE/USD | 55.866 | 62.94 | -0.14% | 0.93x |
| 6 | SENT/USD | 47.858 | 0.02582 | +0.31% | 0.79x |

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

- Persisted scans: 2272; predictions: 19928; observations: 1376062.
- Matured sampled outcomes across 1/6/24/48h: 49868; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46239374239 · **Generation:** 2272 · **Legacy run:** 46239374239
**Main quote time:** 2026-11-29T07:48:36.188527+00:00 · **Legacy report time:** 2026-11-29T07:49:31.862108+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05651 | 90.44 | -0.48% | 0.73x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 2 | LINK/USD ⭐ | 9.26014 | 66.54 | +0.18% | 1.63x | STRONG 78/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD | 1650.21 | 65.44 | +0.03% | 1.85x | MODERATE 68/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 62.94 | 54.45 | -0.14% | 0.93x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 5 | SOL/USD | 70.79 | 49.69 | -0.10% | 0.28x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | SENT/USD | 0.02582 | 47.32 | +0.31% | 0.79x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LINK/USD ⭐ | 9.26197 | 71.00 | +0.18% | 1.63x | 4737 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
