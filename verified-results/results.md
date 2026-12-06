# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T12:46:24.960946+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47650970231
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 61ac58b3f994e2d3934b3e6992ce3a25a261f818 (atomic ledger/results publication)
**Ledger generation:** 3245 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.048788 | 127.755 | 98.218 | +9.66% | +2.91% | 5.63x | 3.6 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 47002.8 | 126.845 | 97.157 | +9.24% | +2.94% | 5.66x | 5.7 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SOL/USD | 61.67 | 125.035 | 98.378 | +9.05% | +2.33% | 5.56x | 3.2 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1445.56 | 123.624 | 97.683 | +8.86% | +2.19% | 5.68x | 4.6 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ENA/USD | 0.0947 | 123.243 | 92.499 | +7.25% | +3.15% | 4.70x | 10.6 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 6 | UNI/USD | 4.0684 | 122.297 | 93.718 | +8.64% | +2.72% | 3.41x | 12.6 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 7 | INJ/USD | 5.405 | 119.685 | 94.439 | +10.78% | +2.57% | 2.24x | 11.1 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 8 | SUI/USD | 0.5959 | 118.884 | 95.190 | +6.22% | +1.74% | 8.71x | 6.7 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | TAO/USD | 156.6451 | 118.368 | 94.052 | +8.69% | +1.86% | 7.45x | 11.9 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 10 | XRP/USD | 0.77588 | 117.694 | 90.753 | +5.26% | +2.39% | 5.78x | 2.2 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | AVAX/USD | 5.686 | 116.206 | 91.444 | +6.34% | +1.95% | 8.80x | 8.8 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | LTC/USD | 33.98 | 114.882 | 89.834 | +5.40% | +2.01% | 3.46x | 5.9 | 2026-12-06T12:46:16.025606+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 98.378 | 61.67 | +2.33% | 5.56x |
| 2 | XDG/USD | 98.218 | 0.048788 | +2.91% | 5.63x |
| 3 | ETH/USD | 97.683 | 1445.56 | +2.19% | 5.68x |
| 4 | XBT/USD | 97.157 | 47002.8 | +2.94% | 5.66x |
| 5 | SUI/USD | 95.190 | 0.5959 | +1.74% | 8.71x |
| 6 | INJ/USD | 94.439 | 5.405 | +2.57% | 2.24x |
| 7 | TAO/USD | 94.052 | 156.6451 | +1.86% | 7.45x |
| 8 | UNI/USD | 93.718 | 4.0684 | +2.72% | 3.41x |
| 9 | ENA/USD | 92.499 | 0.0947 | +3.15% | 4.70x |
| 10 | AVAX/USD | 91.444 | 5.686 | +1.95% | 8.80x |
| 11 | XRP/USD | 90.753 | 0.77588 | +2.39% | 5.78x |
| 12 | LTC/USD | 89.834 | 33.98 | +2.01% | 3.46x |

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

- Persisted scans: 3245; predictions: 29901; observations: 1968061.
- Matured sampled outcomes across 1/6/24/48h: 83891; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 526 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47650970231 · **Generation:** 3245 · **Legacy run:** 47650970231
**Main quote time:** 2026-12-06T12:46:24.960946+00:00 · **Legacy report time:** 2026-12-06T12:46:52.309040+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.048788 | 127.75 | +2.91% | 5.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47002.8 | 126.85 | +2.94% | 5.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SOL/USD ⭐ | 61.67 | 125.03 | +2.33% | 5.56x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1445.56 | 123.62 | +2.19% | 5.68x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ENA/USD | 0.0947 | 123.24 | +3.15% | 4.70x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 6 | UNI/USD ⭐ | 4.0684 | 122.30 | +2.72% | 3.41x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 7 | INJ/USD | 5.405 | 119.69 | +2.57% | 2.24x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 8 | SUI/USD ⭐ | 0.5959 | 118.88 | +1.74% | 8.71x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | TAO/USD | 156.6451 | 118.37 | +1.86% | 7.45x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 10 | XRP/USD ⭐ | 0.77588 | 117.69 | +2.39% | 5.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | AVAX/USD | 5.686 | 116.21 | +1.95% | 8.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 12 | LTC/USD ⭐ | 33.98 | 114.88 | +2.01% | 3.46x | STRONG 100/100 | HIGH 55/100 | Consider small entry |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1443.76 | 100.00 | +2.19% | 5.68x | 87664 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | LINK/USD | 7.60892 | 100.00 | +1.97% | 42.35x | 16946 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 33.91 | 100.00 | +2.01% | 3.46x | 21060 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD | 0.04551 | 100.00 | +1.09% | 4.70x | 36355 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 61.53 | 100.00 | +2.33% | 5.56x | 71296 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | SUI/USD ⭐ | 0.5939 | 100.00 | +1.74% | 8.71x | 20680 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | UNI/USD ⭐ | 4.0499 | 100.00 | +2.72% | 3.41x | 18384 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XBT/USD ⭐ | 46944.5 | 100.00 | +2.94% | 5.66x | 265511 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | XDG/USD ⭐ | 0.0486411 | 100.00 | +2.91% | 5.63x | 22506 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | XRP/USD ⭐ | 0.77526 | 100.00 | +2.39% | 5.78x | 65502 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 11 | DOT/USD | 0.5338 | 99.29 | +2.06% | 6.16x | 16897 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 12 | ADA/USD | 0.127517 | 98.72 | +1.91% | 11.53x | 17130 | STRONG 99/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** XDG/USD, XBT/USD, SOL/USD, ETH/USD, UNI/USD, SUI/USD, XRP/USD, LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
