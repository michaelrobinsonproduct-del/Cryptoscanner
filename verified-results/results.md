# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T18:03:25.420851+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46709534709
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** dfad5a8e9555f12b7d30932e0cd90bd0fac580fb (atomic ledger/results publication)
**Ledger generation:** 2619 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SUI/USD | 0.6814 | 79.175 | 67.028 | +1.82% | -0.57% | 3.10x | 1.5 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2938 | 77.074 | 85.616 | +4.98% | -0.67% | 0.48x | 8.5 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | XTEN/USD | 0.1413 | 75.137 | 78.643 | +6.32% | +0.36% | 0.47x | 35.4 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | XLM/USD | 0.126083 | 63.003 | 63.878 | +1.59% | -0.44% | 1.13x | 0.1 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1081 | 62.254 | 69.834 | +4.14% | -0.92% | 0.70x | 18.5 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1680.95 | 61.871 | 61.816 | +1.05% | -0.57% | 1.29x | 1.1 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SKY/USD | 0.05261 | 61.804 | 71.453 | +5.58% | -0.40% | 0.23x | 7.6 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | XBT/USD | 60406.9 | 60.279 | 65.208 | +1.46% | -0.35% | 0.68x | 0.0 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | AKE/USD | 0.00095353 | 54.195 | 67.681 | +7.09% | -1.45% | 0.37x | 25.8 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | WEAK 22/100 | EXTREME 97/100 | Do nothing | WATCH |
| 10 | HYPE/USD | 68.79 | 53.817 | 62.719 | +1.21% | -0.58% | 0.40x | 1.5 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | SOL/USD | 73.08 | 53.715 | 60.013 | +0.81% | -0.40% | 0.57x | 1.4 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BILL/USD | 0.004401 | 53.604 | 65.556 | +6.72% | -1.08% | 0.34x | 20.5 | 2026-12-01T18:03:19.036538+00:00 | Not calibrated | WEAK 22/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 85.616 | 3.2938 | -0.67% | 0.48x |
| 2 | XTEN/USD | 78.643 | 0.1413 | +0.36% | 0.47x |
| 3 | SKY/USD | 71.453 | 0.05261 | -0.40% | 0.23x |
| 4 | ENA/USD | 69.834 | 0.1081 | -0.92% | 0.70x |
| 5 | AKE/USD | 67.681 | 0.00095353 | -1.45% | 0.37x |
| 6 | SUI/USD | 67.028 | 0.6814 | -0.57% | 3.10x |
| 7 | BILL/USD | 65.556 | 0.004401 | -1.08% | 0.34x |
| 8 | XBT/USD | 65.208 | 60406.9 | -0.35% | 0.68x |
| 9 | XLM/USD | 63.878 | 0.126083 | -0.44% | 1.13x |
| 10 | HYPE/USD | 62.719 | 68.79 | -0.58% | 0.40x |
| 11 | ETH/USD | 61.816 | 1680.95 | -0.57% | 1.29x |
| 12 | SOL/USD | 60.013 | 73.08 | -0.40% | 0.57x |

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

- Persisted scans: 2619; predictions: 23624; observations: 1587545.
- Matured sampled outcomes across 1/6/24/48h: 63023; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 212 (sampled only; not a success-rate estimate).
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

**Writer:** 46709534709 · **Generation:** 2619 · **Legacy run:** 46709534709
**Main quote time:** 2026-12-01T18:03:25.420851+00:00 · **Legacy report time:** 2026-12-01T18:04:34.709034+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD | 0.6814 | 79.18 | -0.57% | 3.10x | STRONG 70/100 | HIGH 61/100 | Watch |
| 2 | NEAR/USD | 3.2938 | 77.07 | -0.67% | 0.48x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 3 | XTEN/USD | 0.1413 | 75.14 | +0.36% | 0.47x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |
| 4 | XLM/USD | 0.126083 | 63.00 | -0.44% | 1.13x | WEAK 42/100 | HIGH 68/100 | Watch |
| 5 | ENA/USD | 0.1081 | 62.25 | -0.92% | 0.70x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | ETH/USD | 1680.95 | 61.87 | -0.57% | 1.29x | WEAK 41/100 | HIGH 61/100 | Watch |
| 7 | SKY/USD | 0.05261 | 61.80 | -0.40% | 0.23x | WEAK 36/100 | VERY_HIGH 81/100 | Watch |
| 8 | XBT/USD | 60406.9 | 60.28 | -0.35% | 0.68x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 9 | AKE/USD | 0.00095353 | 54.20 | -1.45% | 0.37x | WEAK 22/100 | EXTREME 97/100 | Do nothing |
| 10 | HYPE/USD | 68.79 | 53.82 | -0.58% | 0.40x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | SOL/USD | 73.08 | 53.72 | -0.40% | 0.57x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BILL/USD | 0.004401 | 53.60 | -1.08% | 0.34x | WEAK 22/100 | EXTREME 100/100 | Do nothing |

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
