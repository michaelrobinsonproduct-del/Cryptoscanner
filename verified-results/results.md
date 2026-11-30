# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T10:49:39.352323+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46402819667
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 15730bf93081a1bcc5637229270dd020a42c466c (atomic ledger/results publication)
**Ledger generation:** 2434 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.9949 | 77.151 | 63.499 | +1.38% | -0.27% | 5.70x | 2.3 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 766.7 | 76.532 | 67.576 | +2.17% | +1.05% | 1.37x | 5.2 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XRP/USD | 0.94132 | 72.936 | 57.612 | +0.38% | +0.06% | 4.65x | 0.1 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SKY/USD | 0.0494 | 72.924 | 67.679 | +5.44% | +1.42% | 0.81x | 8.1 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ETH/USD | 1661.26 | 63.554 | 57.813 | +0.41% | +0.14% | 1.50x | 0.1 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ICNT/USD | 0.358 | 57.529 | 56.984 | +5.51% | +0.25% | 0.93x | 30.9 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0582518 | 56.557 | 64.918 | +1.42% | +0.10% | 0.12x | 0.0 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XLM/USD | 0.12326 | 55.632 | 50.797 | +1.02% | -0.08% | 1.53x | 4.1 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 71.58 | 55.605 | 56.853 | +0.36% | +0.14% | 0.81x | 1.4 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.529e-06 | 48.328 | 52.186 | +1.67% | -0.17% | 0.70x | 5.7 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 66.09 | 48.276 | 56.475 | +0.32% | +0.02% | 0.17x | 1.5 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AVAX/USD | 6.427 | 43.261 | 42.941 | +0.64% | +0.05% | 1.01x | 3.1 | 2026-11-30T10:49:31.314353+00:00 | Not calibrated | MODERATE 47/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SKY/USD | 67.679 | 0.0494 | +1.42% | 0.81x |
| 2 | ZEC/USD | 67.576 | 766.7 | +1.05% | 1.37x |
| 3 | XDG/USD | 64.918 | 0.0582518 | +0.10% | 0.12x |
| 4 | NEAR/USD | 63.499 | 2.9949 | -0.27% | 5.70x |
| 5 | ETH/USD | 57.813 | 1661.26 | +0.14% | 1.50x |
| 6 | XRP/USD | 57.612 | 0.94132 | +0.06% | 4.65x |
| 7 | ICNT/USD | 56.984 | 0.358 | +0.25% | 0.93x |
| 8 | SOL/USD | 56.853 | 71.58 | +0.14% | 0.81x |
| 9 | HYPE/USD | 56.475 | 66.09 | +0.02% | 0.17x |
| 10 | PEPE/USD | 52.186 | 3.529e-06 | -0.17% | 0.70x |
| 11 | XLM/USD | 50.797 | 0.12326 | -0.08% | 1.53x |
| 12 | AVAX/USD | 42.941 | 6.427 | +0.05% | 1.01x |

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

- Persisted scans: 2434; predictions: 21554; observations: 1474718.
- Matured sampled outcomes across 1/6/24/48h: 55616; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46402819667 · **Generation:** 2434 · **Legacy run:** 46402819667
**Main quote time:** 2026-11-30T10:49:39.352323+00:00 · **Legacy report time:** 2026-11-30T10:50:35.275325+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.9949 | 77.15 | -0.27% | 5.70x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD ⭐ | 766.7 | 76.53 | +1.05% | 1.37x | STRONG 93/100 | HIGH 55/100 | Watch |
| 3 | XRP/USD ⭐ | 0.94132 | 72.94 | +0.06% | 4.65x | STRONG 91/100 | HIGH 55/100 | Watch |
| 4 | SKY/USD | 0.0494 | 72.92 | +1.42% | 0.81x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 5 | ETH/USD | 1661.26 | 63.55 | +0.14% | 1.50x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 6 | ICNT/USD | 0.358 | 57.53 | +0.25% | 0.93x | MODERATE 49/100 | VERY_HIGH 79/100 | Watch |
| 7 | XDG/USD | 0.0582518 | 56.56 | +0.10% | 0.12x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 8 | XLM/USD | 0.12326 | 55.63 | -0.08% | 1.53x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 71.58 | 55.60 | +0.14% | 0.81x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 10 | PEPE/USD | 3.529e-06 | 48.33 | -0.17% | 0.70x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | HYPE/USD | 66.09 | 48.28 | +0.02% | 0.17x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | AVAX/USD | 6.427 | 43.26 | +0.05% | 1.01x | MODERATE 47/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 767.03 | 80.35 | +0.76% | 1.14x | 24864 | STRONG 85/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.94112 | 64.78 | +0.23% | 4.09x | 20382 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | DOT/USD | 0.642 | 58.41 | +0.17% | 1.25x | 8156 | MODERATE 54/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ZEC/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
