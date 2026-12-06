# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T15:26:41.580530+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47666733573
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2f51800ff87a2c620824bd5f8359688351637f53 (atomic ledger/results publication)
**Ledger generation:** 3262 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0494772 | 122.244 | 99.272 | +11.21% | +1.82% | 2.39x | 1.5 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XBT/USD | 46424.9 | 109.170 | 99.925 | +7.90% | +0.46% | 1.69x | 0.2 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | SUI/USD | 0.5992 | 106.019 | 98.331 | +6.81% | +0.72% | 1.41x | 3.3 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78 | 103.732 | 93.581 | +5.82% | +0.95% | 1.54x | 4.4 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | ADA/USD | 0.130112 | 103.202 | 95.346 | +6.60% | +1.40% | 1.09x | 9.3 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 6 | INJ/USD | 5.45 | 103.174 | 99.082 | +11.70% | +0.61% | 1.10x | 1.8 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TAO/USD | 156.0704 | 102.713 | 97.097 | +8.29% | +1.02% | 1.05x | 5.8 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SOL/USD | 61.76 | 98.449 | 99.190 | +9.21% | +0.82% | 0.52x | 1.6 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1434.77 | 96.230 | 99.268 | +8.05% | +0.31% | 0.54x | 1.5 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HYPE/USD | 62 | 93.286 | 93.168 | +5.57% | -0.35% | 1.19x | 1.6 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 11 | UNI/USD | 4.0425 | 91.555 | 96.535 | +7.95% | +0.58% | 0.21x | 6.9 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 455.34 | 90.971 | 88.508 | +7.20% | +0.37% | 1.06x | 4.8 | 2026-12-06T15:26:35.232653+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.925 | 46424.9 | +0.46% | 1.69x |
| 2 | XDG/USD | 99.272 | 0.0494772 | +1.82% | 2.39x |
| 3 | ETH/USD | 99.268 | 1434.77 | +0.31% | 0.54x |
| 4 | SOL/USD | 99.190 | 61.76 | +0.82% | 0.52x |
| 5 | INJ/USD | 99.082 | 5.45 | +0.61% | 1.10x |
| 6 | SUI/USD | 98.331 | 0.5992 | +0.72% | 1.41x |
| 7 | TAO/USD | 97.097 | 156.0704 | +1.02% | 1.05x |
| 8 | UNI/USD | 96.535 | 4.0425 | +0.58% | 0.21x |
| 9 | ADA/USD | 95.346 | 0.130112 | +1.40% | 1.09x |
| 10 | XRP/USD | 93.581 | 0.78 | +0.95% | 1.54x |
| 11 | HYPE/USD | 93.168 | 62 | -0.35% | 1.19x |
| 12 | BNB/USD | 88.508 | 455.34 | +0.37% | 1.06x |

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

- Persisted scans: 3262; predictions: 30105; observations: 1978380.
- Matured sampled outcomes across 1/6/24/48h: 84533; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 548 (sampled only; not a success-rate estimate).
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

**Writer:** 47666733573 · **Generation:** 3262 · **Legacy run:** 47666733573
**Main quote time:** 2026-12-06T15:26:41.580530+00:00 · **Legacy report time:** 2026-12-06T15:27:11.692476+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0494772 | 122.24 | +1.82% | 2.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 46424.9 | 109.17 | +0.46% | 1.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.5992 | 106.02 | +0.72% | 1.41x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD ⭐ | 0.78 | 103.73 | +0.95% | 1.54x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.130112 | 103.20 | +1.40% | 1.09x | STRONG 95/100 | HIGH 62/100 | Watch |
| 6 | INJ/USD ⭐ | 5.45 | 103.17 | +0.61% | 1.10x | STRONG 95/100 | HIGH 62/100 | Watch |
| 7 | TAO/USD ⭐ | 156.0704 | 102.71 | +1.02% | 1.05x | STRONG 95/100 | HIGH 62/100 | Watch |
| 8 | SOL/USD | 61.76 | 98.45 | +0.82% | 0.52x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD | 1434.77 | 96.23 | +0.31% | 0.54x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 10 | HYPE/USD | 62 | 93.29 | -0.35% | 1.19x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 11 | UNI/USD | 4.0425 | 91.56 | +0.58% | 0.21x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 455.34 | 90.97 | +0.37% | 1.06x | STRONG 80/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.0463 | 99.57 | +1.34% | 8.24x | 33017 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.78278 | 98.88 | +0.95% | 1.54x | 57435 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0498403 | 98.24 | +1.82% | 2.39x | 20114 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | INJ/USD ⭐ | 5.449 | 94.91 | +0.61% | 1.10x | 20574 | STRONG 92/100 | HIGH 62/100 | Watch |
| 5 | LTC/USD | 33.8 | 92.32 | +1.14% | 1.18x | 19943 | STRONG 81/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD ⭐ | 0.6008 | 90.50 | +0.72% | 1.41x | 17129 | STRONG 100/100 | HIGH 55/100 | Watch |
| 7 | XBT/USD ⭐ | 46611.2 | 90.00 | +0.46% | 1.69x | 239283 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | ADA/USD ⭐ | 0.130419 | 89.54 | +1.40% | 1.09x | 15378 | STRONG 90/100 | HIGH 62/100 | Watch |
| 9 | TAO/USD ⭐ | 156.6305 | 88.28 | +1.02% | 1.05x | 14719 | STRONG 89/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XDG/USD, XBT/USD, SUI/USD, XRP/USD, ADA/USD, INJ/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
