# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T06:54:25.348123+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46369116574
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 321ffdd0515294b4b04dcc3cda086ff57e831b7f (atomic ledger/results publication)
**Ledger generation:** 2411 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 66.96 | 81.997 | 65.728 | +1.64% | +0.25% | 9.59x | 1.5 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XDG/USD | 0.0577705 | 74.309 | 58.181 | +0.58% | +0.23% | 6.97x | 0.3 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.9976 | 70.910 | 63.806 | +1.47% | -0.30% | 1.86x | 3.0 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ZEC/USD | 761.49 | 64.358 | 63.488 | +1.48% | +0.24% | 0.97x | 3.7 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SOL/USD | 71.96 | 63.488 | 60.587 | +0.90% | +0.13% | 1.23x | 1.4 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 6 | XRP/USD | 0.94649 | 62.757 | 61.154 | +0.93% | +0.16% | 1.08x | 0.7 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6607 | 61.121 | 58.930 | +0.78% | +0.29% | 1.07x | 3.0 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 8 | DOT/USD | 0.6367 | 54.859 | 38.599 | +0.95% | +0.25% | 3.37x | 1.6 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | STRONG 82/100 | HIGH 60/100 | Watch | WATCH |
| 9 | ETH/USD | 1669.44 | 53.955 | 61.274 | +0.90% | +0.04% | 0.25x | 0.1 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | POL/USD | 0.07584 | 47.399 | 32.135 | +0.46% | +0.05% | 4.40x | 5.3 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 11 | PEPE/USD | 3.534e-06 | 47.195 | 56.175 | +1.81% | +0.00% | 0.10x | 2.8 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ADA/USD | 0.144545 | 42.551 | 48.337 | +0.29% | +0.25% | 0.29x | 4.7 | 2026-11-30T06:54:16.702576+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 65.728 | 66.96 | +0.25% | 9.59x |
| 2 | NEAR/USD | 63.806 | 2.9976 | -0.30% | 1.86x |
| 3 | ZEC/USD | 63.488 | 761.49 | +0.24% | 0.97x |
| 4 | ETH/USD | 61.274 | 1669.44 | +0.04% | 0.25x |
| 5 | XRP/USD | 61.154 | 0.94649 | +0.16% | 1.08x |
| 6 | SOL/USD | 60.587 | 71.96 | +0.13% | 1.23x |
| 7 | SUI/USD | 58.930 | 0.6607 | +0.29% | 1.07x |
| 8 | XDG/USD | 58.181 | 0.0577705 | +0.23% | 6.97x |
| 9 | PEPE/USD | 56.175 | 3.534e-06 | +0.00% | 0.10x |
| 10 | ADA/USD | 48.337 | 0.144545 | +0.25% | 0.29x |
| 11 | DOT/USD | 38.599 | 0.6367 | +0.25% | 3.37x |
| 12 | POL/USD | 32.135 | 0.07584 | +0.05% | 4.40x |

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

- Persisted scans: 2411; predictions: 21279; observations: 1460712.
- Matured sampled outcomes across 1/6/24/48h: 54842; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 178 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46369116574 · **Generation:** 2411 · **Legacy run:** 46369116574
**Main quote time:** 2026-11-30T06:54:25.348123+00:00 · **Legacy report time:** 2026-11-30T06:55:30.660257+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 66.96 | 82.00 | +0.25% | 9.59x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0577705 | 74.31 | +0.23% | 6.97x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.9976 | 70.91 | -0.30% | 1.86x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 4 | ZEC/USD | 761.49 | 64.36 | +0.24% | 0.97x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 5 | SOL/USD | 71.96 | 63.49 | +0.13% | 1.23x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 6 | XRP/USD ⭐ | 0.94649 | 62.76 | +0.16% | 1.08x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 7 | SUI/USD ⭐ | 0.6607 | 61.12 | +0.29% | 1.07x | STRONG 76/100 | HIGH 62/100 | Watch |
| 8 | DOT/USD | 0.6367 | 54.86 | +0.25% | 3.37x | STRONG 82/100 | HIGH 60/100 | Watch |
| 9 | ETH/USD | 1669.44 | 53.95 | +0.04% | 0.25x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | POL/USD | 0.07584 | 47.40 | +0.05% | 4.40x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 11 | PEPE/USD | 3.534e-06 | 47.20 | +0.00% | 0.10x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | ADA/USD | 0.144545 | 42.55 | +0.25% | 0.29x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0577705 | 65.09 | +0.18% | 7.64x | 7896 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.94608 | 63.37 | +0.11% | 1.30x | 21664 | STRONG 77/100 | HIGH 55/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6607 | 59.84 | +0.35% | 1.12x | 6364 | STRONG 75/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XDG/USD, XRP/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
