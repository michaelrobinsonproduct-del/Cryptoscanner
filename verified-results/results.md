# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T05:57:59.388931+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46231144149
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 3f2c742891e6cb9b70e928c16155a55d1e7e4daa (atomic ledger/results publication)
**Ledger generation:** 2261 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05563 | 97.417 | 93.581 | +5.64% | -0.94% | 1.86x | 1.8 | 2026-11-29T05:57:51.916862+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 729.06 | 84.326 | 62.578 | +1.37% | +1.35% | 10.58x | 4.0 | 2026-11-29T05:57:51.916862+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | HYPE/USD | 63.19 | 81.828 | 59.454 | +0.75% | +1.47% | 3.80x | 1.6 | 2026-11-29T05:57:51.916862+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 59474.4 | 73.219 | 56.776 | +0.25% | +0.29% | 2.61x | 0.0 | 2026-11-29T05:57:51.916862+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 70.83 | 70.381 | 57.064 | +0.50% | +0.64% | 2.01x | 2.8 | 2026-11-29T05:57:51.916862+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LINK/USD | 9.24705 | 61.461 | 57.461 | +2.29% | +1.11% | 0.84x | 3.1 | 2026-11-29T05:57:51.916862+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SENT/USD | 0.025315 | 56.138 | 33.734 | +0.41% | +1.48% | 3.77x | 0.8 | 2026-11-29T05:57:51.916862+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2418 | 47.929 | 33.675 | +0.75% | +0.75% | 2.05x | 8.3 | 2026-11-29T05:57:51.916862+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TRX/USD | 0.30033 | 43.361 | 38.268 | +0.28% | -0.05% | 1.53x | 0.1 | 2026-11-29T05:57:51.916862+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 93.581 | 0.05563 | -0.94% | 1.86x |
| 2 | ZEC/USD | 62.578 | 729.06 | +1.35% | 10.58x |
| 3 | HYPE/USD | 59.454 | 63.19 | +1.47% | 3.80x |
| 4 | LINK/USD | 57.461 | 9.24705 | +1.11% | 0.84x |
| 5 | SOL/USD | 57.064 | 70.83 | +0.64% | 2.01x |
| 6 | XBT/USD | 56.776 | 59474.4 | +0.29% | 2.61x |
| 7 | TRX/USD | 38.268 | 0.30033 | -0.05% | 1.53x |
| 8 | SENT/USD | 33.734 | 0.025315 | +1.48% | 3.77x |
| 9 | WLD/USD | 33.675 | 0.2418 | +0.75% | 2.05x |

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

- Persisted scans: 2261; predictions: 19846; observations: 1369363.
- Matured sampled outcomes across 1/6/24/48h: 49551; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46231144149 · **Generation:** 2261 · **Legacy run:** 46231144149
**Main quote time:** 2026-11-29T05:57:59.388931+00:00 · **Legacy report time:** 2026-11-29T05:58:40.969361+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05563 | 97.42 | -0.94% | 1.86x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD ⭐ | 729.06 | 84.33 | +1.35% | 10.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | HYPE/USD ⭐ | 63.19 | 81.83 | +1.47% | 3.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 59474.4 | 73.22 | +0.29% | 2.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 70.83 | 70.38 | +0.64% | 2.01x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD | 9.24705 | 61.46 | +1.11% | 0.84x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 7 | SENT/USD | 0.025315 | 56.14 | +1.48% | 3.77x | STRONG 83/100 | HIGH 67/100 | Watch |
| 8 | WLD/USD | 0.2418 | 47.93 | +0.75% | 2.05x | STRONG 79/100 | HIGH 60/100 | Watch |
| 9 | TRX/USD | 0.30033 | 43.36 | -0.05% | 1.53x | WEAK 42/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 729.06 | 78.53 | +1.35% | 10.58x | 14237 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 63.2 | 67.28 | +1.47% | 3.80x | 10219 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 59502.6 | 62.91 | +0.29% | 2.61x | 110286 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1650.1 | 61.73 | +0.42% | 2.41x | 27588 | STRONG 86/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 70.83 | 61.10 | +0.64% | 2.01x | 29368 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 6 | LTC/USD | 43.86 | 52.89 | +0.25% | 2.42x | 10554 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, HYPE/USD, XBT/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
