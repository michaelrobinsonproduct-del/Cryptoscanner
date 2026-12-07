# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T05:42:35.951880+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47757919034
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 15c1f5e5316c9f0b61d533f43a582d9bb7f96ed3 (atomic ledger/results publication)
**Ledger generation:** 3348 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.05921 | 89.693 | 59.150 | +1.32% | +3.11% | 2.71x | 10.1 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | VVV/USD | 24.417 | 89.355 | 71.422 | +4.05% | +0.59% | 4.65x | 8.6 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XBT/USD | 47576.9 | 82.396 | 72.964 | +2.57% | -0.39% | 2.14x | 0.0 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PEPE/USD | 3.594e-06 | 77.689 | 69.173 | +2.42% | -0.94% | 2.32x | 5.6 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1482.99 | 75.173 | 80.550 | +3.65% | -0.22% | 0.57x | 0.1 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0496579 | 74.865 | 63.910 | +1.35% | -0.81% | 3.14x | 1.0 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5937 | 74.532 | 61.788 | +1.21% | -0.45% | 7.72x | 3.4 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 8 | UNI/USD | 4.0715 | 70.091 | 55.985 | +1.67% | -0.18% | 3.44x | 3.2 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 61.55 | 69.810 | 57.954 | +0.65% | -0.63% | 5.01x | 3.3 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XRP/USD | 0.78077 | 68.696 | 65.017 | +1.50% | -0.36% | 1.55x | 1.0 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 11 | TRX/USD | 0.264529 | 66.444 | 52.627 | +0.27% | -0.24% | 2.51x | 1.8 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XLM/USD | 0.12 | 65.562 | 53.971 | +0.28% | -0.37% | 2.34x | 5.9 | 2026-12-07T05:42:27.598488+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 80.550 | 1482.99 | -0.22% | 0.57x |
| 2 | XBT/USD | 72.964 | 47576.9 | -0.39% | 2.14x |
| 3 | VVV/USD | 71.422 | 24.417 | +0.59% | 4.65x |
| 4 | PEPE/USD | 69.173 | 3.594e-06 | -0.94% | 2.32x |
| 5 | XRP/USD | 65.017 | 0.78077 | -0.36% | 1.55x |
| 6 | XDG/USD | 63.910 | 0.0496579 | -0.81% | 3.14x |
| 7 | SUI/USD | 61.788 | 0.5937 | -0.45% | 7.72x |
| 8 | STRK/USD | 59.150 | 0.05921 | +3.11% | 2.71x |
| 9 | SOL/USD | 57.954 | 61.55 | -0.63% | 5.01x |
| 10 | UNI/USD | 55.985 | 4.0715 | -0.18% | 3.44x |
| 11 | XLM/USD | 53.971 | 0.12 | -0.37% | 2.34x |
| 12 | TRX/USD | 52.627 | 0.264529 | -0.24% | 2.51x |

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

- Persisted scans: 3348; predictions: 31100; observations: 2030648.
- Matured sampled outcomes across 1/6/24/48h: 87930; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47757919034 · **Generation:** 3348 · **Legacy run:** 47757919034
**Main quote time:** 2026-12-07T05:42:35.951880+00:00 · **Legacy report time:** 2026-12-07T05:43:04.729591+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.05921 | 89.69 | +3.11% | 2.71x | STRONG 95/100 | VERY_HIGH 71/100 | Watch |
| 2 | VVV/USD ⭐ | 24.417 | 89.35 | +0.59% | 4.65x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD | 47576.9 | 82.40 | -0.39% | 2.14x | STRONG 71/100 | HIGH 61/100 | Watch |
| 4 | PEPE/USD | 3.594e-06 | 77.69 | -0.94% | 2.32x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | ETH/USD | 1482.99 | 75.17 | -0.22% | 0.57x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 6 | XDG/USD | 0.0496579 | 74.86 | -0.81% | 3.14x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.5937 | 74.53 | -0.45% | 7.72x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 8 | UNI/USD | 4.0715 | 70.09 | -0.18% | 3.44x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD | 61.55 | 69.81 | -0.63% | 5.01x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 10 | XRP/USD | 0.78077 | 68.70 | -0.36% | 1.55x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 11 | TRX/USD | 0.264529 | 66.44 | -0.24% | 2.51x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 12 | XLM/USD | 0.12 | 65.56 | -0.37% | 2.34x | MODERATE 63/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.417 | 90.17 | +0.59% | 4.65x | 8054 | STRONG 100/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
