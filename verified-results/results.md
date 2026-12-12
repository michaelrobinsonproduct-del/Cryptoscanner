# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T07:06:19.340985+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48944506691
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** aceb877417e9f4f586713bdbfb4dc156273a2bcb (atomic ledger/results publication)
**Ledger generation:** 3876 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 745.22 | 88.924 | 81.136 | +3.94% | +0.05% | 1.75x | 3.0 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 2 | AVAX/USD | 5.91 | 79.038 | 65.978 | +4.05% | -0.39% | 2.56x | 5.1 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LINK/USD | 7.26872 | 71.307 | 57.251 | +0.57% | -0.19% | 6.92x | 3.4 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XLM/USD | 0.124835 | 69.990 | 57.403 | +1.19% | +0.08% | 2.22x | 3.6 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 5 | ETH/USD | 1460.76 | 69.862 | 60.744 | +0.83% | -0.05% | 1.94x | 0.1 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1004 | 69.533 | 65.880 | +4.26% | +0.10% | 1.32x | 19.9 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PONS/USD | 0.131 | 67.671 | 72.595 | +9.62% | +0.23% | 0.39x | 7.6 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77835 | 65.550 | 58.788 | +0.55% | -0.05% | 1.70x | 0.1 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 47546.1 | 64.991 | 64.138 | +1.31% | +0.09% | 1.04x | 0.0 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 57.84 | 64.055 | 59.991 | +0.96% | -0.02% | 1.42x | 3.5 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ADA/USD | 0.125699 | 62.035 | 47.261 | +0.48% | -0.05% | 6.09x | 5.0 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0477009 | 58.854 | 53.784 | +0.89% | -0.25% | 1.63x | 0.0 | 2026-12-12T07:06:11.995103+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 81.136 | 745.22 | +0.05% | 1.75x |
| 2 | PONS/USD | 72.595 | 0.131 | +0.23% | 0.39x |
| 3 | AVAX/USD | 65.978 | 5.91 | -0.39% | 2.56x |
| 4 | ENA/USD | 65.880 | 0.1004 | +0.10% | 1.32x |
| 5 | XBT/USD | 64.138 | 47546.1 | +0.09% | 1.04x |
| 6 | ETH/USD | 60.744 | 1460.76 | -0.05% | 1.94x |
| 7 | SOL/USD | 59.991 | 57.84 | -0.02% | 1.42x |
| 8 | XRP/USD | 58.788 | 0.77835 | -0.05% | 1.70x |
| 9 | XLM/USD | 57.403 | 0.124835 | +0.08% | 2.22x |
| 10 | LINK/USD | 57.251 | 7.26872 | -0.19% | 6.92x |
| 11 | XDG/USD | 53.784 | 0.0477009 | -0.25% | 1.63x |
| 12 | ADA/USD | 47.261 | 0.125699 | -0.05% | 6.09x |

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

- Persisted scans: 3876; predictions: 36749; observations: 2345761.
- Matured sampled outcomes across 1/6/24/48h: 106211; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 787 (sampled only; not a success-rate estimate).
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

**Writer:** 48944506691 · **Generation:** 3876 · **Legacy run:** 48944506691
**Main quote time:** 2026-12-12T07:06:19.340985+00:00 · **Legacy report time:** 2026-12-12T07:07:01.890218+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 745.22 | 88.92 | +0.05% | 1.75x | STRONG 89/100 | HIGH 55/100 | Watch |
| 2 | AVAX/USD | 5.91 | 79.04 | -0.39% | 2.56x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | LINK/USD | 7.26872 | 71.31 | -0.19% | 6.92x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 4 | XLM/USD | 0.124835 | 69.99 | +0.08% | 2.22x | STRONG 80/100 | HIGH 55/100 | Watch |
| 5 | ETH/USD | 1460.76 | 69.86 | -0.05% | 1.94x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1004 | 69.53 | +0.10% | 1.32x | STRONG 75/100 | HIGH 61/100 | Watch |
| 7 | PONS/USD | 0.131 | 67.67 | +0.23% | 0.39x | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |
| 8 | XRP/USD | 0.77835 | 65.55 | -0.05% | 1.70x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD ⭐ | 47546.1 | 64.99 | +0.09% | 1.04x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 57.84 | 64.05 | -0.02% | 1.42x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 11 | ADA/USD | 0.125699 | 62.03 | -0.05% | 6.09x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 12 | XDG/USD | 0.0477009 | 58.85 | -0.25% | 1.63x | MODERATE 49/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 745.67 | 97.80 | +0.05% | 1.75x | 25640 | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1005 | 81.20 | +0.10% | 1.32x | 4040 | STRONG 86/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 47541.6 | 67.96 | +0.09% | 1.04x | 154887 | MODERATE 69/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ZEC/USD, ENA/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
