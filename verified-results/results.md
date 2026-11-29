# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T16:28:43.915265+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46283843291
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 4b305ace5fb304f318af4e69f2c6ee5f4e711c48 (atomic ledger/results publication)
**Ledger generation:** 2325 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 65.3 | 100.735 | 82.263 | +4.11% | +0.69% | 4.59x | 3.1 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.05479 | 83.543 | 80.575 | +4.04% | +1.48% | 0.56x | 5.5 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | LIGHTER/USD | 2.846 | 80.600 | 69.550 | +11.48% | +0.60% | 1.80x | 17.6 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 72.01 | 70.674 | 69.501 | +2.17% | +0.17% | 1.03x | 1.4 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ZEC/USD | 739.67 | 69.304 | 71.848 | +2.84% | +0.25% | 0.62x | 6.1 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ETH/USD | 1660.78 | 67.624 | 61.230 | +0.89% | +0.28% | 1.50x | 0.1 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XBT/USD | 59965.3 | 67.479 | 62.568 | +1.08% | +0.10% | 1.44x | 0.0 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 8 | FUN/USD | 0.01111 | 66.984 | 67.474 | +9.89% | +0.54% | 0.68x | 18.0 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.499e-06 | 62.875 | 69.931 | +3.64% | +0.03% | 0.28x | 2.9 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XRP/USD | 0.94552 | 61.394 | 59.197 | +0.67% | +0.10% | 1.17x | 1.0 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6635 | 60.989 | 53.166 | +1.28% | +0.05% | 1.76x | 1.5 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 12 | TIA/USD | 0.3362 | 56.001 | 51.974 | +3.16% | +0.12% | 1.34x | 3.0 | 2026-11-29T16:28:35.311137+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 82.263 | 65.3 | +0.69% | 4.59x |
| 2 | NIGHT/USD | 80.575 | 0.05479 | +1.48% | 0.56x |
| 3 | ZEC/USD | 71.848 | 739.67 | +0.25% | 0.62x |
| 4 | PEPE/USD | 69.931 | 3.499e-06 | +0.03% | 0.28x |
| 5 | LIGHTER/USD | 69.550 | 2.846 | +0.60% | 1.80x |
| 6 | SOL/USD | 69.501 | 72.01 | +0.17% | 1.03x |
| 7 | FUN/USD | 67.474 | 0.01111 | +0.54% | 0.68x |
| 8 | XBT/USD | 62.568 | 59965.3 | +0.10% | 1.44x |
| 9 | ETH/USD | 61.230 | 1660.78 | +0.28% | 1.50x |
| 10 | XRP/USD | 59.197 | 0.94552 | +0.10% | 1.17x |
| 11 | SUI/USD | 53.166 | 0.6635 | +0.05% | 1.76x |
| 12 | TIA/USD | 51.974 | 0.3362 | +0.12% | 1.34x |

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

- Persisted scans: 2325; predictions: 20313; observations: 1408339.
- Matured sampled outcomes across 1/6/24/48h: 51512; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 160 (sampled only; not a success-rate estimate).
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

**Writer:** 46283843291 · **Generation:** 2325 · **Legacy run:** 46283843291
**Main quote time:** 2026-11-29T16:28:43.915265+00:00 · **Legacy report time:** 2026-11-29T16:29:35.803070+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.3 | 100.74 | +0.69% | 4.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.05479 | 83.54 | +1.48% | 0.56x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 3 | LIGHTER/USD ⭐ | 2.846 | 80.60 | +0.60% | 1.80x | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 72.01 | 70.67 | +0.17% | 1.03x | STRONG 70/100 | HIGH 62/100 | Watch |
| 5 | ZEC/USD | 739.67 | 69.30 | +0.25% | 0.62x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 6 | ETH/USD | 1660.78 | 67.62 | +0.28% | 1.50x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD ⭐ | 59965.3 | 67.48 | +0.10% | 1.44x | STRONG 79/100 | HIGH 55/100 | Watch |
| 8 | FUN/USD | 0.01111 | 66.98 | +0.54% | 0.68x | MODERATE 58/100 | EXTREME 88/100 | Do nothing |
| 9 | PEPE/USD | 3.499e-06 | 62.87 | +0.03% | 0.28x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 10 | XRP/USD | 0.94552 | 61.39 | +0.10% | 1.17x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 11 | SUI/USD | 0.6635 | 60.99 | +0.05% | 1.76x | MODERATE 65/100 | HIGH 55/100 | Watch |
| 12 | TIA/USD | 0.3362 | 56.00 | +0.12% | 1.34x | MODERATE 63/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 65.38 | 100.00 | +0.69% | 4.59x | 15058 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 72.15 | 78.30 | +0.17% | 1.03x | 35936 | STRONG 74/100 | HIGH 62/100 | Watch |
| 3 | PUMP/USD | 0.00265 | 74.44 | +0.53% | 1.12x | 2796 | MODERATE 67/100 | VERY_HIGH 73/100 | Watch |
| 4 | LIGHTER/USD ⭐ | 2.851 | 71.27 | +0.60% | 1.80x | 1949 | STRONG 86/100 | HIGH 66/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 60006.9 | 67.86 | +0.10% | 1.44x | 121024 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, LIGHTER/USD, SOL/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
