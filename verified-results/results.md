# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T21:59:11.394520+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47211688419
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** b246cc9ac215521d9f901aacb767c42e166268f0 (atomic ledger/results publication)
**Ledger generation:** 2914 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05133 | 104.142 | 97.110 | +7.66% | +0.23% | 1.59x | 3.9 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.4797 | 96.405 | 97.844 | +10.77% | +0.81% | 0.45x | 4.3 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PEARL/USD | 1.5551 | 86.717 | 88.305 | +6.26% | +0.42% | 0.63x | 9.7 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | XAUT/USD | 3714.6 | 78.853 | 63.866 | +2.27% | -0.00% | 24.95x | 0.3 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | INJ/USD | 6.299 | 78.803 | 84.572 | +4.57% | -0.19% | 0.52x | 4.8 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | HYPE/USD | 65.32 | 75.741 | 66.557 | +1.76% | -0.17% | 2.00x | 1.5 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PAXG/USD | 3715.18 | 63.717 | 70.219 | +2.36% | -0.05% | 0.38x | 2.7 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | TRIA/USD | 0.00268 | 63.303 | 61.016 | +11.39% | +0.75% | 0.85x | 29.8 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | TRUMP/USD | 0.8169 | 62.411 | 64.711 | +5.32% | +0.34% | 0.60x | 28.2 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | OP/USD | 0.07315 | 52.593 | 43.148 | +2.06% | +0.07% | 1.91x | 10.9 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 11 | HBAR/USD | 0.05063 | 52.516 | 57.132 | +1.30% | -0.10% | 0.59x | 4.0 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | JUP/USD | 0.23309 | 49.191 | 46.940 | +2.27% | +0.22% | 1.12x | 8.2 | 2026-12-03T21:59:04.618972+00:00 | Not calibrated | MODERATE 60/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.844 | 3.4797 | +0.81% | 0.45x |
| 2 | NIGHT/USD | 97.110 | 0.05133 | +0.23% | 1.59x |
| 3 | PEARL/USD | 88.305 | 1.5551 | +0.42% | 0.63x |
| 4 | INJ/USD | 84.572 | 6.299 | -0.19% | 0.52x |
| 5 | PAXG/USD | 70.219 | 3715.18 | -0.05% | 0.38x |
| 6 | HYPE/USD | 66.557 | 65.32 | -0.17% | 2.00x |
| 7 | TRUMP/USD | 64.711 | 0.8169 | +0.34% | 0.60x |
| 8 | XAUT/USD | 63.866 | 3714.6 | -0.00% | 24.95x |
| 9 | TRIA/USD | 61.016 | 0.00268 | +0.75% | 0.85x |
| 10 | HBAR/USD | 57.132 | 0.05063 | -0.10% | 0.59x |
| 11 | JUP/USD | 46.940 | 0.23309 | +0.22% | 1.12x |
| 12 | OP/USD | 43.148 | 0.07315 | +0.07% | 1.91x |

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

- Persisted scans: 2914; predictions: 26649; observations: 1767587.
- Matured sampled outcomes across 1/6/24/48h: 73502; gap abstentions: 28455. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47211688419 · **Generation:** 2914 · **Legacy run:** 47211688419
**Main quote time:** 2026-12-03T21:59:11.394520+00:00 · **Legacy report time:** 2026-12-03T22:00:13.746993+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05133 | 104.14 | +0.23% | 1.59x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD | 3.4797 | 96.40 | +0.81% | 0.45x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | PEARL/USD | 1.5551 | 86.72 | +0.42% | 0.63x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | XAUT/USD ⭐ | 3714.6 | 78.85 | -0.00% | 24.95x | STRONG 79/100 | HIGH 61/100 | Watch |
| 5 | INJ/USD | 6.299 | 78.80 | -0.19% | 0.52x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | HYPE/USD | 65.32 | 75.74 | -0.17% | 2.00x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 7 | PAXG/USD | 3715.18 | 63.72 | -0.05% | 0.38x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | TRIA/USD | 0.00268 | 63.30 | +0.75% | 0.85x | MODERATE 52/100 | EXTREME 86/100 | Do nothing |
| 9 | TRUMP/USD | 0.8169 | 62.41 | +0.34% | 0.60x | MODERATE 51/100 | VERY_HIGH 82/100 | Watch |
| 10 | OP/USD | 0.07315 | 52.59 | +0.07% | 1.91x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 11 | HBAR/USD | 0.05063 | 52.52 | -0.10% | 0.59x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | JUP/USD | 0.23309 | 49.19 | +0.22% | 1.12x | MODERATE 60/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05143 | 86.76 | +0.14% | 1.47x | 22194 | STRONG 83/100 | HIGH 61/100 | Watch |
| 2 | XAUT/USD ⭐ | 3714.7 | 82.48 | +0.15% | 42.53x | 6498 | STRONG 96/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
