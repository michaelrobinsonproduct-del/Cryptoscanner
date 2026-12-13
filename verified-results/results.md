# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T02:06:04.984958+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49053969456
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a013ced461f32e07155695e1889535182aac4c08 (atomic ledger/results publication)
**Ledger generation:** 3959 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 59.67 | 75.413 | 58.648 | +0.64% | +0.35% | 2.98x | 1.7 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 353.2 | 74.765 | 65.695 | +2.52% | +0.84% | 1.49x | 13.9 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | UNI/USD | 3.8667 | 68.729 | 50.410 | +2.12% | +0.66% | 22.29x | 2.8 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.4856 | 66.655 | 50.545 | +0.50% | +0.22% | 4.74x | 5.2 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 57.34 | 62.829 | 56.321 | +0.44% | +0.02% | 1.64x | 3.5 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 6 | LINK/USD | 7.19688 | 60.568 | 51.690 | +0.98% | +0.15% | 1.81x | 1.7 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1465.02 | 60.093 | 58.573 | +0.52% | +0.06% | 1.12x | 0.1 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XDG/USD | 0.0479433 | 58.837 | 42.806 | +0.81% | +0.22% | 2.49x | 0.2 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XRP/USD | 0.77969 | 58.611 | 57.197 | +0.32% | -0.20% | 1.24x | 0.1 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 47826 | 57.475 | 58.273 | +0.47% | +0.11% | 0.87x | 0.0 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5812 | 57.044 | 40.924 | +0.48% | +0.22% | 8.29x | 1.7 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ZEC/USD | 721.71 | 56.430 | 61.321 | +1.08% | +0.02% | 0.50x | 2.5 | 2026-12-13T02:05:56.076553+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 65.695 | 353.2 | +0.84% | 1.49x |
| 2 | ZEC/USD | 61.321 | 721.71 | +0.02% | 0.50x |
| 3 | HYPE/USD | 58.648 | 59.67 | +0.35% | 2.98x |
| 4 | ETH/USD | 58.573 | 1465.02 | +0.06% | 1.12x |
| 5 | XBT/USD | 58.273 | 47826 | +0.11% | 0.87x |
| 6 | XRP/USD | 57.197 | 0.77969 | -0.20% | 1.24x |
| 7 | SOL/USD | 56.321 | 57.34 | +0.02% | 1.64x |
| 8 | LINK/USD | 51.690 | 7.19688 | +0.15% | 1.81x |
| 9 | NEAR/USD | 50.545 | 2.4856 | +0.22% | 4.74x |
| 10 | UNI/USD | 50.410 | 3.8667 | +0.66% | 22.29x |
| 11 | XDG/USD | 42.806 | 0.0479433 | +0.22% | 2.49x |
| 12 | SUI/USD | 40.924 | 0.5812 | +0.22% | 8.29x |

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

- Persisted scans: 3959; predictions: 37736; observations: 2395674.
- Matured sampled outcomes across 1/6/24/48h: 110058; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 888 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49053969456 · **Generation:** 3959 · **Legacy run:** 49053969456
**Main quote time:** 2026-12-13T02:06:04.984958+00:00 · **Legacy report time:** 2026-12-13T02:07:00.526060+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 59.67 | 75.41 | +0.35% | 2.98x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 353.2 | 74.76 | +0.84% | 1.49x | STRONG 87/100 | HIGH 61/100 | Watch |
| 3 | UNI/USD ⭐ | 3.8667 | 68.73 | +0.66% | 22.29x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 2.4856 | 66.65 | +0.22% | 4.74x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 57.34 | 62.83 | +0.02% | 1.64x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 6 | LINK/USD ⭐ | 7.19688 | 60.57 | +0.15% | 1.81x | STRONG 75/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD ⭐ | 1465.02 | 60.09 | +0.06% | 1.12x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 8 | XDG/USD | 0.0479433 | 58.84 | +0.22% | 2.49x | STRONG 84/100 | HIGH 55/100 | Watch |
| 9 | XRP/USD | 0.77969 | 58.61 | -0.20% | 1.24x | WEAK 39/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 47826 | 57.47 | +0.11% | 0.87x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 11 | SUI/USD | 0.5812 | 57.04 | +0.22% | 8.29x | STRONG 84/100 | HIGH 55/100 | Watch |
| 12 | ZEC/USD | 721.71 | 56.43 | +0.02% | 0.50x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 3.8667 | 72.47 | +0.66% | 22.29x | 5653 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 353.23 | 71.80 | +0.84% | 1.49x | 8846 | STRONG 86/100 | HIGH 61/100 | Watch |
| 3 | HYPE/USD ⭐ | 59.61 | 64.09 | +0.35% | 2.98x | 6549 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1465.05 | 58.74 | +0.06% | 1.12x | 25047 | MODERATE 64/100 | HIGH 62/100 | Watch |
| 5 | LINK/USD ⭐ | 7.18807 | 55.27 | +0.15% | 1.81x | 4766 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** HYPE/USD, XMR/USD, UNI/USD, LINK/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
