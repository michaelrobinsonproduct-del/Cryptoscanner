# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T17:03:22.991242+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46697830051
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 3f839b2c0283d6b2a25e92ac949ee60cdc2b8b38 (atomic ledger/results publication)
**Ledger generation:** 2613 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 611; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XTEN/USD | 0.1443 | 120.532 | 87.926 | +8.58% | +3.52% | 2.89x | 20.8 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | STRONG 95/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002902 | 90.762 | 76.278 | +3.53% | -0.10% | 2.62x | 6.9 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ENA/USD | 0.1081 | 77.972 | 74.430 | +4.14% | +0.00% | 1.35x | 9.3 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.251 | 77.600 | 78.477 | +3.62% | +0.37% | 0.72x | 3.7 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 68.69 | 72.555 | 61.687 | +1.06% | +0.32% | 1.93x | 1.5 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 60666.6 | 70.708 | 68.261 | +1.90% | +0.03% | 1.23x | 0.0 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 73.18 | 70.497 | 60.980 | +0.95% | -0.07% | 1.99x | 1.4 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 8 | VVV/USD | 24.96 | 68.684 | 66.836 | +2.40% | +0.49% | 0.94x | 4.0 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1685.81 | 68.642 | 64.367 | +1.34% | +0.12% | 1.37x | 0.1 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 10 | SKY/USD | 0.0527 | 68.315 | 71.694 | +5.76% | +0.38% | 0.47x | 9.5 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | XRP/USD | 0.95112 | 64.879 | 61.492 | +0.98% | -0.14% | 1.41x | 0.7 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 12 | XLM/USD | 0.125768 | 64.012 | 62.681 | +1.33% | -0.16% | 1.21x | 0.2 | 2026-12-01T17:03:14.585246+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XTEN/USD | 87.926 | 0.1443 | +3.52% | 2.89x |
| 2 | NEAR/USD | 78.477 | 3.251 | +0.37% | 0.72x |
| 3 | PUMP/USD | 76.278 | 0.002902 | -0.10% | 2.62x |
| 4 | ENA/USD | 74.430 | 0.1081 | +0.00% | 1.35x |
| 5 | SKY/USD | 71.694 | 0.0527 | +0.38% | 0.47x |
| 6 | XBT/USD | 68.261 | 60666.6 | +0.03% | 1.23x |
| 7 | VVV/USD | 66.836 | 24.96 | +0.49% | 0.94x |
| 8 | ETH/USD | 64.367 | 1685.81 | +0.12% | 1.37x |
| 9 | XLM/USD | 62.681 | 0.125768 | -0.16% | 1.21x |
| 10 | HYPE/USD | 61.687 | 68.69 | +0.32% | 1.93x |
| 11 | XRP/USD | 61.492 | 0.95112 | -0.14% | 1.41x |
| 12 | SOL/USD | 60.980 | 73.18 | -0.07% | 1.99x |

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

- Persisted scans: 2613; predictions: 23552; observations: 1583879.
- Matured sampled outcomes across 1/6/24/48h: 62735; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 205 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46697830051 · **Generation:** 2613 · **Legacy run:** 46697830051
**Main quote time:** 2026-12-01T17:03:22.991242+00:00 · **Legacy report time:** 2026-12-01T17:04:19.024844+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD ⭐ | 0.1443 | 120.53 | +3.52% | 2.89x | STRONG 100/100 | VERY_HIGH 77/100 | Watch |
| 2 | PUMP/USD | 0.002902 | 90.76 | -0.10% | 2.62x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | ENA/USD | 0.1081 | 77.97 | +0.00% | 1.35x | STRONG 74/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD | 3.251 | 77.60 | +0.37% | 0.72x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD | 68.69 | 72.56 | +0.32% | 1.93x | STRONG 81/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD | 60666.6 | 70.71 | +0.03% | 1.23x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 73.18 | 70.50 | -0.07% | 1.99x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 8 | VVV/USD | 24.96 | 68.68 | +0.49% | 0.94x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD ⭐ | 1685.81 | 68.64 | +0.12% | 1.37x | STRONG 79/100 | HIGH 55/100 | Watch |
| 10 | SKY/USD | 0.0527 | 68.32 | +0.38% | 0.47x | MODERATE 64/100 | VERY_HIGH 75/100 | Watch |
| 11 | XRP/USD | 0.95112 | 64.88 | -0.14% | 1.41x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 12 | XLM/USD | 0.125768 | 64.01 | -0.16% | 1.21x | WEAK 42/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XTEN/USD ⭐ | 0.1424 | 100.00 | +3.52% | 2.89x | 14466 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1687.08 | 70.74 | +0.12% | 1.37x | 50639 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XTEN/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
