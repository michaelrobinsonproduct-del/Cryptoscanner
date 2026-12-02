# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T01:22:39.790482+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46786295297
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 7e2b2422e47f7238cd4502608bba90ba7215acbf (atomic ledger/results publication)
**Ledger generation:** 2663 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | DRV/USD | 0.42999 | 67.333 | 49.759 | +3.03% | +0.51% | 2.73x | 22.8 | 2026-12-02T01:22:35.102201+00:00 | Not calibrated | STRONG 79/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.8709 | 54.104 | 34.703 | +1.15% | +0.88% | 3.27x | 17.7 | 2026-12-02T01:22:35.102201+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 3 | WLFI/USD | 0.01463 | 49.976 | 43.321 | +2.81% | -1.67% | 6.45x | 27.4 | 2026-12-02T01:22:35.102201+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 4 | TRUMP/USD | 0.8319 | 48.262 | 58.447 | +1.01% | -1.92% | 0.94x | 7.2 | 2026-12-02T01:22:35.102201+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.0513 | 33.107 | 37.532 | +1.02% | +0.16% | 0.48x | 9.8 | 2026-12-02T01:22:35.102201+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | BILL/USD | 0.004305 | 30.124 | 27.241 | +0.96% | +0.00% | 1.29x | 21.0 | 2026-12-02T01:22:35.102201+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 7 | AKE/USD | 0.00094525 | 26.569 | 27.058 | +1.49% | -0.13% | 1.01x | 36.7 | 2026-12-02T01:22:35.102201+00:00 | Not calibrated | WEAK 8/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 58.447 | 0.8319 | -1.92% | 0.94x |
| 2 | DRV/USD | 49.759 | 0.42999 | +0.51% | 2.73x |
| 3 | WLFI/USD | 43.321 | 0.01463 | -1.67% | 6.45x |
| 4 | SKY/USD | 37.532 | 0.0513 | +0.16% | 0.48x |
| 5 | PIEVERSE/USD | 34.703 | 2.8709 | +0.88% | 3.27x |
| 6 | BILL/USD | 27.241 | 0.004305 | +0.00% | 1.29x |
| 7 | AKE/USD | 27.058 | 0.00094525 | -0.13% | 1.01x |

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

- Persisted scans: 2663; predictions: 24118; observations: 1614429.
- Matured sampled outcomes across 1/6/24/48h: 64983; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 261 (sampled only; not a success-rate estimate).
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

**Writer:** 46786295297 · **Generation:** 2663 · **Legacy run:** 46786295297
**Main quote time:** 2026-12-02T01:22:39.790482+00:00 · **Legacy report time:** 2026-12-02T01:23:34.251187+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.42999 | 67.33 | +0.51% | 2.73x | STRONG 89/100 | HIGH 67/100 | Consider small entry |
| 2 | PIEVERSE/USD | 2.8709 | 54.10 | +0.88% | 3.27x | STRONG 77/100 | HIGH 66/100 | Watch |
| 3 | WLFI/USD | 0.01463 | 49.98 | -1.67% | 6.45x | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing |
| 4 | TRUMP/USD | 0.8319 | 48.26 | -1.92% | 0.94x | WEAK 29/100 | VERY_HIGH 72/100 | Do nothing |
| 5 | SKY/USD | 0.0513 | 33.11 | +0.16% | 0.48x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 6 | BILL/USD | 0.004305 | 30.12 | +0.00% | 1.29x | WEAK 30/100 | VERY_HIGH 79/100 | Do nothing |
| 7 | AKE/USD | 0.00094525 | 26.57 | -0.13% | 1.01x | WEAK 8/100 | EXTREME 85/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DRV/USD ⭐ | 0.43059 | 74.52 | +0.51% | 2.73x | 4126 | STRONG 92/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** DRV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
