# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T18:33:48.782306+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47891248814
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** e5164137885e86002f9636bac1d5ce722cec08cb (atomic ledger/results publication)
**Ledger generation:** 3424 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.992 | 106.986 | 90.385 | +6.50% | +0.32% | 2.91x | 11.2 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.67e-06 | 103.501 | 84.392 | +4.59% | +0.82% | 5.17x | 5.5 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 322.18 | 99.095 | 94.409 | +8.03% | +1.24% | 0.85x | 11.2 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | STRONG 75/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XRP/USD | 0.79908 | 98.211 | 81.503 | +3.88% | +0.34% | 6.29x | 1.4 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ETH/USD | 1469.36 | 91.891 | 73.881 | +2.70% | +0.60% | 2.72x | 0.1 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 48089.5 | 87.106 | 79.099 | +3.67% | +0.74% | 1.43x | 3.2 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CT/USD | 0.1449 | 85.260 | 68.870 | +7.41% | +0.28% | 4.67x | 13.8 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | LTC/USD | 35.17 | 80.892 | 63.469 | +1.41% | +0.48% | 5.34x | 2.8 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | XPL/USD | 0.02572 | 78.175 | 74.036 | +9.82% | -2.17% | 14.44x | 11.7 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | PIEVERSE/USD | 3.8091 | 75.122 | 71.840 | +9.69% | +0.54% | 1.06x | 21.3 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | XLM/USD | 0.12378 | 73.646 | 73.537 | +3.44% | -0.08% | 1.05x | 3.2 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0493329 | 73.023 | 59.739 | +0.68% | +0.62% | 2.02x | 0.1 | 2026-12-07T18:33:40.621674+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 94.409 | 322.18 | +1.24% | 0.85x |
| 2 | VVV/USD | 90.385 | 24.992 | +0.32% | 2.91x |
| 3 | PEPE/USD | 84.392 | 3.67e-06 | +0.82% | 5.17x |
| 4 | XRP/USD | 81.503 | 0.79908 | +0.34% | 6.29x |
| 5 | XBT/USD | 79.099 | 48089.5 | +0.74% | 1.43x |
| 6 | XPL/USD | 74.036 | 0.02572 | -2.17% | 14.44x |
| 7 | ETH/USD | 73.881 | 1469.36 | +0.60% | 2.72x |
| 8 | XLM/USD | 73.537 | 0.12378 | -0.08% | 1.05x |
| 9 | PIEVERSE/USD | 71.840 | 3.8091 | +0.54% | 1.06x |
| 10 | CT/USD | 68.870 | 0.1449 | +0.28% | 4.67x |
| 11 | LTC/USD | 63.469 | 35.17 | +0.48% | 5.34x |
| 12 | XDG/USD | 59.739 | 0.0493329 | +0.62% | 2.02x |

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

- Persisted scans: 3424; predictions: 32012; observations: 2076636.
- Matured sampled outcomes across 1/6/24/48h: 91363; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 47891248814 · **Generation:** 3424 · **Legacy run:** 47891248814
**Main quote time:** 2026-12-07T18:33:48.782306+00:00 · **Legacy report time:** 2026-12-07T18:34:20.456383+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.992 | 106.99 | +0.32% | 2.91x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.67e-06 | 103.50 | +0.82% | 5.17x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD | 322.18 | 99.09 | +1.24% | 0.85x | STRONG 75/100 | HIGH 68/100 | Watch |
| 4 | XRP/USD ⭐ | 0.79908 | 98.21 | +0.34% | 6.29x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ETH/USD ⭐ | 1469.36 | 91.89 | +0.60% | 2.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 48089.5 | 87.11 | +0.74% | 1.43x | STRONG 99/100 | HIGH 55/100 | Watch |
| 7 | CT/USD | 0.1449 | 85.26 | +0.28% | 4.67x | STRONG 93/100 | VERY_HIGH 73/100 | Watch |
| 8 | LTC/USD | 35.17 | 80.89 | +0.48% | 5.34x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 9 | XPL/USD | 0.02572 | 78.18 | -2.17% | 14.44x | MODERATE 64/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | PIEVERSE/USD | 3.8091 | 75.12 | +0.54% | 1.06x | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 11 | XLM/USD | 0.12378 | 73.65 | -0.08% | 1.05x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 12 | XDG/USD | 0.0493329 | 73.02 | +0.62% | 2.02x | STRONG 92/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.663e-06 | 100.00 | +0.82% | 5.17x | 9192 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.79842 | 100.00 | +0.34% | 6.29x | 43453 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 48058.3 | 99.17 | +0.74% | 1.43x | 178487 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ETH/USD ⭐ | 1468.77 | 92.48 | +0.60% | 2.72x | 53911 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | VVV/USD ⭐ | 25.105 | 91.26 | +0.32% | 2.91x | 9346 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | BCH/USD | 187.75 | 89.46 | +0.93% | 3.91x | 3930 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | MON/USD | 0.00781 | 81.78 | +1.42% | 2.09x | 4586 | STRONG 91/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** VVV/USD, PEPE/USD, XRP/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
