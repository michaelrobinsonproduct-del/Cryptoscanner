# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T10:54:29.372932+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48766531672
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 63d75d96c336fd67cd74428c0073059b0ee8f912 (atomic ledger/results publication)
**Ledger generation:** 3785 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.121261 | 91.740 | 75.462 | +3.38% | +0.26% | 6.51x | 6.4 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | AKE/USD | 0.00056923 | 78.029 | 62.100 | +6.90% | +0.69% | 2.25x | 29.3 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | STRONG 84/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | LTC/USD | 37.03 | 77.664 | 71.726 | +2.78% | +1.15% | 1.02x | 5.4 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1158 | 73.531 | 68.279 | +9.66% | +0.87% | 1.09x | 17.3 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | TRUST/USD | 0.08159 | 70.459 | 66.782 | +9.03% | -2.26% | 17.58x | 29.5 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | SENT/USD | 0.025081 | 67.865 | 71.938 | +8.06% | +0.67% | 0.26x | 8.4 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5777 | 67.576 | 62.475 | +1.32% | +0.44% | 1.29x | 3.5 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1461.77 | 65.756 | 61.505 | +0.93% | +0.35% | 1.25x | 0.1 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.09873 | 63.554 | 65.667 | +2.25% | +0.15% | 0.71x | 10.1 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | TRX/USD | 0.269665 | 58.380 | 43.224 | +0.51% | +0.03% | 4.28x | 1.3 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 11 | AUD/USD | 0.65335 | 55.534 | 40.503 | +0.67% | +0.01% | 3.63x | 2.3 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0476072 | 52.722 | 60.747 | +1.52% | +0.32% | 0.04x | 0.9 | 2026-12-11T10:54:20.763385+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 75.462 | 0.121261 | +0.26% | 6.51x |
| 2 | SENT/USD | 71.938 | 0.025081 | +0.67% | 0.26x |
| 3 | LTC/USD | 71.726 | 37.03 | +1.15% | 1.02x |
| 4 | PONS/USD | 68.279 | 0.1158 | +0.87% | 1.09x |
| 5 | TRUST/USD | 66.782 | 0.08159 | -2.26% | 17.58x |
| 6 | ALGO/USD | 65.667 | 0.09873 | +0.15% | 0.71x |
| 7 | SUI/USD | 62.475 | 0.5777 | +0.44% | 1.29x |
| 8 | AKE/USD | 62.100 | 0.00056923 | +0.69% | 2.25x |
| 9 | ETH/USD | 61.505 | 1461.77 | +0.35% | 1.25x |
| 10 | XDG/USD | 60.747 | 0.0476072 | +0.32% | 0.04x |
| 11 | TRX/USD | 43.224 | 0.269665 | +0.03% | 4.28x |
| 12 | AUD/USD | 40.503 | 0.65335 | +0.01% | 3.63x |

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

- Persisted scans: 3785; predictions: 35671; observations: 2291203.
- Matured sampled outcomes across 1/6/24/48h: 101843; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 698 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48766531672 · **Generation:** 3785 · **Legacy run:** 48766531672
**Main quote time:** 2026-12-11T10:54:29.372932+00:00 · **Legacy report time:** 2026-12-11T10:55:17.383348+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD | 0.121261 | 91.74 | +0.26% | 6.51x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | AKE/USD | 0.00056923 | 78.03 | +0.69% | 2.25x | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 3 | LTC/USD | 37.03 | 77.66 | +1.15% | 1.02x | STRONG 74/100 | HIGH 62/100 | Watch |
| 4 | PONS/USD ⭐ | 0.1158 | 73.53 | +0.87% | 1.09x | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 5 | TRUST/USD | 0.08159 | 70.46 | -2.26% | 17.58x | MODERATE 55/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | SENT/USD | 0.025081 | 67.87 | +0.67% | 0.26x | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |
| 7 | SUI/USD | 0.5777 | 67.58 | +0.44% | 1.29x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1461.77 | 65.76 | +0.35% | 1.25x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 9 | ALGO/USD | 0.09873 | 63.55 | +0.15% | 0.71x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 10 | TRX/USD | 0.269665 | 58.38 | +0.03% | 4.28x | STRONG 74/100 | HIGH 55/100 | Watch |
| 11 | AUD/USD | 0.65335 | 55.53 | +0.01% | 3.63x | STRONG 73/100 | HIGH 55/100 | Watch |
| 12 | XDG/USD | 0.0476072 | 52.72 | +0.32% | 0.04x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1156 | 74.61 | +0.70% | 1.34x | 4884 | STRONG 87/100 | HIGH 66/100 | Watch |

**Same-run overlap:** PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
