# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T11:16:35.535999+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47642746106
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e95caf399cd344690a136ddaf84d2aa3f4aca481 (atomic ledger/results publication)
**Ledger generation:** 3236 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.365 | 109.744 | 99.070 | +9.96% | +0.96% | 1.59x | 1.9 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.195e-06 | 91.044 | 89.654 | +6.29% | +0.28% | 1.00x | 9.4 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | STRONG 76/100 | HIGH 62/100 | Watch | WATCH |
| 3 | SOL/USD | 59.91 | 90.543 | 94.923 | +5.94% | +0.05% | 0.54x | 3.3 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ETH/USD | 1410.77 | 89.972 | 96.849 | +6.24% | -0.08% | 0.35x | 3.7 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.95 | 86.035 | 92.572 | +5.48% | -0.63% | 0.66x | 1.6 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0466409 | 84.536 | 85.582 | +4.83% | +0.13% | 0.83x | 6.5 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ARB/USD | 0.1112 | 84.311 | 89.474 | +9.77% | +0.64% | 0.16x | 9.0 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XBT/USD | 45048.3 | 84.197 | 85.451 | +4.70% | +0.31% | 0.72x | 4.8 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | AAVE/USD | 81.89 | 81.759 | 86.696 | +7.37% | -0.05% | 0.53x | 6.1 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5783 | 79.721 | 74.860 | +3.08% | +0.19% | 1.39x | 3.5 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 11 | BCH/USD | 172.12 | 78.261 | 86.972 | +9.03% | -0.33% | 0.29x | 10.4 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | TAO/USD | 151.8174 | 75.893 | 88.018 | +5.34% | -0.91% | 0.24x | 8.7 | 2026-12-06T11:16:29.532204+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | INJ/USD | 99.070 | 5.365 | +0.96% | 1.59x |
| 2 | ETH/USD | 96.849 | 1410.77 | -0.08% | 0.35x |
| 3 | SOL/USD | 94.923 | 59.91 | +0.05% | 0.54x |
| 4 | HYPE/USD | 92.572 | 61.95 | -0.63% | 0.66x |
| 5 | PEPE/USD | 89.654 | 3.195e-06 | +0.28% | 1.00x |
| 6 | ARB/USD | 89.474 | 0.1112 | +0.64% | 0.16x |
| 7 | TAO/USD | 88.018 | 151.8174 | -0.91% | 0.24x |
| 8 | BCH/USD | 86.972 | 172.12 | -0.33% | 0.29x |
| 9 | AAVE/USD | 86.696 | 81.89 | -0.05% | 0.53x |
| 10 | XDG/USD | 85.582 | 0.0466409 | +0.13% | 0.83x |
| 11 | XBT/USD | 85.451 | 45048.3 | +0.31% | 0.72x |
| 12 | SUI/USD | 74.860 | 0.5783 | +0.19% | 1.39x |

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

- Persisted scans: 3236; predictions: 29793; observations: 1962598.
- Matured sampled outcomes across 1/6/24/48h: 83569; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 520 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47642746106 · **Generation:** 3236 · **Legacy run:** 47642746106
**Main quote time:** 2026-12-06T11:16:35.535999+00:00 · **Legacy report time:** 2026-12-06T11:17:00.323109+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.365 | 109.74 | +0.96% | 1.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD | 3.195e-06 | 91.04 | +0.28% | 1.00x | STRONG 76/100 | HIGH 62/100 | Watch |
| 3 | SOL/USD | 59.91 | 90.54 | +0.05% | 0.54x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 4 | ETH/USD | 1410.77 | 89.97 | -0.08% | 0.35x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | HYPE/USD | 61.95 | 86.03 | -0.63% | 0.66x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 6 | XDG/USD | 0.0466409 | 84.54 | +0.13% | 0.83x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 7 | ARB/USD | 0.1112 | 84.31 | +0.64% | 0.16x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 8 | XBT/USD | 45048.3 | 84.20 | +0.31% | 0.72x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 9 | AAVE/USD | 81.89 | 81.76 | -0.05% | 0.53x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 10 | SUI/USD ⭐ | 0.5783 | 79.72 | +0.19% | 1.39x | STRONG 85/100 | HIGH 55/100 | Watch |
| 11 | BCH/USD | 172.12 | 78.26 | -0.33% | 0.29x | WEAK 39/100 | VERY_HIGH 82/100 | Watch |
| 12 | TAO/USD | 151.8174 | 75.89 | -0.91% | 0.24x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.388 | 90.23 | +0.96% | 1.59x | 23184 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5795 | 86.80 | +0.19% | 1.39x | 21098 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** INJ/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
