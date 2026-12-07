# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T08:13:53.945814+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47777796315
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bc306ed879e3b65e6b6855febd3e0d021d9fa45f (atomic ledger/results publication)
**Ledger generation:** 3363 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48131.6 | 95.224 | 81.335 | +3.76% | +0.37% | 2.20x | 0.0 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.79475 | 92.874 | 77.874 | +3.32% | +0.00% | 3.02x | 0.8 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ETH/USD | 1497.6 | 90.591 | 87.699 | +4.68% | +0.42% | 1.08x | 0.1 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XMR/USD | 311.79 | 86.706 | 80.727 | +4.55% | +0.46% | 1.37x | 12.2 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.699e-06 | 86.384 | 87.487 | +5.41% | +0.93% | 0.43x | 10.8 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | VVV/USD | 24.735 | 85.777 | 77.877 | +5.41% | -1.42% | 2.89x | 17.4 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 7 | TAO/USD | 159.2128 | 81.464 | 68.478 | +2.61% | +0.43% | 2.09x | 9.5 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | AVAX/USD | 5.801 | 73.459 | 57.941 | +2.53% | +0.10% | 3.85x | 5.2 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TRX/USD | 0.265554 | 72.319 | 57.246 | +0.66% | +0.01% | 4.41x | 3.0 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PEARL/USD | 1.4329 | 72.024 | 53.848 | +3.16% | +0.64% | 3.30x | 4.9 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Consider small entry | WATCH |
| 11 | SOL/USD | 62.41 | 67.715 | 67.820 | +2.06% | +0.55% | 0.71x | 3.2 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0501791 | 65.851 | 69.896 | +2.41% | -0.02% | 0.60x | 4.0 | 2026-12-07T08:13:44.794684+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 87.699 | 1497.6 | +0.42% | 1.08x |
| 2 | PEPE/USD | 87.487 | 3.699e-06 | +0.93% | 0.43x |
| 3 | XBT/USD | 81.335 | 48131.6 | +0.37% | 2.20x |
| 4 | XMR/USD | 80.727 | 311.79 | +0.46% | 1.37x |
| 5 | VVV/USD | 77.877 | 24.735 | -1.42% | 2.89x |
| 6 | XRP/USD | 77.874 | 0.79475 | +0.00% | 3.02x |
| 7 | XDG/USD | 69.896 | 0.0501791 | -0.02% | 0.60x |
| 8 | TAO/USD | 68.478 | 159.2128 | +0.43% | 2.09x |
| 9 | SOL/USD | 67.820 | 62.41 | +0.55% | 0.71x |
| 10 | AVAX/USD | 57.941 | 5.801 | +0.10% | 3.85x |
| 11 | TRX/USD | 57.246 | 0.265554 | +0.01% | 4.41x |
| 12 | PEARL/USD | 53.848 | 1.4329 | +0.64% | 3.30x |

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

- Persisted scans: 3363; predictions: 31280; observations: 2039768.
- Matured sampled outcomes across 1/6/24/48h: 88565; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47777796315 · **Generation:** 3363 · **Legacy run:** 47777796315
**Main quote time:** 2026-12-07T08:13:53.945814+00:00 · **Legacy report time:** 2026-12-07T08:14:28.595286+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48131.6 | 95.22 | +0.37% | 2.20x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD | 0.79475 | 92.87 | +0.00% | 3.02x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | ETH/USD ⭐ | 1497.6 | 90.59 | +0.42% | 1.08x | STRONG 90/100 | HIGH 62/100 | Watch |
| 4 | XMR/USD ⭐ | 311.79 | 86.71 | +0.46% | 1.37x | STRONG 93/100 | HIGH 61/100 | Watch |
| 5 | PEPE/USD | 3.699e-06 | 86.38 | +0.93% | 0.43x | MODERATE 68/100 | VERY_HIGH 76/100 | Watch |
| 6 | VVV/USD | 24.735 | 85.78 | -1.42% | 2.89x | MODERATE 68/100 | VERY_HIGH 71/100 | Do nothing |
| 7 | TAO/USD | 159.2128 | 81.46 | +0.43% | 2.09x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 8 | AVAX/USD | 5.801 | 73.46 | +0.10% | 3.85x | STRONG 82/100 | HIGH 55/100 | Watch |
| 9 | TRX/USD | 0.265554 | 72.32 | +0.01% | 4.41x | STRONG 81/100 | HIGH 55/100 | Watch |
| 10 | PEARL/USD | 1.4329 | 72.02 | +0.64% | 3.30x | STRONG 91/100 | HIGH 60/100 | Consider small entry |
| 11 | SOL/USD | 62.41 | 67.72 | +0.55% | 0.71x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0501791 | 65.85 | -0.02% | 0.60x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1496.32 | 100.00 | +0.42% | 1.08x | 55634 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD ⭐ | 48096.2 | 100.00 | +0.37% | 2.20x | 191873 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 311.45 | 87.86 | +0.46% | 1.37x | 13753 | STRONG 94/100 | HIGH 61/100 | Watch |
| 4 | ATOM/USD | 1.0865 | 73.72 | +0.10% | 1.58x | 3688 | MODERATE 62/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** XBT/USD, ETH/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
