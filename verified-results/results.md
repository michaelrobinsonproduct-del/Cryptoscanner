# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T04:15:35.558420+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52899121226
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 25874dabf7edb2b9b9130c76acbebf7a91563e75 (atomic ledger/results publication)
**Ledger generation:** 6015 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.003784 | 100.535 | 90.362 | +6.53% | +0.56% | 1.74x | 2.6 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.10542 | 99.376 | 99.051 | +8.31% | -0.21% | 1.14x | 1.9 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ACU/USD | 0.1153 | 95.759 | 78.542 | +9.71% | +2.67% | 1.39x | 8.7 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5748 | 91.998 | 78.581 | +3.49% | +0.09% | 2.30x | 1.7 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 69.28 | 91.627 | 86.457 | +4.70% | -0.13% | 1.58x | 2.9 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | DASH/USD | 36.129 | 89.765 | 90.559 | +5.59% | -0.12% | 0.98x | 7.2 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1646.61 | 87.694 | 77.819 | +3.26% | +0.16% | 1.91x | 0.1 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XDG/USD | 0.048177 | 85.494 | 71.732 | +2.44% | +0.17% | 2.29x | 0.6 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XBT/USD | 51205.3 | 81.068 | 72.618 | +2.52% | +0.21% | 1.74x | 0.0 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | SOL/USD | 61.23 | 79.963 | 64.390 | +1.46% | +0.11% | 6.60x | 1.6 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.6423 | 76.373 | 78.324 | +3.66% | -0.54% | 1.07x | 4.5 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 12 | PUMP/USD | 0.003663 | 69.659 | 82.238 | +5.20% | -0.68% | 0.08x | 10.9 | 2026-12-31T04:15:27.772487+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.051 | 0.10542 | -0.21% | 1.14x |
| 2 | DASH/USD | 90.559 | 36.129 | -0.12% | 0.98x |
| 3 | PENGU/USD | 90.362 | 0.003784 | +0.56% | 1.74x |
| 4 | HYPE/USD | 86.457 | 69.28 | -0.13% | 1.58x |
| 5 | PUMP/USD | 82.238 | 0.003663 | -0.68% | 0.08x |
| 6 | SUI/USD | 78.581 | 0.5748 | +0.09% | 2.30x |
| 7 | ACU/USD | 78.542 | 0.1153 | +2.67% | 1.39x |
| 8 | NEAR/USD | 78.324 | 2.6423 | -0.54% | 1.07x |
| 9 | ETH/USD | 77.819 | 1646.61 | +0.16% | 1.91x |
| 10 | XBT/USD | 72.618 | 51205.3 | +0.21% | 1.74x |
| 11 | XDG/USD | 71.732 | 0.048177 | +0.17% | 2.29x |
| 12 | SOL/USD | 64.390 | 61.23 | +0.11% | 6.60x |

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

- Persisted scans: 6015; predictions: 58200; observations: 3632606.
- Matured sampled outcomes across 1/6/24/48h: 178325; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1190 (sampled only; not a success-rate estimate).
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

**Writer:** 52899121226 · **Generation:** 6015 · **Legacy run:** 52899121226
**Main quote time:** 2026-12-31T04:15:35.558420+00:00 · **Legacy report time:** 2026-12-31T04:16:17.740313+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003784 | 100.54 | +0.56% | 1.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD | 0.10542 | 99.38 | -0.21% | 1.14x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 3 | ACU/USD ⭐ | 0.1153 | 95.76 | +2.67% | 1.39x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5748 | 92.00 | +0.09% | 2.30x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD | 69.28 | 91.63 | -0.13% | 1.58x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | DASH/USD | 36.129 | 89.77 | -0.12% | 0.98x | MODERATE 50/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD ⭐ | 1646.61 | 87.69 | +0.16% | 1.91x | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | XDG/USD ⭐ | 0.048177 | 85.49 | +0.17% | 2.29x | STRONG 98/100 | HIGH 55/100 | Watch |
| 9 | XBT/USD ⭐ | 51205.3 | 81.07 | +0.21% | 1.74x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 10 | SOL/USD | 61.23 | 79.96 | +0.11% | 6.60x | STRONG 85/100 | HIGH 55/100 | Watch |
| 11 | NEAR/USD | 2.6423 | 76.37 | -0.54% | 1.07x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 12 | PUMP/USD | 0.003663 | 69.66 | -0.68% | 0.08x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.08377 | 96.74 | +2.64% | 1.96x | 21724 | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5748 | 95.89 | +0.09% | 2.30x | 8021 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1646.51 | 95.09 | +0.16% | 1.91x | 50368 | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | PENGU/USD ⭐ | 0.003784 | 94.34 | +0.56% | 1.74x | 8841 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0481606 | 86.44 | +0.17% | 2.29x | 7216 | STRONG 98/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD ⭐ | 51199.1 | 85.63 | +0.21% | 1.74x | 162413 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 7 | ACU/USD ⭐ | 0.1153 | 84.28 | +2.67% | 1.39x | 21034 | STRONG 97/100 | HIGH 55/100 | Watch |
| 8 | ADA/USD | 0.12973 | 76.41 | +0.10% | 1.44x | 8560 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PENGU/USD, ACU/USD, SUI/USD, ETH/USD, XDG/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
