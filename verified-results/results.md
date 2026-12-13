# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T01:51:10.290263+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49052684230
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1c48f6ba3548115cdbbce692587955944a4a7415 (atomic ledger/results publication)
**Ledger generation:** 3958 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1465.08 | 73.059 | 58.602 | +0.52% | -0.11% | 9.18x | 0.1 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 47794.6 | 72.453 | 57.811 | +0.40% | -0.07% | 2.74x | 0.0 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 350.04 | 59.437 | 55.636 | +1.60% | +0.97% | 0.89x | 21.2 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | SOL/USD | 57.38 | 55.585 | 56.812 | +0.51% | -0.09% | 0.92x | 3.5 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | ZEC/USD | 721.6 | 55.082 | 60.798 | +1.07% | -0.06% | 0.46x | 3.3 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XLM/USD | 0.123277 | 54.709 | 39.161 | +0.30% | +0.11% | 5.40x | 4.7 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5802 | 53.231 | 39.692 | +0.31% | -0.29% | 6.01x | 1.7 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.78143 | 52.884 | 58.764 | +0.55% | -0.06% | 0.44x | 0.1 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | BNB/USD | 451.43 | 52.012 | 37.278 | +0.37% | -0.05% | 7.39x | 1.6 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 10 | HYPE/USD | 59.44 | 51.812 | 55.929 | +0.25% | +0.08% | 0.55x | 1.7 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5431 | 51.793 | 37.528 | +0.93% | -0.15% | 13.68x | 1.8 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 12 | BLESS/USD | 0.013917 | 51.690 | 62.144 | +7.03% | -0.55% | 0.23x | 31.6 | 2026-12-13T01:51:04.363705+00:00 | Not calibrated | WEAK 21/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | BLESS/USD | 62.144 | 0.013917 | -0.55% | 0.23x |
| 2 | ZEC/USD | 60.798 | 721.6 | -0.06% | 0.46x |
| 3 | XRP/USD | 58.764 | 0.78143 | -0.06% | 0.44x |
| 4 | ETH/USD | 58.602 | 1465.08 | -0.11% | 9.18x |
| 5 | XBT/USD | 57.811 | 47794.6 | -0.07% | 2.74x |
| 6 | SOL/USD | 56.812 | 57.38 | -0.09% | 0.92x |
| 7 | HYPE/USD | 55.929 | 59.44 | +0.08% | 0.55x |
| 8 | XMR/USD | 55.636 | 350.04 | +0.97% | 0.89x |
| 9 | SUI/USD | 39.692 | 0.5802 | -0.29% | 6.01x |
| 10 | XLM/USD | 39.161 | 0.123277 | +0.11% | 5.40x |
| 11 | DOT/USD | 37.528 | 0.5431 | -0.15% | 13.68x |
| 12 | BNB/USD | 37.278 | 451.43 | -0.05% | 7.39x |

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

- Persisted scans: 3958; predictions: 37724; observations: 2395072.
- Matured sampled outcomes across 1/6/24/48h: 110008; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 887 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49052684230 · **Generation:** 3958 · **Legacy run:** 49052684230
**Main quote time:** 2026-12-13T01:51:10.290263+00:00 · **Legacy report time:** 2026-12-13T01:52:04.814884+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1465.08 | 73.06 | -0.11% | 9.18x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 47794.6 | 72.45 | -0.07% | 2.74x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD | 350.04 | 59.44 | +0.97% | 0.89x | MODERATE 50/100 | VERY_HIGH 74/100 | Watch |
| 4 | SOL/USD | 57.38 | 55.59 | -0.09% | 0.92x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 5 | ZEC/USD | 721.6 | 55.08 | -0.06% | 0.46x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XLM/USD | 0.123277 | 54.71 | +0.11% | 5.40x | STRONG 72/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD | 0.5802 | 53.23 | -0.29% | 6.01x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.78143 | 52.88 | -0.06% | 0.44x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | BNB/USD | 451.43 | 52.01 | -0.05% | 7.39x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 10 | HYPE/USD | 59.44 | 51.81 | +0.08% | 0.55x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.5431 | 51.79 | -0.15% | 13.68x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 12 | BLESS/USD | 0.013917 | 51.69 | -0.55% | 0.23x | WEAK 21/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.83661 | 47.03 | +0.22% | 1.07x | 37026 | WEAK 44/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
