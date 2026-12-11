# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T09:59:50.591468+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48758556034
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7db2a2cf8f6202e0c55da2f503ace999e06f72e0 (atomic ledger/results publication)
**Ledger generation:** 3781 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.11969 | 81.410 | 65.394 | +2.04% | +0.20% | 4.97x | 3.9 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PONS/USD | 0.1119 | 80.404 | 69.074 | +5.97% | +3.11% | 0.58x | 8.9 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | STRONG 70/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | PIEVERSE/USD | 4.6009 | 64.608 | 60.412 | +5.00% | +1.26% | 0.79x | 15.3 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | LTC/USD | 36.45 | 62.199 | 60.415 | +1.17% | +0.52% | 0.92x | 5.5 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XDG/USD | 0.04737 | 61.910 | 54.980 | +1.01% | +0.67% | 1.36x | 0.4 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XAUT/USD | 3710.9 | 61.246 | 45.315 | +1.47% | +0.19% | 18.09x | 0.3 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 7 | AKE/USD | 0.00056181 | 55.876 | 56.794 | +5.50% | +0.85% | 0.48x | 26.8 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | MODERATE 48/100 | EXTREME 94/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1452.79 | 55.349 | 57.165 | +0.31% | +0.59% | 0.53x | 0.1 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5727 | 54.848 | 57.192 | +0.44% | +0.54% | 0.49x | 1.7 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | GBP/USD | 1.29591 | 53.236 | 57.824 | +0.43% | +0.04% | 0.52x | 0.3 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 442.3 | 52.044 | 40.562 | +0.44% | +0.56% | 1.87x | 2.0 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 12 | POL/USD | 0.06163 | 48.620 | 33.132 | +0.82% | +0.10% | 116.08x | 9.7 | 2026-12-11T09:59:42.951181+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 69.074 | 0.1119 | +3.11% | 0.58x |
| 2 | XLM/USD | 65.394 | 0.11969 | +0.20% | 4.97x |
| 3 | LTC/USD | 60.415 | 36.45 | +0.52% | 0.92x |
| 4 | PIEVERSE/USD | 60.412 | 4.6009 | +1.26% | 0.79x |
| 5 | GBP/USD | 57.824 | 1.29591 | +0.04% | 0.52x |
| 6 | SUI/USD | 57.192 | 0.5727 | +0.54% | 0.49x |
| 7 | ETH/USD | 57.165 | 1452.79 | +0.59% | 0.53x |
| 8 | AKE/USD | 56.794 | 0.00056181 | +0.85% | 0.48x |
| 9 | XDG/USD | 54.980 | 0.04737 | +0.67% | 1.36x |
| 10 | XAUT/USD | 45.315 | 3710.9 | +0.19% | 18.09x |
| 11 | BNB/USD | 40.562 | 442.3 | +0.56% | 1.87x |
| 12 | POL/USD | 33.132 | 0.06163 | +0.10% | 116.08x |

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

- Persisted scans: 3781; predictions: 35623; observations: 2288819.
- Matured sampled outcomes across 1/6/24/48h: 101655; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 696 (sampled only; not a success-rate estimate).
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

**Writer:** 48758556034 · **Generation:** 3781 · **Legacy run:** 48758556034
**Main quote time:** 2026-12-11T09:59:50.591468+00:00 · **Legacy report time:** 2026-12-11T10:00:25.485547+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD | 0.11969 | 81.41 | +0.20% | 4.97x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 2 | PONS/USD | 0.1119 | 80.40 | +3.11% | 0.58x | STRONG 70/100 | EXTREME 85/100 | Do nothing |
| 3 | PIEVERSE/USD | 4.6009 | 64.61 | +1.26% | 0.79x | MODERATE 57/100 | VERY_HIGH 73/100 | Watch |
| 4 | LTC/USD | 36.45 | 62.20 | +0.52% | 0.92x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 5 | XDG/USD ⭐ | 0.04737 | 61.91 | +0.67% | 1.36x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | XAUT/USD ⭐ | 3710.9 | 61.25 | +0.19% | 18.09x | STRONG 86/100 | HIGH 60/100 | Watch |
| 7 | AKE/USD | 0.00056181 | 55.88 | +0.85% | 0.48x | MODERATE 48/100 | EXTREME 94/100 | Do nothing |
| 8 | ETH/USD | 1452.79 | 55.35 | +0.59% | 0.53x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | SUI/USD | 0.5727 | 54.85 | +0.54% | 0.49x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | GBP/USD | 1.29591 | 53.24 | +0.04% | 0.52x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 442.3 | 52.04 | +0.56% | 1.87x | STRONG 71/100 | HIGH 55/100 | Watch |
| 12 | POL/USD | 0.06163 | 48.62 | +0.10% | 116.08x | MODERATE 69/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0473279 | 68.01 | +0.59% | 14.56x | 6128 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | XAUT/USD ⭐ | 3710.9 | 65.58 | +0.12% | 3.69x | 2786 | STRONG 88/100 | HIGH 60/100 | Watch |

**Same-run overlap:** XDG/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
