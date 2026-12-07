# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T18:24:02.610614+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47889278841
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 9f1f4b8441566dd546a45381b810c1e87fef0206 (atomic ledger/results publication)
**Ledger generation:** 3423 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.344 | 120.546 | 91.537 | +8.00% | +2.80% | 2.64x | 9.5 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.68e-06 | 107.256 | 83.673 | +4.87% | +1.72% | 2.92x | 10.9 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 320.02 | 98.425 | 93.751 | +7.31% | +1.38% | 0.78x | 12.5 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XRP/USD | 0.80005 | 96.099 | 81.638 | +4.01% | +1.46% | 1.72x | 2.9 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ETH/USD | 1470.01 | 90.024 | 72.228 | +2.75% | +1.29% | 2.13x | 4.0 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | CT/USD | 0.1444 | 86.621 | 68.836 | +7.04% | +0.56% | 3.80x | 13.9 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XBT/USD | 48082.1 | 86.140 | 78.831 | +3.66% | +1.37% | 1.05x | 3.5 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 8 | LTC/USD | 35.26 | 78.060 | 65.290 | +1.67% | +0.86% | 1.85x | 2.8 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | XLM/USD | 0.123747 | 72.995 | 71.060 | +3.42% | +1.16% | 0.61x | 7.9 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0493663 | 69.441 | 58.910 | +0.75% | +1.20% | 1.45x | 2.7 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 11 | PIEVERSE/USD | 3.7882 | 67.317 | 73.001 | +9.09% | +0.10% | 0.38x | 19.0 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | SUI/USD | 0.592 | 62.894 | 59.756 | +0.92% | +1.30% | 0.66x | 3.4 | 2026-12-07T18:23:54.609400+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 93.751 | 320.02 | +1.38% | 0.78x |
| 2 | VVV/USD | 91.537 | 25.344 | +2.80% | 2.64x |
| 3 | PEPE/USD | 83.673 | 3.68e-06 | +1.72% | 2.92x |
| 4 | XRP/USD | 81.638 | 0.80005 | +1.46% | 1.72x |
| 5 | XBT/USD | 78.831 | 48082.1 | +1.37% | 1.05x |
| 6 | PIEVERSE/USD | 73.001 | 3.7882 | +0.10% | 0.38x |
| 7 | ETH/USD | 72.228 | 1470.01 | +1.29% | 2.13x |
| 8 | XLM/USD | 71.060 | 0.123747 | +1.16% | 0.61x |
| 9 | CT/USD | 68.836 | 0.1444 | +0.56% | 3.80x |
| 10 | LTC/USD | 65.290 | 35.26 | +0.86% | 1.85x |
| 11 | SUI/USD | 59.756 | 0.592 | +1.30% | 0.66x |
| 12 | XDG/USD | 58.910 | 0.0493663 | +1.20% | 1.45x |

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

- Persisted scans: 3423; predictions: 32000; observations: 2076038.
- Matured sampled outcomes across 1/6/24/48h: 91327; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 628 (sampled only; not a success-rate estimate).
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

**Writer:** 47889278841 · **Generation:** 3423 · **Legacy run:** 47889278841
**Main quote time:** 2026-12-07T18:24:02.610614+00:00 · **Legacy report time:** 2026-12-07T18:24:33.724983+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 25.344 | 120.55 | +2.80% | 2.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.68e-06 | 107.26 | +1.72% | 2.92x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XMR/USD | 320.02 | 98.42 | +1.38% | 0.78x | STRONG 74/100 | HIGH 68/100 | Watch |
| 4 | XRP/USD ⭐ | 0.80005 | 96.10 | +1.46% | 1.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1470.01 | 90.02 | +1.29% | 2.13x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | CT/USD | 0.1444 | 86.62 | +0.56% | 3.80x | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 7 | XBT/USD ⭐ | 48082.1 | 86.14 | +1.37% | 1.05x | STRONG 88/100 | HIGH 62/100 | Watch |
| 8 | LTC/USD | 35.26 | 78.06 | +0.86% | 1.85x | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 9 | XLM/USD | 0.123747 | 72.99 | +1.16% | 0.61x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0493663 | 69.44 | +1.20% | 1.45x | STRONG 80/100 | HIGH 55/100 | Watch |
| 11 | PIEVERSE/USD | 3.7882 | 67.32 | +0.10% | 0.38x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 12 | SUI/USD | 0.592 | 62.89 | +1.30% | 0.66x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.80164 | 100.00 | +1.46% | 1.72x | 43242 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.682e-06 | 97.85 | +1.72% | 2.92x | 9140 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD ⭐ | 25.427 | 97.38 | +2.80% | 2.64x | 9305 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1473.68 | 96.32 | +1.29% | 2.13x | 53904 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 48148.2 | 95.95 | +1.37% | 1.05x | 178835 | STRONG 93/100 | HIGH 62/100 | Watch |
| 6 | XPL/USD | 0.02631 | 93.25 | +3.04% | 2.23x | 6188 | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 7 | BCH/USD | 188 | 89.82 | +1.42% | 4.16x | 3925 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | MON/USD | 0.00781 | 84.21 | +1.97% | 2.29x | 4556 | STRONG 92/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** VVV/USD, PEPE/USD, XRP/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
