# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T17:29:21.332498+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46289428092
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** df00bddc8a222600bb860f4f25bf647fbcfbbf3a (atomic ledger/results publication)
**Ledger generation:** 2331 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 739.95 | 84.447 | 72.734 | +2.88% | -0.66% | 3.61x | 4.9 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 65.26 | 82.231 | 82.582 | +4.05% | -0.23% | 1.08x | 1.5 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.0544 | 81.496 | 75.375 | +3.30% | -0.58% | 1.90x | 5.5 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 59782.8 | 73.624 | 60.415 | +0.77% | -0.36% | 3.62x | 0.0 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LINK/USD | 9.21178 | 71.557 | 57.180 | +1.90% | -0.12% | 7.91x | 3.0 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XRP/USD | 0.9422 | 70.423 | 57.145 | +0.31% | -0.34% | 2.89x | 0.1 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1651.26 | 69.517 | 57.181 | +0.32% | -0.53% | 2.96x | 0.1 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 71.66 | 64.268 | 66.022 | +1.67% | -0.43% | 1.04x | 1.4 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6604 | 62.134 | 48.939 | +0.81% | -0.36% | 2.66x | 3.0 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 10 | CC/USD | 0.07469 | 56.202 | 36.206 | +0.58% | +1.00% | 10.54x | 4.0 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | STRONG 83/100 | HIGH 60/100 | Watch | WATCH |
| 11 | MELANIA/USD | 0.0483 | 54.795 | 65.898 | +8.78% | -1.22% | 0.50x | 20.7 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | WEAK 22/100 | EXTREME 100/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.464e-06 | 51.923 | 61.284 | +2.61% | -0.54% | 0.34x | 5.8 | 2026-11-29T17:29:13.283813+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 82.582 | 65.26 | -0.23% | 1.08x |
| 2 | NIGHT/USD | 75.375 | 0.0544 | -0.58% | 1.90x |
| 3 | ZEC/USD | 72.734 | 739.95 | -0.66% | 3.61x |
| 4 | SOL/USD | 66.022 | 71.66 | -0.43% | 1.04x |
| 5 | MELANIA/USD | 65.898 | 0.0483 | -1.22% | 0.50x |
| 6 | PEPE/USD | 61.284 | 3.464e-06 | -0.54% | 0.34x |
| 7 | XBT/USD | 60.415 | 59782.8 | -0.36% | 3.62x |
| 8 | ETH/USD | 57.181 | 1651.26 | -0.53% | 2.96x |
| 9 | LINK/USD | 57.180 | 9.21178 | -0.12% | 7.91x |
| 10 | XRP/USD | 57.145 | 0.9422 | -0.34% | 2.89x |
| 11 | SUI/USD | 48.939 | 0.6604 | -0.36% | 2.66x |
| 12 | CC/USD | 36.206 | 0.07469 | +1.00% | 10.54x |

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

- Persisted scans: 2331; predictions: 20385; observations: 1411993.
- Matured sampled outcomes across 1/6/24/48h: 51697; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 161 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46289428092 · **Generation:** 2331 · **Legacy run:** 46289428092
**Main quote time:** 2026-11-29T17:29:21.332498+00:00 · **Legacy report time:** 2026-11-29T17:30:06.486479+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 739.95 | 84.45 | -0.66% | 3.61x | STRONG 72/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 65.26 | 82.23 | -0.23% | 1.08x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 3 | NIGHT/USD | 0.0544 | 81.50 | -0.58% | 1.90x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 59782.8 | 73.62 | -0.36% | 3.62x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 5 | LINK/USD | 9.21178 | 71.56 | -0.12% | 7.91x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | XRP/USD | 0.9422 | 70.42 | -0.34% | 2.89x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1651.26 | 69.52 | -0.53% | 2.96x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 71.66 | 64.27 | -0.43% | 1.04x | WEAK 42/100 | HIGH 68/100 | Watch |
| 9 | SUI/USD | 0.6604 | 62.13 | -0.36% | 2.66x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 10 | CC/USD | 0.07469 | 56.20 | +1.00% | 10.54x | STRONG 83/100 | HIGH 60/100 | Watch |
| 11 | MELANIA/USD | 0.0483 | 54.80 | -1.22% | 0.50x | WEAK 22/100 | EXTREME 100/100 | Do nothing |
| 12 | PEPE/USD | 3.464e-06 | 51.92 | -0.54% | 0.34x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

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
