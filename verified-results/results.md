# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T04:49:29.060724+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46355161247
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 34f95de7b4ffaf2e3b441af3e2a84811ac57d211 (atomic ledger/results publication)
**Ledger generation:** 2399 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 769 | 85.762 | 71.291 | +2.48% | +0.48% | 2.21x | 2.1 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 67.28 | 76.932 | 68.389 | +2.13% | +1.23% | 1.24x | 3.0 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6584 | 72.534 | 57.230 | +0.43% | +0.06% | 3.81x | 1.5 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.538e-06 | 67.778 | 56.639 | +1.93% | -0.17% | 2.20x | 2.8 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1677.83 | 60.615 | 64.824 | +1.41% | +0.36% | 0.40x | 0.1 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.996 | 59.750 | 63.425 | +1.42% | +0.08% | 0.59x | 3.0 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 71.92 | 58.239 | 60.194 | +0.84% | +0.20% | 0.71x | 1.4 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XMR/USD | 413.54 | 57.860 | 62.175 | +1.42% | +0.03% | 0.55x | 5.6 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ADA/USD | 0.144678 | 57.165 | 49.505 | +0.38% | +0.01% | 1.76x | 3.4 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | MODERATE 64/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0576603 | 53.951 | 56.391 | +0.39% | -0.06% | 0.79x | 0.0 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.94387 | 53.667 | 58.880 | +0.65% | +0.18% | 0.39x | 1.4 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TRUMP/USD | 0.711 | 51.863 | 29.820 | +0.28% | +1.43% | 2.49x | 14.1 | 2026-11-30T04:49:23.172580+00:00 | Not calibrated | STRONG 76/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 71.291 | 769 | +0.48% | 2.21x |
| 2 | HYPE/USD | 68.389 | 67.28 | +1.23% | 1.24x |
| 3 | ETH/USD | 64.824 | 1677.83 | +0.36% | 0.40x |
| 4 | NEAR/USD | 63.425 | 2.996 | +0.08% | 0.59x |
| 5 | XMR/USD | 62.175 | 413.54 | +0.03% | 0.55x |
| 6 | SOL/USD | 60.194 | 71.92 | +0.20% | 0.71x |
| 7 | XRP/USD | 58.880 | 0.94387 | +0.18% | 0.39x |
| 8 | SUI/USD | 57.230 | 0.6584 | +0.06% | 3.81x |
| 9 | PEPE/USD | 56.639 | 3.538e-06 | -0.17% | 2.20x |
| 10 | XDG/USD | 56.391 | 0.0576603 | -0.06% | 0.79x |
| 11 | ADA/USD | 49.505 | 0.144678 | +0.01% | 1.76x |
| 12 | TRUMP/USD | 29.820 | 0.711 | +1.43% | 2.49x |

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

- Persisted scans: 2399; predictions: 21137; observations: 1453405.
- Matured sampled outcomes across 1/6/24/48h: 54381; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46355161247 · **Generation:** 2399 · **Legacy run:** 46355161247
**Main quote time:** 2026-11-30T04:49:29.060724+00:00 · **Legacy report time:** 2026-11-30T04:50:32.291596+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 769 | 85.76 | +0.48% | 2.21x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 67.28 | 76.93 | +1.23% | 1.24x | STRONG 83/100 | HIGH 62/100 | Watch |
| 3 | SUI/USD | 0.6584 | 72.53 | +0.06% | 3.81x | STRONG 81/100 | HIGH 55/100 | Watch |
| 4 | PEPE/USD | 3.538e-06 | 67.78 | -0.17% | 2.20x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1677.83 | 60.62 | +0.36% | 0.40x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 6 | NEAR/USD | 2.996 | 59.75 | +0.08% | 0.59x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD ⭐ | 71.92 | 58.24 | +0.20% | 0.71x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | XMR/USD | 413.54 | 57.86 | +0.03% | 0.55x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 9 | ADA/USD | 0.144678 | 57.16 | +0.01% | 1.76x | MODERATE 64/100 | HIGH 55/100 | Watch |
| 10 | XDG/USD ⭐ | 0.0576603 | 53.95 | -0.06% | 0.79x | WEAK 42/100 | HIGH 68/100 | Watch |
| 11 | XRP/USD ⭐ | 0.94387 | 53.67 | +0.18% | 0.39x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | TRUMP/USD | 0.711 | 51.86 | +1.43% | 2.49x | STRONG 76/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD | 0.024734 | 93.54 | +1.53% | 3.20x | 4982 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 768.7 | 78.69 | +0.58% | 1.23x | 26578 | STRONG 84/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD ⭐ | 67.19 | 75.69 | +0.84% | 1.07x | 23399 | STRONG 83/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD ⭐ | 0.94418 | 61.75 | +0.23% | 1.26x | 21632 | STRONG 76/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD ⭐ | 71.91 | 61.42 | +0.15% | 1.45x | 38650 | STRONG 76/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD ⭐ | 0.0576513 | 57.41 | +0.10% | 1.49x | 7871 | STRONG 74/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, HYPE/USD, SOL/USD, XDG/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
