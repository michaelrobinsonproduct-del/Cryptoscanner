# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T05:40:51.396870+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46360500666
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 9b7b312848ff885a31fa7132aa4de1121146524b (atomic ledger/results publication)
**Ledger generation:** 2404 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.9828 | 76.399 | 61.633 | +0.97% | -0.05% | 12.11x | 0.3 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.94151 | 70.442 | 57.435 | +0.40% | -0.09% | 2.35x | 0.7 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PEPE/USD | 3.53e-06 | 68.398 | 53.681 | +1.70% | -0.06% | 5.83x | 5.6 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 67.1 | 60.679 | 67.218 | +1.85% | -0.12% | 0.41x | 1.5 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | SOL/USD | 71.77 | 60.462 | 58.720 | +0.63% | -0.11% | 1.23x | 1.4 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ZEC/USD | 761.52 | 57.027 | 62.200 | +1.48% | -0.61% | 0.79x | 6.3 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | AVAX/USD | 6.422 | 54.324 | 43.992 | +0.56% | -0.12% | 2.10x | 3.1 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ETH/USD | 1672.78 | 54.154 | 62.687 | +1.10% | -0.19% | 0.24x | 0.1 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | VVV/USD | 25.915 | 48.340 | 53.999 | +1.08% | -0.31% | 0.59x | 8.5 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.6324 | 43.055 | 33.721 | +0.27% | -0.22% | 2.04x | 1.6 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SKY/USD | 0.04794 | 40.151 | 46.389 | +2.33% | +0.57% | 0.09x | 6.3 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | UNI/USD | 4.6694 | 31.077 | 38.268 | +0.45% | -0.04% | 0.30x | 4.5 | 2026-11-30T05:40:43.494684+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 67.218 | 67.1 | -0.12% | 0.41x |
| 2 | ETH/USD | 62.687 | 1672.78 | -0.19% | 0.24x |
| 3 | ZEC/USD | 62.200 | 761.52 | -0.61% | 0.79x |
| 4 | NEAR/USD | 61.633 | 2.9828 | -0.05% | 12.11x |
| 5 | SOL/USD | 58.720 | 71.77 | -0.11% | 1.23x |
| 6 | XRP/USD | 57.435 | 0.94151 | -0.09% | 2.35x |
| 7 | VVV/USD | 53.999 | 25.915 | -0.31% | 0.59x |
| 8 | PEPE/USD | 53.681 | 3.53e-06 | -0.06% | 5.83x |
| 9 | SKY/USD | 46.389 | 0.04794 | +0.57% | 0.09x |
| 10 | AVAX/USD | 43.992 | 6.422 | -0.12% | 2.10x |
| 11 | UNI/USD | 38.268 | 4.6694 | -0.04% | 0.30x |
| 12 | DOT/USD | 33.721 | 0.6324 | -0.22% | 2.04x |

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

- Persisted scans: 2404; predictions: 21197; observations: 1456450.
- Matured sampled outcomes across 1/6/24/48h: 54582; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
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

**Writer:** 46360500666 · **Generation:** 2404 · **Legacy run:** 46360500666
**Main quote time:** 2026-11-30T05:40:51.396870+00:00 · **Legacy report time:** 2026-11-30T05:41:54.980336+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.9828 | 76.40 | -0.05% | 12.11x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD | 0.94151 | 70.44 | -0.09% | 2.35x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | PEPE/USD | 3.53e-06 | 68.40 | -0.06% | 5.83x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 67.1 | 60.68 | -0.12% | 0.41x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 5 | SOL/USD | 71.77 | 60.46 | -0.11% | 1.23x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | ZEC/USD | 761.52 | 57.03 | -0.61% | 0.79x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 7 | AVAX/USD | 6.422 | 54.32 | -0.12% | 2.10x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | ETH/USD | 1672.78 | 54.15 | -0.19% | 0.24x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | VVV/USD | 25.915 | 48.34 | -0.31% | 0.59x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | DOT/USD | 0.6324 | 43.06 | -0.22% | 2.04x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 11 | SKY/USD | 0.04794 | 40.15 | +0.57% | 0.09x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 12 | UNI/USD | 4.6694 | 31.08 | -0.04% | 0.30x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |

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
