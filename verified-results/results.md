# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T10:29:26.932988+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48280799948
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 097068a88a640bf6d3973946b11348af0c2b7121 (atomic ledger/results publication)
**Ledger generation:** 3532 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 48670.9 | 92.126 | 73.903 | +2.91% | +0.64% | 4.31x | 3.0 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 355.84 | 87.199 | 73.044 | +2.60% | +0.66% | 2.08x | 0.3 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.80166 | 85.113 | 66.113 | +1.67% | +0.80% | 6.61x | 1.1 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | USELESS/USD | 0.08618 | 84.763 | 71.337 | +8.79% | +1.34% | 1.67x | 19.8 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 60.64 | 84.171 | 64.611 | +1.61% | +0.91% | 6.94x | 3.3 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | STRONG 97/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LTC/USD | 35.43 | 81.807 | 63.406 | +1.40% | +0.68% | 2.64x | 2.8 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | HYPE/USD | 60.81 | 81.745 | 70.939 | +2.51% | +0.56% | 1.80x | 3.3 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ETH/USD | 1445.93 | 76.633 | 61.907 | +1.23% | +0.81% | 2.07x | 3.4 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | TAO/USD | 150 | 65.375 | 46.922 | +0.41% | +0.69% | 2.69x | 9.9 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 10 | APE/USD | 0.04228 | 62.358 | 60.223 | +4.99% | +0.16% | 1.13x | 14.2 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | CAP/USD | 0.085288 | 59.938 | 45.242 | +2.29% | -0.06% | 10.63x | 3.5 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0488991 | 55.699 | 51.860 | +0.77% | +0.93% | 0.92x | 4.7 | 2026-12-09T10:29:20.357724+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 73.903 | 48670.9 | +0.64% | 4.31x |
| 2 | XMR/USD | 73.044 | 355.84 | +0.66% | 2.08x |
| 3 | USELESS/USD | 71.337 | 0.08618 | +1.34% | 1.67x |
| 4 | HYPE/USD | 70.939 | 60.81 | +0.56% | 1.80x |
| 5 | XRP/USD | 66.113 | 0.80166 | +0.80% | 6.61x |
| 6 | SOL/USD | 64.611 | 60.64 | +0.91% | 6.94x |
| 7 | LTC/USD | 63.406 | 35.43 | +0.68% | 2.64x |
| 8 | ETH/USD | 61.907 | 1445.93 | +0.81% | 2.07x |
| 9 | APE/USD | 60.223 | 0.04228 | +0.16% | 1.13x |
| 10 | XDG/USD | 51.860 | 0.0488991 | +0.93% | 0.92x |
| 11 | TAO/USD | 46.922 | 150 | +0.69% | 2.69x |
| 12 | CAP/USD | 45.242 | 0.085288 | -0.06% | 10.63x |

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

- Persisted scans: 3532; predictions: 33112; observations: 2140751.
- Matured sampled outcomes across 1/6/24/48h: 93324; gap abstentions: 35857. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 632 (sampled only; not a success-rate estimate).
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

**Writer:** 48280799948 · **Generation:** 3532 · **Legacy run:** 48280799948
**Main quote time:** 2026-12-09T10:29:26.932988+00:00 · **Legacy report time:** 2026-12-09T10:30:01.258733+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48670.9 | 92.13 | +0.64% | 4.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 355.84 | 87.20 | +0.66% | 2.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.80166 | 85.11 | +0.80% | 6.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | USELESS/USD ⭐ | 0.08618 | 84.76 | +1.34% | 1.67x | STRONG 92/100 | HIGH 66/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 60.64 | 84.17 | +0.91% | 6.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | LTC/USD | 35.43 | 81.81 | +0.68% | 2.64x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 7 | HYPE/USD ⭐ | 60.81 | 81.74 | +0.56% | 1.80x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 8 | ETH/USD ⭐ | 1445.93 | 76.63 | +0.81% | 2.07x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | TAO/USD | 150 | 65.37 | +0.69% | 2.69x | STRONG 88/100 | HIGH 55/100 | Watch |
| 10 | APE/USD ⭐ | 0.04228 | 62.36 | +0.16% | 1.13x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 11 | CAP/USD ⭐ | 0.085288 | 59.94 | -0.06% | 10.63x | STRONG 70/100 | VERY_HIGH 73/100 | Watch |
| 12 | XDG/USD | 0.0488991 | 55.70 | +0.93% | 0.92x | MODERATE 58/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48677.1 | 96.99 | +0.64% | 4.31x | 137620 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD ⭐ | 60.8 | 83.53 | +0.56% | 1.80x | 12672 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.80167 | 82.18 | +0.80% | 6.61x | 28314 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | USELESS/USD ⭐ | 0.08618 | 79.54 | +1.34% | 1.67x | 2532 | STRONG 90/100 | HIGH 66/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 60.63 | 78.54 | +0.91% | 6.94x | 40805 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | CAP/USD ⭐ | 0.08568 | 75.07 | +0.51% | 11.94x | 3195 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 7 | ETH/USD ⭐ | 1446.82 | 74.05 | +0.81% | 2.07x | 46794 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 8 | XMR/USD ⭐ | 355.58 | 73.60 | +0.66% | 2.08x | 9056 | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 9 | APE/USD ⭐ | 0.04225 | 72.44 | +0.16% | 1.13x | 6167 | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 10 | ADA/USD | 0.128815 | 68.24 | +0.56% | 3.94x | 7357 | STRONG 89/100 | HIGH 55/100 | Watch |
| 11 | ONDO/USD | 0.23131 | 62.99 | +0.65% | 1.18x | 4671 | MODERATE 66/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XBT/USD, XMR/USD, XRP/USD, USELESS/USD, SOL/USD, HYPE/USD, ETH/USD, APE/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
