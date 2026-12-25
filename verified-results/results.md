# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T03:40:36.507846+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51717930699
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0f19e7509155313f0c28b9718522f0f47a3647be (atomic ledger/results publication)
**Ledger generation:** 5339 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 817.47 | 73.752 | 59.994 | +1.15% | +0.66% | 2.05x | 6.1 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | BAT/USD | 0.06693 | 69.983 | 67.624 | +6.87% | -1.01% | 1.74x | 19.4 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1334 | 65.844 | 61.407 | +1.99% | +0.45% | 1.22x | 15.0 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03759 | 64.149 | 71.815 | +3.53% | +0.27% | 0.10x | 2.7 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | KAS/USD | 0.02501 | 62.685 | 47.485 | +2.29% | +0.04% | 3.20x | 4.0 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 6 | XMR/USD | 390.16 | 61.878 | 63.242 | +1.56% | +0.20% | 0.76x | 5.4 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 7 | CC/USD | 0.08426 | 56.596 | 49.955 | +2.13% | +0.39% | 1.47x | 1.2 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 8 | XBT/USD | 49339.4 | 50.622 | 57.216 | +0.32% | -0.05% | 0.36x | 0.0 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1564.32 | 49.998 | 56.722 | +0.25% | -0.04% | 0.35x | 0.1 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | NEAR/USD | 2.252 | 47.778 | 55.722 | +0.33% | -0.33% | 0.37x | 3.1 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BNB/USD | 464.56 | 37.020 | 36.722 | +0.25% | -0.11% | 1.09x | 1.9 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | DGAI/USD | 0.65989 | 31.420 | 28.612 | +0.25% | +0.32% | 1.12x | 30.5 | 2026-12-25T03:40:28.491813+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 71.815 | 0.03759 | +0.27% | 0.10x |
| 2 | BAT/USD | 67.624 | 0.06693 | -1.01% | 1.74x |
| 3 | XMR/USD | 63.242 | 390.16 | +0.20% | 0.76x |
| 4 | ENA/USD | 61.407 | 0.1334 | +0.45% | 1.22x |
| 5 | ZEC/USD | 59.994 | 817.47 | +0.66% | 2.05x |
| 6 | XBT/USD | 57.216 | 49339.4 | -0.05% | 0.36x |
| 7 | ETH/USD | 56.722 | 1564.32 | -0.04% | 0.35x |
| 8 | NEAR/USD | 55.722 | 2.252 | -0.33% | 0.37x |
| 9 | CC/USD | 49.955 | 0.08426 | +0.39% | 1.47x |
| 10 | KAS/USD | 47.485 | 0.02501 | +0.04% | 3.20x |
| 11 | BNB/USD | 36.722 | 464.56 | -0.11% | 1.09x |
| 12 | DGAI/USD | 28.612 | 0.65989 | +0.32% | 1.12x |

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

- Persisted scans: 5339; predictions: 51773; observations: 3224227.
- Matured sampled outcomes across 1/6/24/48h: 153882; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51717930699 · **Generation:** 5339 · **Legacy run:** 51717930699
**Main quote time:** 2026-12-25T03:40:36.507846+00:00 · **Legacy report time:** 2026-12-25T03:41:00.852810+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 817.47 | 73.75 | +0.66% | 2.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BAT/USD | 0.06693 | 69.98 | -1.01% | 1.74x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 3 | ENA/USD ⭐ | 0.1334 | 65.84 | +0.45% | 1.22x | STRONG 73/100 | HIGH 68/100 | Watch |
| 4 | NIGHT/USD | 0.03759 | 64.15 | +0.27% | 0.10x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 5 | KAS/USD | 0.02501 | 62.69 | +0.04% | 3.20x | STRONG 76/100 | HIGH 60/100 | Watch |
| 6 | XMR/USD | 390.16 | 61.88 | +0.20% | 0.76x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 7 | CC/USD ⭐ | 0.08426 | 56.60 | +0.39% | 1.47x | STRONG 83/100 | HIGH 60/100 | Watch |
| 8 | XBT/USD | 49339.4 | 50.62 | -0.05% | 0.36x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ETH/USD | 1564.32 | 50.00 | -0.04% | 0.35x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | NEAR/USD | 2.252 | 47.78 | -0.33% | 0.37x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BNB/USD | 464.56 | 37.02 | -0.11% | 1.09x | WEAK 29/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | DGAI/USD | 0.65989 | 31.42 | +0.32% | 1.12x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08425 | 66.50 | +0.39% | 1.47x | 6563 | STRONG 88/100 | HIGH 60/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1335 | 64.00 | +0.45% | 1.22x | 7197 | STRONG 72/100 | HIGH 68/100 | Watch |
| 3 | ZEC/USD ⭐ | 820.85 | 61.99 | +0.66% | 2.05x | 52728 | STRONG 91/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, ENA/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
