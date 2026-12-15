# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T10:58:44.678451+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49523563452
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e533feabb00586a822299d422df2df2991a42539 (atomic ledger/results publication)
**Ledger generation:** 4234 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03587 | 85.484 | 76.800 | +4.24% | +0.56% | 1.59x | 8.4 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.07273 | 70.844 | 64.751 | +3.97% | +0.11% | 1.55x | 1.4 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09537 | 69.222 | 76.908 | +4.80% | -0.49% | 0.48x | 11.6 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | MON/USD | 0.00789 | 69.175 | 73.503 | +8.53% | -0.50% | 0.82x | 25.3 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | QNT/USD | 113.65 | 60.764 | 58.757 | +2.21% | -0.24% | 1.32x | 3.5 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SAPIEN/USD | 0.04172 | 55.312 | 63.529 | +8.59% | -2.36% | 1.36x | 26.5 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | TAO/USD | 146.2714 | 53.901 | 60.379 | +1.34% | -0.53% | 0.62x | 8.0 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ADA/USD | 0.11999 | 48.988 | 56.482 | +1.94% | +0.01% | 0.25x | 6.8 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | UNI/USD | 3.8032 | 48.829 | 42.840 | +0.27% | -0.11% | 1.65x | 4.7 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 10 | VVV/USD | 21.871 | 48.229 | 51.017 | +1.63% | +0.32% | 0.56x | 8.7 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XAUT/USD | 3684.8 | 33.504 | 42.959 | +1.04% | +0.07% | 0.02x | 0.3 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | PAXG/USD | 3681.06 | 33.024 | 41.422 | +1.05% | +0.02% | 0.15x | 0.8 | 2026-12-15T10:58:37.700689+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 76.908 | 0.09537 | -0.49% | 0.48x |
| 2 | NIGHT/USD | 76.800 | 0.03587 | +0.56% | 1.59x |
| 3 | MON/USD | 73.503 | 0.00789 | -0.50% | 0.82x |
| 4 | CC/USD | 64.751 | 0.07273 | +0.11% | 1.55x |
| 5 | SAPIEN/USD | 63.529 | 0.04172 | -2.36% | 1.36x |
| 6 | TAO/USD | 60.379 | 146.2714 | -0.53% | 0.62x |
| 7 | QNT/USD | 58.757 | 113.65 | -0.24% | 1.32x |
| 8 | ADA/USD | 56.482 | 0.11999 | +0.01% | 0.25x |
| 9 | VVV/USD | 51.017 | 21.871 | +0.32% | 0.56x |
| 10 | XAUT/USD | 42.959 | 3684.8 | +0.07% | 0.02x |
| 11 | UNI/USD | 42.840 | 3.8032 | -0.11% | 1.65x |
| 12 | PAXG/USD | 41.422 | 3681.06 | +0.02% | 0.15x |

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

- Persisted scans: 4234; predictions: 40720; observations: 2561162.
- Matured sampled outcomes across 1/6/24/48h: 121541; gap abstentions: 36947. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49523563452 · **Generation:** 4234 · **Legacy run:** 49523563452
**Main quote time:** 2026-12-15T10:58:44.678451+00:00 · **Legacy report time:** 2026-12-15T10:59:13.064404+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03587 | 85.48 | +0.56% | 1.59x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.07273 | 70.84 | +0.11% | 1.55x | STRONG 80/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD | 0.09537 | 69.22 | -0.49% | 0.48x | WEAK 35/100 | VERY_HIGH 82/100 | Watch |
| 4 | MON/USD | 0.00789 | 69.17 | -0.50% | 0.82x | WEAK 30/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | QNT/USD | 113.65 | 60.76 | -0.24% | 1.32x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 6 | SAPIEN/USD | 0.04172 | 55.31 | -2.36% | 1.36x | WEAK 38/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | TAO/USD | 146.2714 | 53.90 | -0.53% | 0.62x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ADA/USD | 0.11999 | 48.99 | +0.01% | 0.25x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 9 | UNI/USD | 3.8032 | 48.83 | -0.11% | 1.65x | WEAK 44/100 | HIGH 61/100 | Watch |
| 10 | VVV/USD | 21.871 | 48.23 | +0.32% | 0.56x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | XAUT/USD | 3684.8 | 33.50 | +0.07% | 0.02x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 12 | PAXG/USD | 3681.06 | 33.02 | +0.02% | 0.15x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03586 | 96.22 | +0.56% | 1.59x | 22181 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.07273 | 86.31 | +0.11% | 1.55x | 5761 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
