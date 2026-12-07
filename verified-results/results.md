# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T13:34:34.491629+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47831127645
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** db0ce3c3e5f0fe493bde16df8d369304f06c5a8b (atomic ledger/results publication)
**Ledger generation:** 3394 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 317.05 | 90.886 | 95.544 | +6.31% | +0.60% | 0.23x | 7.3 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PEPE/USD | 3.636e-06 | 88.413 | 78.956 | +3.62% | -0.03% | 1.96x | 2.8 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XLM/USD | 0.12301 | 71.855 | 68.457 | +2.80% | +0.71% | 0.99x | 4.5 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78798 | 69.805 | 71.202 | +2.44% | +0.04% | 0.84x | 1.8 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TRX/USD | 0.265795 | 63.710 | 58.566 | +0.75% | +0.04% | 1.49x | 2.7 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1458.1 | 61.629 | 67.137 | +1.92% | +0.26% | 0.32x | 2.5 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XBT/USD | 46710.3 | 60.346 | 57.883 | +0.70% | +0.38% | 1.05x | 4.0 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AKE/USD | 0.00050938 | 57.205 | 59.198 | +6.04% | +0.23% | 0.69x | 30.3 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | DCR/USD | 9.51 | 54.214 | 38.786 | +1.20% | +0.19% | 2.45x | 1.1 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | STRONG 72/100 | HIGH 67/100 | Watch | WATCH |
| 10 | ADA/USD | 0.129629 | 53.773 | 56.388 | +0.57% | -0.15% | 0.81x | 5.3 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | BCH/USD | 184.72 | 47.876 | 52.988 | +2.40% | +0.32% | 0.33x | 7.6 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SHIB/USD | 3.278e-06 | 41.034 | 38.859 | +1.33% | +0.09% | 1.17x | 6.1 | 2026-12-07T13:34:26.093703+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.544 | 317.05 | +0.60% | 0.23x |
| 2 | PEPE/USD | 78.956 | 3.636e-06 | -0.03% | 1.96x |
| 3 | XRP/USD | 71.202 | 0.78798 | +0.04% | 0.84x |
| 4 | XLM/USD | 68.457 | 0.12301 | +0.71% | 0.99x |
| 5 | ETH/USD | 67.137 | 1458.1 | +0.26% | 0.32x |
| 6 | AKE/USD | 59.198 | 0.00050938 | +0.23% | 0.69x |
| 7 | TRX/USD | 58.566 | 0.265795 | +0.04% | 1.49x |
| 8 | XBT/USD | 57.883 | 46710.3 | +0.38% | 1.05x |
| 9 | ADA/USD | 56.388 | 0.129629 | -0.15% | 0.81x |
| 10 | BCH/USD | 52.988 | 184.72 | +0.32% | 0.33x |
| 11 | SHIB/USD | 38.859 | 3.278e-06 | +0.09% | 1.17x |
| 12 | DCR/USD | 38.786 | 9.51 | +0.19% | 2.45x |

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

- Persisted scans: 3394; predictions: 31652; observations: 2058616.
- Matured sampled outcomes across 1/6/24/48h: 90023; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 615 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47831127645 · **Generation:** 3394 · **Legacy run:** 47831127645
**Main quote time:** 2026-12-07T13:34:34.491629+00:00 · **Legacy report time:** 2026-12-07T13:35:11.501630+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 317.05 | 90.89 | +0.60% | 0.23x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | PEPE/USD | 3.636e-06 | 88.41 | -0.03% | 1.96x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 3 | XLM/USD ⭐ | 0.12301 | 71.86 | +0.71% | 0.99x | STRONG 76/100 | HIGH 62/100 | Watch |
| 4 | XRP/USD ⭐ | 0.78798 | 69.81 | +0.04% | 0.84x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 5 | TRX/USD ⭐ | 0.265795 | 63.71 | +0.04% | 1.49x | STRONG 77/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1458.1 | 61.63 | +0.26% | 0.32x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 7 | XBT/USD ⭐ | 46710.3 | 60.35 | +0.38% | 1.05x | STRONG 75/100 | HIGH 62/100 | Watch |
| 8 | AKE/USD | 0.00050938 | 57.20 | +0.23% | 0.69x | MODERATE 49/100 | EXTREME 87/100 | Do nothing |
| 9 | DCR/USD | 9.51 | 54.21 | +0.19% | 2.45x | STRONG 72/100 | HIGH 67/100 | Watch |
| 10 | ADA/USD | 0.129629 | 53.77 | -0.15% | 0.81x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 11 | BCH/USD | 184.72 | 47.88 | +0.32% | 0.33x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 12 | SHIB/USD | 3.278e-06 | 41.03 | +0.09% | 1.17x | MODERATE 46/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.78814 | 79.85 | +0.10% | 1.07x | 45615 | STRONG 75/100 | HIGH 62/100 | Watch |
| 2 | XLM/USD ⭐ | 0.123001 | 70.49 | +0.39% | 1.29x | 9520 | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | A/USD | 0.05583 | 65.95 | +1.66% | 2.11x | 957 | STRONG 73/100 | VERY_HIGH 79/100 | Watch |
| 4 | XBT/USD ⭐ | 46714.7 | 62.39 | +0.24% | 1.30x | 175616 | STRONG 76/100 | HIGH 55/100 | Watch |
| 5 | TRX/USD ⭐ | 0.265808 | 55.08 | +0.08% | 1.37x | 5191 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XLM/USD, XRP/USD, TRX/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
