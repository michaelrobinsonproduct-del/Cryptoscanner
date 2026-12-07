# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T15:34:00.616261+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47854711695
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 41f5994f7ea14617dd4a737898798494de01c8de (atomic ledger/results publication)
**Ledger generation:** 3406 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.705e-06 | 97.272 | 88.385 | +5.59% | -0.24% | 2.01x | 10.8 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 2 | XMR/USD | 317.28 | 94.164 | 95.146 | +6.39% | +0.59% | 0.61x | 9.1 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XRP/USD | 0.79514 | 77.858 | 75.586 | +3.37% | -0.04% | 1.25x | 6.0 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 4 | KAS/USD | 0.02747 | 71.909 | 64.584 | +5.29% | -0.37% | 1.92x | 25.5 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | XPL/USD | 0.02506 | 71.763 | 72.174 | +7.00% | -1.58% | 1.75x | 16.0 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XLM/USD | 0.12396 | 71.386 | 69.626 | +3.59% | -0.01% | 1.18x | 9.8 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | MODERATE 46/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1464.5 | 70.450 | 69.385 | +2.36% | -0.33% | 1.27x | 4.3 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 8 | BCH/USD | 187.23 | 68.778 | 62.865 | +3.79% | -0.34% | 1.76x | 10.2 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | MODERATE 49/100 | HIGH 67/100 | Watch | WATCH |
| 9 | STX/USD | 0.217 | 66.394 | 65.453 | +5.70% | -0.37% | 1.28x | 13.9 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0494816 | 64.795 | 59.254 | +0.99% | -0.52% | 1.81x | 5.3 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | CRO/USD | 0.03534 | 60.593 | 56.627 | +4.09% | +0.03% | 1.38x | 5.7 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XBT/USD | 47408.2 | 60.405 | 66.692 | +2.20% | -0.32% | 0.53x | 7.5 | 2026-12-07T15:33:52.666017+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.146 | 317.28 | +0.59% | 0.61x |
| 2 | PEPE/USD | 88.385 | 3.705e-06 | -0.24% | 2.01x |
| 3 | XRP/USD | 75.586 | 0.79514 | -0.04% | 1.25x |
| 4 | XPL/USD | 72.174 | 0.02506 | -1.58% | 1.75x |
| 5 | XLM/USD | 69.626 | 0.12396 | -0.01% | 1.18x |
| 6 | ETH/USD | 69.385 | 1464.5 | -0.33% | 1.27x |
| 7 | XBT/USD | 66.692 | 47408.2 | -0.32% | 0.53x |
| 8 | STX/USD | 65.453 | 0.217 | -0.37% | 1.28x |
| 9 | KAS/USD | 64.584 | 0.02747 | -0.37% | 1.92x |
| 10 | BCH/USD | 62.865 | 187.23 | -0.34% | 1.76x |
| 11 | XDG/USD | 59.254 | 0.0494816 | -0.52% | 1.81x |
| 12 | CRO/USD | 56.627 | 0.03534 | +0.03% | 1.38x |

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

- Persisted scans: 3406; predictions: 31796; observations: 2065872.
- Matured sampled outcomes across 1/6/24/48h: 90565; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 620 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47854711695 · **Generation:** 3406 · **Legacy run:** 47854711695
**Main quote time:** 2026-12-07T15:34:00.616261+00:00 · **Legacy report time:** 2026-12-07T15:34:32.657783+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.705e-06 | 97.27 | -0.24% | 2.01x | STRONG 74/100 | HIGH 67/100 | Watch |
| 2 | XMR/USD | 317.28 | 94.16 | +0.59% | 0.61x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 3 | XRP/USD | 0.79514 | 77.86 | -0.04% | 1.25x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 4 | KAS/USD | 0.02747 | 71.91 | -0.37% | 1.92x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |
| 5 | XPL/USD | 0.02506 | 71.76 | -1.58% | 1.75x | MODERATE 51/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XLM/USD | 0.12396 | 71.39 | -0.01% | 1.18x | MODERATE 46/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD | 1464.5 | 70.45 | -0.33% | 1.27x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 8 | BCH/USD | 187.23 | 68.78 | -0.34% | 1.76x | MODERATE 49/100 | HIGH 67/100 | Watch |
| 9 | STX/USD | 0.217 | 66.39 | -0.37% | 1.28x | WEAK 38/100 | VERY_HIGH 72/100 | Watch |
| 10 | XDG/USD | 0.0494816 | 64.79 | -0.52% | 1.81x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | CRO/USD | 0.03534 | 60.59 | +0.03% | 1.38x | MODERATE 65/100 | HIGH 67/100 | Watch |
| 12 | XBT/USD | 47408.2 | 60.40 | -0.32% | 0.53x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |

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
