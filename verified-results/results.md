# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T09:18:56.911123+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46388670272
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 284d08cd23d470198761450eb934b0ef57339fb7 (atomic ledger/results publication)
**Ledger generation:** 2425 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04859 | 68.686 | 55.232 | +3.71% | +0.21% | 2.24x | 8.2 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 2 | USELESS/USD | 0.07703 | 59.384 | 69.205 | +6.60% | -0.28% | 0.16x | 20.8 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 3 | RE/USD | 0.22042 | 59.085 | 65.879 | +11.07% | -1.49% | 1.07x | 20.5 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | WEAK 30/100 | EXTREME 96/100 | Do nothing | WATCH |
| 4 | HYPE/USD | 66.38 | 57.976 | 59.559 | +0.76% | -0.20% | 0.94x | 1.5 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | NEAR/USD | 2.9851 | 53.562 | 60.671 | +1.05% | -0.55% | 0.56x | 3.3 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | PEPE/USD | 3.516e-06 | 50.579 | 50.975 | +1.30% | -0.06% | 0.99x | 2.8 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | SPACE/USD | 0.005473 | 50.082 | 35.097 | +1.13% | +2.18% | 1.41x | 9.1 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 8 | AKT/USD | 0.4868 | 48.444 | 47.156 | +3.09% | -0.51% | 1.38x | 12.3 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 9 | XLM/USD | 0.12238 | 47.104 | 46.896 | +0.30% | -0.06% | 1.05x | 3.2 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.6395 | 32.789 | 41.569 | +1.40% | -0.41% | 0.32x | 1.6 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | BAT/USD | 0.07423 | 26.664 | 34.392 | +0.95% | -0.08% | 0.27x | 6.7 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | WEAK 18/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | PONS/USD | 0.1202 | 18.696 | 14.586 | +0.50% | +1.18% | 0.82x | 41.8 | 2026-11-30T09:18:49.283149+00:00 | Not calibrated | WEAK 24/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 69.205 | 0.07703 | -0.28% | 0.16x |
| 2 | RE/USD | 65.879 | 0.22042 | -1.49% | 1.07x |
| 3 | NEAR/USD | 60.671 | 2.9851 | -0.55% | 0.56x |
| 4 | HYPE/USD | 59.559 | 66.38 | -0.20% | 0.94x |
| 5 | SKY/USD | 55.232 | 0.04859 | +0.21% | 2.24x |
| 6 | PEPE/USD | 50.975 | 3.516e-06 | -0.06% | 0.99x |
| 7 | AKT/USD | 47.156 | 0.4868 | -0.51% | 1.38x |
| 8 | XLM/USD | 46.896 | 0.12238 | -0.06% | 1.05x |
| 9 | DOT/USD | 41.569 | 0.6395 | -0.41% | 0.32x |
| 10 | SPACE/USD | 35.097 | 0.005473 | +2.18% | 1.41x |
| 11 | BAT/USD | 34.392 | 0.07423 | -0.08% | 0.27x |
| 12 | PONS/USD | 14.586 | 0.1202 | +1.18% | 0.82x |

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

- Persisted scans: 2425; predictions: 21447; observations: 1469237.
- Matured sampled outcomes across 1/6/24/48h: 55307; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46388670272 · **Generation:** 2425 · **Legacy run:** 46388670272
**Main quote time:** 2026-11-30T09:18:56.911123+00:00 · **Legacy report time:** 2026-11-30T09:19:38.388356+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04859 | 68.69 | +0.21% | 2.24x | STRONG 99/100 | HIGH 60/100 | Consider small entry |
| 2 | USELESS/USD | 0.07703 | 59.38 | -0.28% | 0.16x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 3 | RE/USD | 0.22042 | 59.08 | -1.49% | 1.07x | WEAK 30/100 | EXTREME 96/100 | Do nothing |
| 4 | HYPE/USD | 66.38 | 57.98 | -0.20% | 0.94x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 5 | NEAR/USD | 2.9851 | 53.56 | -0.55% | 0.56x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | PEPE/USD | 3.516e-06 | 50.58 | -0.06% | 0.99x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 7 | SPACE/USD | 0.005473 | 50.08 | +2.18% | 1.41x | STRONG 70/100 | HIGH 60/100 | Watch |
| 8 | AKT/USD | 0.4868 | 48.44 | -0.51% | 1.38x | WEAK 39/100 | VERY_HIGH 72/100 | Watch |
| 9 | XLM/USD | 0.12238 | 47.10 | -0.06% | 1.05x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 10 | DOT/USD | 0.6395 | 32.79 | -0.41% | 0.32x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | BAT/USD | 0.07423 | 26.66 | -0.08% | 0.27x | WEAK 18/100 | EXTREME 88/100 | Do nothing |
| 12 | PONS/USD | 0.1202 | 18.70 | +1.18% | 0.82x | WEAK 24/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04866 | 78.62 | +0.21% | 2.24x | 4140 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
