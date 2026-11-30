# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T06:44:23.713641+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46367903276
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** ef11a7c4020d6967be1b5d05cf1f73ee013794a1 (atomic ledger/results publication)
**Ledger generation:** 2410 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 67.22 | 85.889 | 68.493 | +2.03% | +0.48% | 6.69x | 1.5 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.6598 | 74.644 | 57.968 | +0.64% | +0.34% | 10.78x | 3.0 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.9961 | 68.231 | 63.617 | +1.42% | +0.35% | 1.29x | 2.7 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 763.94 | 65.782 | 65.844 | +1.80% | +0.35% | 0.82x | 3.5 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ADA/USD | 0.144648 | 65.382 | 49.190 | +0.36% | +0.24% | 3.44x | 4.2 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1671.47 | 63.314 | 62.133 | +1.02% | +0.15% | 1.04x | 0.1 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 7 | PEPE/USD | 3.533e-06 | 59.578 | 56.012 | +1.79% | -0.23% | 1.47x | 2.8 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.94692 | 57.187 | 61.792 | +0.98% | +0.31% | 0.39x | 0.1 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0577532 | 56.496 | 58.090 | +0.55% | +0.27% | 0.71x | 0.2 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 71.95 | 55.717 | 60.488 | +0.88% | +0.31% | 0.37x | 1.4 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SENT/USD | 0.024331 | 48.218 | 42.446 | +1.99% | +0.94% | 1.10x | 4.9 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 12 | QNT/USD | 136.98 | 46.042 | 42.808 | +0.69% | -0.13% | 1.39x | 0.7 | 2026-11-30T06:44:16.976717+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 68.493 | 67.22 | +0.48% | 6.69x |
| 2 | ZEC/USD | 65.844 | 763.94 | +0.35% | 0.82x |
| 3 | NEAR/USD | 63.617 | 2.9961 | +0.35% | 1.29x |
| 4 | ETH/USD | 62.133 | 1671.47 | +0.15% | 1.04x |
| 5 | XRP/USD | 61.792 | 0.94692 | +0.31% | 0.39x |
| 6 | SOL/USD | 60.488 | 71.95 | +0.31% | 0.37x |
| 7 | XDG/USD | 58.090 | 0.0577532 | +0.27% | 0.71x |
| 8 | SUI/USD | 57.968 | 0.6598 | +0.34% | 10.78x |
| 9 | PEPE/USD | 56.012 | 3.533e-06 | -0.23% | 1.47x |
| 10 | ADA/USD | 49.190 | 0.144648 | +0.24% | 3.44x |
| 11 | QNT/USD | 42.808 | 136.98 | -0.13% | 1.39x |
| 12 | SENT/USD | 42.446 | 0.024331 | +0.94% | 1.10x |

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

- Persisted scans: 2410; predictions: 21267; observations: 1460104.
- Matured sampled outcomes across 1/6/24/48h: 54799; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46367903276 · **Generation:** 2410 · **Legacy run:** 46367903276
**Main quote time:** 2026-11-30T06:44:23.713641+00:00 · **Legacy report time:** 2026-11-30T06:45:27.328644+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 67.22 | 85.89 | +0.48% | 6.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.6598 | 74.64 | +0.34% | 10.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NEAR/USD | 2.9961 | 68.23 | +0.35% | 1.29x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 763.94 | 65.78 | +0.35% | 0.82x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 5 | ADA/USD | 0.144648 | 65.38 | +0.24% | 3.44x | STRONG 88/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1671.47 | 63.31 | +0.15% | 1.04x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 7 | PEPE/USD | 3.533e-06 | 59.58 | -0.23% | 1.47x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD ⭐ | 0.94692 | 57.19 | +0.31% | 0.39x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 9 | XDG/USD ⭐ | 0.0577532 | 56.50 | +0.27% | 0.71x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD ⭐ | 71.95 | 55.72 | +0.31% | 0.37x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 11 | SENT/USD | 0.024331 | 48.22 | +0.94% | 1.10x | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |
| 12 | QNT/USD | 136.98 | 46.04 | -0.13% | 1.39x | WEAK 43/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 67.11 | 76.67 | +0.07% | 9.92x | 23175 | STRONG 93/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.94712 | 65.25 | +0.47% | 1.02x | 21736 | STRONG 78/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6595 | 62.03 | +0.32% | 6.45x | 6439 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 71.95 | 60.79 | +0.15% | 1.13x | 38656 | MODERATE 65/100 | HIGH 62/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0577345 | 56.94 | +0.14% | 4.38x | 7933 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, SUI/USD, XRP/USD, XDG/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
