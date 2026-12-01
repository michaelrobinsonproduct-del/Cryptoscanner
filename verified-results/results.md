# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T17:52:51.716114+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46707638673
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** b53faa8860715c849bee61a2389f0ea03b9700d5 (atomic ledger/results publication)
**Ledger generation:** 2618 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2942 | 80.277 | 87.534 | +4.99% | +0.01% | 0.27x | 4.9 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.00293 | 79.227 | 81.605 | +4.53% | +0.48% | 0.52x | 10.2 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1085 | 71.103 | 72.651 | +4.53% | +0.18% | 0.75x | 18.5 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 4 | XLM/USD | 0.126516 | 70.846 | 66.917 | +1.94% | +0.32% | 1.23x | 0.7 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 5 | SKY/USD | 0.0529 | 70.650 | 76.525 | +6.16% | +0.38% | 0.22x | 5.7 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6821 | 68.563 | 67.761 | +1.93% | +0.26% | 0.95x | 1.5 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XBT/USD | 60586 | 68.112 | 67.313 | +1.76% | +0.07% | 1.04x | 0.0 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AKE/USD | 0.00096592 | 64.737 | 65.518 | +8.48% | +1.14% | 0.35x | 30.2 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | MODERATE 52/100 | EXTREME 87/100 | Do nothing | WATCH |
| 9 | ETH/USD | 1686.27 | 64.318 | 63.790 | +1.37% | +0.14% | 0.98x | 1.6 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |
| 10 | HYPE/USD | 69.07 | 62.967 | 65.604 | +1.62% | +0.76% | 0.36x | 1.4 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XRP/USD | 0.95434 | 60.812 | 63.991 | +1.32% | +0.15% | 0.61x | 0.5 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | VVV/USD | 25.026 | 58.058 | 66.389 | +2.67% | -0.04% | 0.19x | 9.2 | 2026-12-01T17:52:45.122240+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 87.534 | 3.2942 | +0.01% | 0.27x |
| 2 | PUMP/USD | 81.605 | 0.00293 | +0.48% | 0.52x |
| 3 | SKY/USD | 76.525 | 0.0529 | +0.38% | 0.22x |
| 4 | ENA/USD | 72.651 | 0.1085 | +0.18% | 0.75x |
| 5 | SUI/USD | 67.761 | 0.6821 | +0.26% | 0.95x |
| 6 | XBT/USD | 67.313 | 60586 | +0.07% | 1.04x |
| 7 | XLM/USD | 66.917 | 0.126516 | +0.32% | 1.23x |
| 8 | VVV/USD | 66.389 | 25.026 | -0.04% | 0.19x |
| 9 | HYPE/USD | 65.604 | 69.07 | +0.76% | 0.36x |
| 10 | AKE/USD | 65.518 | 0.00096592 | +1.14% | 0.35x |
| 11 | XRP/USD | 63.991 | 0.95434 | +0.15% | 0.61x |
| 12 | ETH/USD | 63.790 | 1686.27 | +0.14% | 0.98x |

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

- Persisted scans: 2618; predictions: 23612; observations: 1586934.
- Matured sampled outcomes across 1/6/24/48h: 62975; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 210 (sampled only; not a success-rate estimate).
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

**Writer:** 46707638673 · **Generation:** 2618 · **Legacy run:** 46707638673
**Main quote time:** 2026-12-01T17:52:51.716114+00:00 · **Legacy report time:** 2026-12-01T17:54:03.285987+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.2942 | 80.28 | +0.01% | 0.27x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 2 | PUMP/USD | 0.00293 | 79.23 | +0.48% | 0.52x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 3 | ENA/USD | 0.1085 | 71.10 | +0.18% | 0.75x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 4 | XLM/USD ⭐ | 0.126516 | 70.85 | +0.32% | 1.23x | STRONG 80/100 | HIGH 62/100 | Watch |
| 5 | SKY/USD | 0.0529 | 70.65 | +0.38% | 0.22x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 6 | SUI/USD | 0.6821 | 68.56 | +0.26% | 0.95x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 7 | XBT/USD ⭐ | 60586 | 68.11 | +0.07% | 1.04x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 8 | AKE/USD | 0.00096592 | 64.74 | +1.14% | 0.35x | MODERATE 52/100 | EXTREME 87/100 | Do nothing |
| 9 | ETH/USD | 1686.27 | 64.32 | +0.14% | 0.98x | MODERATE 52/100 | HIGH 62/100 | Watch |
| 10 | HYPE/USD | 69.07 | 62.97 | +0.76% | 0.36x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 11 | XRP/USD | 0.95434 | 60.81 | +0.15% | 0.61x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 12 | VVV/USD | 25.026 | 58.06 | -0.04% | 0.19x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.126546 | 75.06 | +0.32% | 1.23x | 8518 | STRONG 83/100 | HIGH 62/100 | Watch |
| 2 | XBT/USD ⭐ | 60564.6 | 73.05 | +0.07% | 1.04x | 176464 | STRONG 72/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XLM/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
