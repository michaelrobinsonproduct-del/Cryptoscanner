# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T01:29:00.351901+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47243234676
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f510d393f6d1a775452d7b70b1646d13e44439be (atomic ledger/results publication)
**Ledger generation:** 2933 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09862 | 93.847 | 84.573 | +4.95% | -1.15% | 2.68x | 10.1 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | CLOUD/USD | 0.0631 | 64.067 | 59.989 | +9.36% | -0.16% | 1.49x | 31.7 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | WEAK 42/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | SUI/USD | 0.6573 | 62.625 | 62.101 | +1.12% | -0.85% | 1.48x | 1.5 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.86093 | 58.565 | 64.252 | +1.33% | -0.97% | 0.91x | 0.1 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 5 | PAXG/USD | 3722.98 | 56.727 | 57.212 | +0.39% | -0.41% | 1.16x | 1.0 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 6 | ZEC/USD | 954.91 | 56.041 | 62.359 | +1.23% | -0.88% | 0.81x | 2.5 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | LINK/USD | 8.65851 | 53.997 | 59.055 | +0.85% | -0.66% | 0.83x | 3.8 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | PUMP/USD | 0.002638 | 51.666 | 58.160 | +1.62% | -0.49% | 0.60x | 15.2 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0568711 | 51.569 | 61.528 | +0.95% | -0.70% | 0.35x | 0.2 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SOL/USD | 68.97 | 51.160 | 57.231 | +0.42% | -0.98% | 0.88x | 1.4 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | WEAK 31/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | XBT/USD | 52931.5 | 50.158 | 57.257 | +0.32% | -1.10% | 0.84x | 0.0 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 12 | XAUT/USD | 3721.9 | 50.116 | 52.852 | +0.40% | -0.39% | 0.92x | 0.3 | 2026-12-04T01:28:52.110188+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 84.573 | 0.09862 | -1.15% | 2.68x |
| 2 | XRP/USD | 64.252 | 0.86093 | -0.97% | 0.91x |
| 3 | ZEC/USD | 62.359 | 954.91 | -0.88% | 0.81x |
| 4 | SUI/USD | 62.101 | 0.6573 | -0.85% | 1.48x |
| 5 | XDG/USD | 61.528 | 0.0568711 | -0.70% | 0.35x |
| 6 | CLOUD/USD | 59.989 | 0.0631 | -0.16% | 1.49x |
| 7 | LINK/USD | 59.055 | 8.65851 | -0.66% | 0.83x |
| 8 | PUMP/USD | 58.160 | 0.002638 | -0.49% | 0.60x |
| 9 | XBT/USD | 57.257 | 52931.5 | -1.10% | 0.84x |
| 10 | SOL/USD | 57.231 | 68.97 | -0.98% | 0.88x |
| 11 | PAXG/USD | 57.212 | 3722.98 | -0.41% | 1.16x |
| 12 | XAUT/USD | 52.852 | 3721.9 | -0.39% | 0.92x |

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

- Persisted scans: 2933; predictions: 26873; observations: 1779158.
- Matured sampled outcomes across 1/6/24/48h: 73971; gap abstentions: 28886. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47243234676 · **Generation:** 2933 · **Legacy run:** 47243234676
**Main quote time:** 2026-12-04T01:29:00.351901+00:00 · **Legacy report time:** 2026-12-04T01:29:40.579323+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09862 | 93.85 | -1.15% | 2.68x | STRONG 72/100 | VERY_HIGH 71/100 | Watch |
| 2 | CLOUD/USD | 0.0631 | 64.07 | -0.16% | 1.49x | WEAK 42/100 | EXTREME 85/100 | Do nothing |
| 3 | SUI/USD | 0.6573 | 62.63 | -0.85% | 1.48x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.86093 | 58.57 | -0.97% | 0.91x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 5 | PAXG/USD | 3722.98 | 56.73 | -0.41% | 1.16x | WEAK 38/100 | HIGH 68/100 | Watch |
| 6 | ZEC/USD | 954.91 | 56.04 | -0.88% | 0.81x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 7 | LINK/USD | 8.65851 | 54.00 | -0.66% | 0.83x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 8 | PUMP/USD | 0.002638 | 51.67 | -0.49% | 0.60x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | XDG/USD | 0.0568711 | 51.57 | -0.70% | 0.35x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SOL/USD | 68.97 | 51.16 | -0.98% | 0.88x | WEAK 31/100 | HIGH 68/100 | Do nothing |
| 11 | XBT/USD | 52931.5 | 50.16 | -1.10% | 0.84x | WEAK 30/100 | VERY_HIGH 72/100 | Do nothing |
| 12 | XAUT/USD | 3721.9 | 50.12 | -0.39% | 0.92x | WEAK 30/100 | HIGH 68/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
