# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T08:03:19.578989+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46837262903
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** e81c7b466fca0f4846469584559bcc2382d06b20 (atomic ledger/results publication)
**Ledger generation:** 2703 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 73.56 | 81.678 | 65.437 | +1.59% | +0.25% | 3.31x | 1.4 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00941 | 76.882 | 75.390 | +9.16% | +1.07% | 0.61x | 21.3 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | HYPE/USD | 67.89 | 71.486 | 54.548 | +0.25% | +0.39% | 4.85x | 4.4 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | ETH/USD | 1693.21 | 71.147 | 65.016 | +1.90% | +0.37% | 1.43x | 6.6 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 5 | XBT/USD | 60606.7 | 70.908 | 66.382 | +1.63% | +0.30% | 1.30x | 0.0 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | QNT/USD | 151.26 | 70.129 | 73.414 | +5.48% | -0.19% | 0.77x | 6.0 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XRP/USD | 0.95588 | 69.459 | 60.590 | +1.00% | -0.06% | 1.92x | 2.8 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LINK/USD | 9.0229 | 69.379 | 59.746 | +1.32% | +0.26% | 1.83x | 8.7 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0601909 | 62.765 | 67.598 | +2.57% | -0.15% | 0.59x | 6.8 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6803 | 61.398 | 65.639 | +1.95% | +0.19% | 0.48x | 4.4 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | BNB/USD | 573.5 | 54.979 | 45.158 | +1.40% | +0.16% | 1.90x | 3.3 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XLM/USD | 0.124391 | 50.379 | 54.203 | +0.81% | -0.10% | 0.67x | 5.2 | 2026-12-02T08:03:13.308330+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 75.390 | 0.00941 | +1.07% | 0.61x |
| 2 | QNT/USD | 73.414 | 151.26 | -0.19% | 0.77x |
| 3 | XDG/USD | 67.598 | 0.0601909 | -0.15% | 0.59x |
| 4 | XBT/USD | 66.382 | 60606.7 | +0.30% | 1.30x |
| 5 | SUI/USD | 65.639 | 0.6803 | +0.19% | 0.48x |
| 6 | SOL/USD | 65.437 | 73.56 | +0.25% | 3.31x |
| 7 | ETH/USD | 65.016 | 1693.21 | +0.37% | 1.43x |
| 8 | XRP/USD | 60.590 | 0.95588 | -0.06% | 1.92x |
| 9 | LINK/USD | 59.746 | 9.0229 | +0.26% | 1.83x |
| 10 | HYPE/USD | 54.548 | 67.89 | +0.39% | 4.85x |
| 11 | XLM/USD | 54.203 | 0.124391 | -0.10% | 0.67x |
| 12 | BNB/USD | 45.158 | 573.5 | +0.16% | 1.90x |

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

- Persisted scans: 2703; predictions: 24533; observations: 1638869.
- Matured sampled outcomes across 1/6/24/48h: 66696; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 290 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46837262903 · **Generation:** 2703 · **Legacy run:** 46837262903
**Main quote time:** 2026-12-02T08:03:19.578989+00:00 · **Legacy report time:** 2026-12-02T08:04:32.543233+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 73.56 | 81.68 | +0.25% | 3.31x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.00941 | 76.88 | +1.07% | 0.61x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 3 | HYPE/USD | 67.89 | 71.49 | +0.39% | 4.85x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1693.21 | 71.15 | +0.37% | 1.43x | STRONG 91/100 | HIGH 55/100 | Watch |
| 5 | XBT/USD ⭐ | 60606.7 | 70.91 | +0.30% | 1.30x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | QNT/USD | 151.26 | 70.13 | -0.19% | 0.77x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | XRP/USD | 0.95588 | 69.46 | -0.06% | 1.92x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | LINK/USD | 9.0229 | 69.38 | +0.26% | 1.83x | STRONG 80/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD | 0.0601909 | 62.77 | -0.15% | 0.59x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 10 | SUI/USD | 0.6803 | 61.40 | +0.19% | 0.48x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 11 | BNB/USD | 573.5 | 54.98 | +0.16% | 1.90x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 12 | XLM/USD | 0.124391 | 50.38 | -0.10% | 0.67x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1688.88 | 74.37 | +0.37% | 1.43x | 46701 | STRONG 92/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 73.34 | 73.43 | +0.25% | 3.31x | 45260 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XBT/USD ⭐ | 60440.9 | 70.27 | +0.30% | 1.30x | 152044 | STRONG 90/100 | HIGH 55/100 | Watch |
| 4 | PEAQ/USD | 0.02425 | 70.24 | +0.17% | 1.65x | 3016 | MODERATE 65/100 | VERY_HIGH 73/100 | Watch |
| 5 | SPACE/USD | 0.006326 | 69.08 | +0.79% | 1.75x | 4975 | STRONG 80/100 | HIGH 67/100 | Watch |

**Same-run overlap:** SOL/USD, ETH/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
