# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T05:35:10.925151+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47484088376
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d56001ca82376c1211bad93f4958c2d66cd7c2f2 (atomic ledger/results publication)
**Ledger generation:** 3088 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LIGHTER/USD | 2.205 | 98.177 | 77.211 | +7.09% | +1.19% | 13.04x | 22.7 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | STRONG 94/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | VVV/USD | 22.36 | 87.639 | 69.828 | +3.43% | +0.56% | 2.87x | 18.3 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | STRONG 94/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | CC/USD | 0.06784 | 85.987 | 70.692 | +5.10% | +0.06% | 2.68x | 13.3 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ENA/USD | 0.0882 | 77.688 | 75.678 | +3.76% | -0.11% | 1.26x | 11.4 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5676 | 76.228 | 70.269 | +2.31% | +0.09% | 1.55x | 1.8 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.04465 | 75.674 | 63.898 | +1.43% | -0.56% | 2.46x | 2.2 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.7368 | 74.569 | 74.052 | +6.91% | -0.14% | 1.12x | 21.7 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 8 | XLM/USD | 0.106301 | 72.963 | 70.243 | +2.47% | -0.65% | 1.60x | 4.0 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 9 | AVAX/USD | 5.485 | 72.056 | 58.963 | +0.96% | -0.38% | 3.07x | 5.5 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 10 | BNB/USD | 440.6 | 70.870 | 71.719 | +2.53% | +0.03% | 0.90x | 2.0 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 11 | TAO/USD | 146.8978 | 67.009 | 71.589 | +2.52% | -0.24% | 0.66x | 2.1 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | AUD/USD | 0.6581 | 64.176 | 54.292 | +0.29% | +0.14% | 1.92x | 5.5 | 2026-12-05T05:35:02.108162+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LIGHTER/USD | 77.211 | 2.205 | +1.19% | 13.04x |
| 2 | ENA/USD | 75.678 | 0.0882 | -0.11% | 1.26x |
| 3 | TRUMP/USD | 74.052 | 0.7368 | -0.14% | 1.12x |
| 4 | BNB/USD | 71.719 | 440.6 | +0.03% | 0.90x |
| 5 | TAO/USD | 71.589 | 146.8978 | -0.24% | 0.66x |
| 6 | CC/USD | 70.692 | 0.06784 | +0.06% | 2.68x |
| 7 | SUI/USD | 70.269 | 0.5676 | +0.09% | 1.55x |
| 8 | XLM/USD | 70.243 | 0.106301 | -0.65% | 1.60x |
| 9 | VVV/USD | 69.828 | 22.36 | +0.56% | 2.87x |
| 10 | HBAR/USD | 63.898 | 0.04465 | -0.56% | 2.46x |
| 11 | AVAX/USD | 58.963 | 5.485 | -0.38% | 3.07x |
| 12 | AUD/USD | 54.292 | 0.6581 | +0.14% | 1.92x |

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

- Persisted scans: 3088; predictions: 28055; observations: 1872776.
- Matured sampled outcomes across 1/6/24/48h: 77540; gap abstentions: 31013. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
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

**Writer:** 47484088376 · **Generation:** 3088 · **Legacy run:** 47484088376
**Main quote time:** 2026-12-05T05:35:10.925151+00:00 · **Legacy report time:** 2026-12-05T05:35:39.090467+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.205 | 98.18 | +1.19% | 13.04x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 22.36 | 87.64 | +0.56% | 2.87x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.06784 | 85.99 | +0.06% | 2.68x | STRONG 93/100 | HIGH 61/100 | Watch |
| 4 | ENA/USD | 0.0882 | 77.69 | -0.11% | 1.26x | WEAK 44/100 | HIGH 67/100 | Watch |
| 5 | SUI/USD | 0.5676 | 76.23 | +0.09% | 1.55x | STRONG 73/100 | HIGH 55/100 | Watch |
| 6 | HBAR/USD | 0.04465 | 75.67 | -0.56% | 2.46x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | TRUMP/USD | 0.7368 | 74.57 | -0.14% | 1.12x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 8 | XLM/USD | 0.106301 | 72.96 | -0.65% | 1.60x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 9 | AVAX/USD | 5.485 | 72.06 | -0.38% | 3.07x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 10 | BNB/USD | 440.6 | 70.87 | +0.03% | 0.90x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 11 | TAO/USD | 146.8978 | 67.01 | -0.24% | 0.66x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 12 | AUD/USD | 0.6581 | 64.18 | +0.14% | 1.92x | MODERATE 67/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.203 | 89.78 | +1.19% | 13.04x | 8557 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 22.36 | 87.29 | +0.56% | 2.87x | 13339 | STRONG 99/100 | HIGH 67/100 | Consider small entry |
| 3 | CRV/USD | 0.13357 | 83.92 | +0.05% | 12.18x | 12782 | STRONG 82/100 | HIGH 61/100 | Watch |
| 4 | CC/USD ⭐ | 0.06784 | 83.90 | +0.06% | 2.68x | 8681 | STRONG 97/100 | HIGH 55/100 | Watch |
| 5 | FIL/USD | 0.4113 | 76.01 | +0.07% | 1.59x | 14082 | MODERATE 68/100 | HIGH 61/100 | Watch |

**Same-run overlap:** LIGHTER/USD, VVV/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
