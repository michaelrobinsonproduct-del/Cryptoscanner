# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T21:35:57.792780+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52842974745
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 9341ee9de1e5f18d54d2ec64dd08d6d406fe886f (atomic ledger/results publication)
**Ledger generation:** 5985 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.8937 | 120.514 | 95.607 | +8.43% | +1.98% | 7.27x | 8.8 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 955.65 | 118.203 | 98.065 | +10.50% | +1.03% | 3.62x | 3.9 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LIGHTER/USD | 2.382 | 104.421 | 83.017 | +8.32% | +1.28% | 3.19x | 8.4 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | CC/USD | 0.09546 | 103.339 | 97.905 | +6.56% | +0.62% | 1.23x | 4.2 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ENA/USD | 0.124 | 100.335 | 78.339 | +6.16% | +1.40% | 2.69x | 8.1 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | DASH/USD | 32.665 | 95.247 | 94.960 | +11.85% | +0.37% | 0.84x | 10.1 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.5179 | 91.339 | 96.826 | +10.46% | -0.28% | 0.59x | 6.3 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 48974.5 | 88.820 | 68.839 | +1.98% | +1.13% | 2.43x | 0.1 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | STRONG 99/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | NIGHT/USD | 0.04231 | 78.457 | 77.188 | +3.68% | +0.50% | 0.88x | 7.1 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 10 | LINK/USD | 7.44228 | 77.048 | 58.149 | +0.53% | +0.78% | 3.41x | 0.8 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | ETH/USD | 1572.37 | 74.009 | 69.674 | +2.36% | +0.80% | 1.04x | 3.6 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.842e-06 | 69.924 | 51.643 | +1.96% | +0.66% | 2.64x | 2.6 | 2026-12-30T21:35:48.809810+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.065 | 955.65 | +1.03% | 3.62x |
| 2 | CC/USD | 97.905 | 0.09546 | +0.62% | 1.23x |
| 3 | NEAR/USD | 96.826 | 2.5179 | -0.28% | 0.59x |
| 4 | UNI/USD | 95.607 | 4.8937 | +1.98% | 7.27x |
| 5 | DASH/USD | 94.960 | 32.665 | +0.37% | 0.84x |
| 6 | LIGHTER/USD | 83.017 | 2.382 | +1.28% | 3.19x |
| 7 | ENA/USD | 78.339 | 0.124 | +1.40% | 2.69x |
| 8 | NIGHT/USD | 77.188 | 0.04231 | +0.50% | 0.88x |
| 9 | ETH/USD | 69.674 | 1572.37 | +0.80% | 1.04x |
| 10 | XBT/USD | 68.839 | 48974.5 | +1.13% | 2.43x |
| 11 | LINK/USD | 58.149 | 7.44228 | +0.78% | 3.41x |
| 12 | PEPE/USD | 51.643 | 3.842e-06 | +0.66% | 2.64x |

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

- Persisted scans: 5985; predictions: 57846; observations: 3614446.
- Matured sampled outcomes across 1/6/24/48h: 176775; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1179 (sampled only; not a success-rate estimate).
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

**Writer:** 52842974745 · **Generation:** 5985 · **Legacy run:** 52842974745
**Main quote time:** 2026-12-30T21:35:57.792780+00:00 · **Legacy report time:** 2026-12-30T21:36:40.775592+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.8937 | 120.51 | +1.98% | 7.27x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 955.65 | 118.20 | +1.03% | 3.62x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LIGHTER/USD ⭐ | 2.382 | 104.42 | +1.28% | 3.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | CC/USD ⭐ | 0.09546 | 103.34 | +0.62% | 1.23x | STRONG 95/100 | HIGH 62/100 | Watch |
| 5 | ENA/USD ⭐ | 0.124 | 100.34 | +1.40% | 2.69x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | DASH/USD | 32.665 | 95.25 | +0.37% | 0.84x | STRONG 73/100 | HIGH 68/100 | Watch |
| 7 | NEAR/USD | 2.5179 | 91.34 | -0.28% | 0.59x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD ⭐ | 48974.5 | 88.82 | +1.13% | 2.43x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 9 | NIGHT/USD | 0.04231 | 78.46 | +0.50% | 0.88x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 10 | LINK/USD | 7.44228 | 77.05 | +0.78% | 3.41x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 11 | ETH/USD ⭐ | 1572.37 | 74.01 | +0.80% | 1.04x | STRONG 82/100 | HIGH 62/100 | Watch |
| 12 | PEPE/USD | 3.842e-06 | 69.92 | +0.66% | 2.64x | STRONG 90/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 957.7 | 100.00 | +1.03% | 3.62x | 46536 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | UNI/USD ⭐ | 4.9036 | 98.94 | +1.98% | 7.27x | 8117 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | CC/USD ⭐ | 0.09568 | 90.26 | +0.62% | 1.23x | 16533 | STRONG 90/100 | HIGH 62/100 | Watch |
| 4 | LIGHTER/USD ⭐ | 2.383 | 89.18 | +1.28% | 3.19x | 5636 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ENA/USD ⭐ | 0.1238 | 86.51 | +1.40% | 2.69x | 4263 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 48945.9 | 84.15 | +1.13% | 2.43x | 125407 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD ⭐ | 1572.06 | 76.82 | +0.80% | 1.04x | 39842 | STRONG 83/100 | HIGH 62/100 | Watch |

**Same-run overlap:** UNI/USD, ZEC/USD, LIGHTER/USD, CC/USD, ENA/USD, XBT/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
