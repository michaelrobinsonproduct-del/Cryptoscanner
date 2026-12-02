# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T06:23:14.556082+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46823753386
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** b9a3dda72b4b9a999bf85ef8605a13396cbda3e2 (atomic ledger/results publication)
**Ledger generation:** 2693 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CT/USD | 0.1439 | 76.349 | 62.043 | +6.99% | -0.14% | 6.31x | 27.8 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 85/100 | Do nothing | WATCH |
| 2 | XMR/USD | 398.99 | 73.890 | 73.008 | +2.79% | -0.05% | 1.11x | 3.0 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 3 | XBT/USD | 59862.9 | 66.952 | 57.651 | +0.38% | +0.07% | 1.90x | 0.0 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0593812 | 66.809 | 60.026 | +1.19% | +0.11% | 1.62x | 0.0 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEAQ/USD | 0.02423 | 61.663 | 52.126 | +3.64% | +1.98% | 0.97x | 8.2 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | QNT/USD | 146.22 | 61.111 | 47.033 | +1.97% | -0.18% | 5.06x | 6.2 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | MODERATE 61/100 | HIGH 66/100 | Watch | WATCH |
| 7 | WLFI/USD | 0.01441 | 58.665 | 42.657 | +1.26% | +0.84% | 2.18x | 7.0 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LTC/USD | 43.05 | 54.828 | 52.368 | +0.54% | -0.12% | 1.30x | 2.3 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1668.38 | 53.741 | 57.805 | +0.41% | +0.05% | 0.57x | 0.1 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRX/USD | 0.290142 | 51.867 | 46.845 | +0.65% | +0.07% | 1.47x | 0.7 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 11 | BNB/USD | 567.67 | 46.332 | 38.508 | +0.37% | +0.16% | 1.70x | 1.9 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | MODERATE 58/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SPACE/USD | 0.006218 | 37.295 | 38.096 | +1.63% | +0.70% | 0.57x | 9.7 | 2026-12-02T06:23:06.070262+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 73.008 | 398.99 | -0.05% | 1.11x |
| 2 | CT/USD | 62.043 | 0.1439 | -0.14% | 6.31x |
| 3 | XDG/USD | 60.026 | 0.0593812 | +0.11% | 1.62x |
| 4 | ETH/USD | 57.805 | 1668.38 | +0.05% | 0.57x |
| 5 | XBT/USD | 57.651 | 59862.9 | +0.07% | 1.90x |
| 6 | LTC/USD | 52.368 | 43.05 | -0.12% | 1.30x |
| 7 | PEAQ/USD | 52.126 | 0.02423 | +1.98% | 0.97x |
| 8 | QNT/USD | 47.033 | 146.22 | -0.18% | 5.06x |
| 9 | TRX/USD | 46.845 | 0.290142 | +0.07% | 1.47x |
| 10 | WLFI/USD | 42.657 | 0.01441 | +0.84% | 2.18x |
| 11 | BNB/USD | 38.508 | 567.67 | +0.16% | 1.70x |
| 12 | SPACE/USD | 38.096 | 0.006218 | +0.70% | 0.57x |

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

- Persisted scans: 2693; predictions: 24418; observations: 1632759.
- Matured sampled outcomes across 1/6/24/48h: 66269; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 284 (sampled only; not a success-rate estimate).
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

**Writer:** 46823753386 · **Generation:** 2693 · **Legacy run:** 46823753386
**Main quote time:** 2026-12-02T06:23:14.556082+00:00 · **Legacy report time:** 2026-12-02T06:24:24.366682+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CT/USD | 0.1439 | 76.35 | -0.14% | 6.31x | MODERATE 58/100 | EXTREME 85/100 | Do nothing |
| 2 | XMR/USD | 398.99 | 73.89 | -0.05% | 1.11x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 3 | XBT/USD ⭐ | 59862.9 | 66.95 | +0.07% | 1.90x | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | XDG/USD ⭐ | 0.0593812 | 66.81 | +0.11% | 1.62x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | PEAQ/USD | 0.02423 | 61.66 | +1.98% | 0.97x | MODERATE 61/100 | VERY_HIGH 74/100 | Watch |
| 6 | QNT/USD | 146.22 | 61.11 | -0.18% | 5.06x | MODERATE 61/100 | HIGH 66/100 | Watch |
| 7 | WLFI/USD | 0.01441 | 58.67 | +0.84% | 2.18x | STRONG 84/100 | HIGH 55/100 | Watch |
| 8 | LTC/USD | 43.05 | 54.83 | -0.12% | 1.30x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1668.38 | 53.74 | +0.05% | 0.57x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRX/USD ⭐ | 0.290142 | 51.87 | +0.07% | 1.47x | STRONG 71/100 | HIGH 55/100 | Watch |
| 11 | BNB/USD | 567.67 | 46.33 | +0.16% | 1.70x | MODERATE 58/100 | HIGH 55/100 | Watch |
| 12 | SPACE/USD | 0.006218 | 37.30 | +0.70% | 0.57x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0593827 | 66.11 | +0.11% | 1.62x | 6392 | STRONG 78/100 | HIGH 55/100 | Watch |
| 2 | XBT/USD ⭐ | 59842.6 | 59.91 | +0.07% | 1.90x | 151139 | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | TRX/USD ⭐ | 0.29008 | 54.12 | +0.07% | 1.47x | 5090 | STRONG 72/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, XDG/USD, TRX/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
