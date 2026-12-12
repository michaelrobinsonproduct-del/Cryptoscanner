# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T10:37:04.070678+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48963417041
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ad83860843d2fc97eac12d27a3e5c854eb50565d (atomic ledger/results publication)
**Ledger generation:** 3891 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 745.05 | 93.888 | 79.761 | +3.92% | +0.17% | 2.33x | 5.4 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.08787 | 85.423 | 71.173 | +7.37% | +0.16% | 2.35x | 19.3 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Watch | WATCH |
| 3 | AVAX/USD | 5.822 | 71.526 | 56.354 | +2.50% | +0.03% | 3.05x | 3.4 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 47623.7 | 66.758 | 65.296 | +1.47% | +0.02% | 1.14x | 0.0 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.78876 | 65.931 | 58.402 | +2.70% | +0.26% | 1.62x | 9.6 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SOL/USD | 57.93 | 62.024 | 61.957 | +1.12% | +0.05% | 0.98x | 1.7 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XRP/USD | 0.77985 | 60.988 | 60.016 | +0.74% | +0.10% | 1.05x | 0.4 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ETH/USD | 1461.19 | 55.367 | 60.952 | +0.86% | +0.06% | 0.41x | 0.1 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ENA/USD | 0.0997 | 53.331 | 59.546 | +3.53% | +0.40% | 0.18x | 20.2 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | LTC/USD | 38.82 | 49.978 | 56.609 | +0.41% | -0.15% | 0.41x | 2.6 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | TRX/USD | 0.270329 | 49.340 | 46.944 | +1.00% | +0.01% | 1.23x | 1.7 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5824 | 47.715 | 53.881 | +0.90% | +0.10% | 0.33x | 1.7 | 2026-12-12T10:36:55.727648+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 79.761 | 745.05 | +0.17% | 2.33x |
| 2 | TRUST/USD | 71.173 | 0.08787 | +0.16% | 2.35x |
| 3 | XBT/USD | 65.296 | 47623.7 | +0.02% | 1.14x |
| 4 | SOL/USD | 61.957 | 57.93 | +0.05% | 0.98x |
| 5 | ETH/USD | 60.952 | 1461.19 | +0.06% | 0.41x |
| 6 | XRP/USD | 60.016 | 0.77985 | +0.10% | 1.05x |
| 7 | ENA/USD | 59.546 | 0.0997 | +0.40% | 0.18x |
| 8 | DGAI/USD | 58.402 | 0.78876 | +0.26% | 1.62x |
| 9 | LTC/USD | 56.609 | 38.82 | -0.15% | 0.41x |
| 10 | AVAX/USD | 56.354 | 5.822 | +0.03% | 3.05x |
| 11 | SUI/USD | 53.881 | 0.5824 | +0.10% | 0.33x |
| 12 | TRX/USD | 46.944 | 0.270329 | +0.01% | 1.23x |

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

- Persisted scans: 3891; predictions: 36929; observations: 2354776.
- Matured sampled outcomes across 1/6/24/48h: 106871; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 807 (sampled only; not a success-rate estimate).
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

**Writer:** 48963417041 · **Generation:** 3891 · **Legacy run:** 48963417041
**Main quote time:** 2026-12-12T10:37:04.070678+00:00 · **Legacy report time:** 2026-12-12T10:37:44.313173+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 745.05 | 93.89 | +0.17% | 2.33x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TRUST/USD ⭐ | 0.08787 | 85.42 | +0.16% | 2.35x | STRONG 93/100 | HIGH 66/100 | Watch |
| 3 | AVAX/USD | 5.822 | 71.53 | +0.03% | 3.05x | STRONG 81/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 47623.7 | 66.76 | +0.02% | 1.14x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 5 | DGAI/USD ⭐ | 0.78876 | 65.93 | +0.26% | 1.62x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 6 | SOL/USD | 57.93 | 62.02 | +0.05% | 0.98x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 7 | XRP/USD ⭐ | 0.77985 | 60.99 | +0.10% | 1.05x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 8 | ETH/USD | 1461.19 | 55.37 | +0.06% | 0.41x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | ENA/USD | 0.0997 | 53.33 | +0.40% | 0.18x | MODERATE 47/100 | VERY_HIGH 82/100 | Watch |
| 10 | LTC/USD | 38.82 | 49.98 | -0.15% | 0.41x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | TRX/USD | 0.270329 | 49.34 | +0.01% | 1.23x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.5824 | 47.71 | +0.10% | 0.33x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 745.75 | 97.77 | +0.17% | 2.33x | 22952 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TRUST/USD ⭐ | 0.08785 | 79.37 | +0.16% | 2.35x | 4775 | STRONG 85/100 | VERY_HIGH 72/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.78965 | 67.67 | +0.26% | 1.62x | 37153 | STRONG 74/100 | HIGH 67/100 | Watch |
| 4 | XRP/USD ⭐ | 0.77991 | 60.75 | +0.10% | 1.05x | 24222 | MODERATE 65/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, TRUST/USD, DGAI/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
