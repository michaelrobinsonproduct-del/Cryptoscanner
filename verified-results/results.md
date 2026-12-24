# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T13:40:18.846381+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51595820135
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1e029bf83e95ecd4399aa21b84a4bdc50590e52e (atomic ledger/results publication)
**Ledger generation:** 5277 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 34.248 | 106.469 | 90.540 | +5.70% | +0.42% | 2.38x | 8.8 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 756.6 | 102.555 | 96.752 | +6.30% | -0.32% | 1.74x | 4.8 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PUMP/USD | 0.002971 | 95.916 | 84.094 | +6.41% | -0.64% | 3.39x | 10.1 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 4 | ENA/USD | 0.1327 | 83.600 | 81.151 | +5.32% | +0.00% | 1.24x | 15.1 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | MODERATE 62/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79248 | 76.449 | 70.517 | +2.35% | +0.38% | 1.40x | 1.9 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XBT/USD | 48594.3 | 76.123 | 78.664 | +3.38% | +0.35% | 0.57x | 0.0 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 60.66 | 76.122 | 71.924 | +2.54% | +0.40% | 1.22x | 1.6 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5798 | 73.398 | 57.880 | +1.17% | +0.10% | 5.70x | 1.7 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 9 | STRK/USD | 0.06069 | 73.194 | 73.124 | +10.27% | +1.47% | 0.27x | 24.8 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | ETH/USD | 1568.88 | 71.778 | 74.621 | +2.91% | +0.28% | 0.58x | 1.5 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.03654 | 61.344 | 51.365 | +0.27% | -0.30% | 2.15x | 2.7 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 12 | HYPE/USD | 69.26 | 58.147 | 65.888 | +1.66% | -0.06% | 0.25x | 1.4 | 2026-12-24T13:40:11.515721+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 96.752 | 756.6 | -0.32% | 1.74x |
| 2 | VVV/USD | 90.540 | 34.248 | +0.42% | 2.38x |
| 3 | PUMP/USD | 84.094 | 0.002971 | -0.64% | 3.39x |
| 4 | ENA/USD | 81.151 | 0.1327 | +0.00% | 1.24x |
| 5 | XBT/USD | 78.664 | 48594.3 | +0.35% | 0.57x |
| 6 | ETH/USD | 74.621 | 1568.88 | +0.28% | 0.58x |
| 7 | STRK/USD | 73.124 | 0.06069 | +1.47% | 0.27x |
| 8 | SOL/USD | 71.924 | 60.66 | +0.40% | 1.22x |
| 9 | XRP/USD | 70.517 | 0.79248 | +0.38% | 1.40x |
| 10 | HYPE/USD | 65.888 | 69.26 | -0.06% | 0.25x |
| 11 | SUI/USD | 57.880 | 0.5798 | +0.10% | 5.70x |
| 12 | NIGHT/USD | 51.365 | 0.03654 | -0.30% | 2.15x |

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

- Persisted scans: 5277; predictions: 51066; observations: 3186844.
- Matured sampled outcomes across 1/6/24/48h: 151050; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1114 (sampled only; not a success-rate estimate).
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

**Writer:** 51595820135 · **Generation:** 5277 · **Legacy run:** 51595820135
**Main quote time:** 2026-12-24T13:40:18.846381+00:00 · **Legacy report time:** 2026-12-24T13:41:09.391156+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 34.248 | 106.47 | +0.42% | 2.38x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 756.6 | 102.55 | -0.32% | 1.74x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | PUMP/USD | 0.002971 | 95.92 | -0.64% | 3.39x | STRONG 73/100 | HIGH 67/100 | Watch |
| 4 | ENA/USD | 0.1327 | 83.60 | +0.00% | 1.24x | MODERATE 62/100 | HIGH 68/100 | Watch |
| 5 | XRP/USD ⭐ | 0.79248 | 76.45 | +0.38% | 1.40x | STRONG 93/100 | HIGH 55/100 | Watch |
| 6 | XBT/USD | 48594.3 | 76.12 | +0.35% | 0.57x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD ⭐ | 60.66 | 76.12 | +0.40% | 1.22x | STRONG 83/100 | HIGH 62/100 | Watch |
| 8 | SUI/USD | 0.5798 | 73.40 | +0.10% | 5.70x | STRONG 82/100 | HIGH 55/100 | Watch |
| 9 | STRK/USD | 0.06069 | 73.19 | +1.47% | 0.27x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 10 | ETH/USD | 1568.88 | 71.78 | +0.28% | 0.58x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 11 | NIGHT/USD | 0.03654 | 61.34 | -0.30% | 2.15x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 12 | HYPE/USD | 69.26 | 58.15 | -0.06% | 0.25x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 34.153 | 91.79 | +0.42% | 2.38x | 10723 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HBAR/USD | 0.04732 | 85.60 | +0.19% | 3.16x | 3661 | STRONG 88/100 | HIGH 60/100 | Watch |
| 3 | XRP/USD ⭐ | 0.79252 | 80.26 | +0.38% | 1.40x | 22323 | STRONG 95/100 | HIGH 55/100 | Watch |
| 4 | SOL/USD ⭐ | 60.61 | 76.89 | +0.40% | 1.22x | 30202 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** VVV/USD, XRP/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
