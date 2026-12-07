# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T10:58:01.742490+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47804775293
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 4543809d7108d899d010baba69e5d370429b5a27 (atomic ledger/results publication)
**Ledger generation:** 3379 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 24.659 | 101.535 | 81.333 | +5.08% | +1.04% | 3.72x | 7.3 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 3.68e-06 | 101.201 | 86.393 | +4.87% | +0.57% | 2.19x | 5.4 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XMR/USD | 315.53 | 84.793 | 91.963 | +5.80% | -0.16% | 0.36x | 7.3 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XRP/USD | 0.80181 | 83.975 | 84.302 | +4.24% | -0.13% | 1.03x | 0.7 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XLM/USD | 0.123192 | 79.785 | 73.504 | +2.95% | +0.23% | 1.51x | 2.8 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | LINK/USD | 7.64897 | 79.179 | 62.313 | +1.38% | +0.37% | 8.80x | 4.7 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ETH/USD | 1482.51 | 78.108 | 79.944 | +3.62% | -0.04% | 0.84x | 0.8 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 8 | XBT/USD | 47577.3 | 77.117 | 72.970 | +2.57% | -0.02% | 1.42x | 0.0 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SOL/USD | 62.11 | 76.129 | 64.379 | +1.57% | +0.26% | 2.05x | 3.2 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | XDG/USD | 0.05022 | 73.762 | 72.215 | +2.49% | +0.34% | 0.98x | 0.5 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 11 | ADA/USD | 0.131421 | 66.114 | 64.780 | +1.96% | +0.10% | 1.08x | 7.9 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5944 | 64.043 | 63.466 | +1.33% | +0.13% | 0.99x | 1.7 | 2026-12-07T10:57:55.917220+00:00 | Not calibrated | MODERATE 52/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 91.963 | 315.53 | -0.16% | 0.36x |
| 2 | PEPE/USD | 86.393 | 3.68e-06 | +0.57% | 2.19x |
| 3 | XRP/USD | 84.302 | 0.80181 | -0.13% | 1.03x |
| 4 | VVV/USD | 81.333 | 24.659 | +1.04% | 3.72x |
| 5 | ETH/USD | 79.944 | 1482.51 | -0.04% | 0.84x |
| 6 | XLM/USD | 73.504 | 0.123192 | +0.23% | 1.51x |
| 7 | XBT/USD | 72.970 | 47577.3 | -0.02% | 1.42x |
| 8 | XDG/USD | 72.215 | 0.05022 | +0.34% | 0.98x |
| 9 | ADA/USD | 64.780 | 0.131421 | +0.10% | 1.08x |
| 10 | SOL/USD | 64.379 | 62.11 | +0.26% | 2.05x |
| 11 | SUI/USD | 63.466 | 0.5944 | +0.13% | 0.99x |
| 12 | LINK/USD | 62.313 | 7.64897 | +0.37% | 8.80x |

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

- Persisted scans: 3379; predictions: 31472; observations: 2049496.
- Matured sampled outcomes across 1/6/24/48h: 89321; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 612 (sampled only; not a success-rate estimate).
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

**Writer:** 47804775293 · **Generation:** 3379 · **Legacy run:** 47804775293
**Main quote time:** 2026-12-07T10:58:01.742490+00:00 · **Legacy report time:** 2026-12-07T10:58:36.424763+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 24.659 | 101.53 | +1.04% | 3.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 3.68e-06 | 101.20 | +0.57% | 2.19x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XMR/USD | 315.53 | 84.79 | -0.16% | 0.36x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 4 | XRP/USD | 0.80181 | 83.97 | -0.13% | 1.03x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 5 | XLM/USD ⭐ | 0.123192 | 79.79 | +0.23% | 1.51x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 6 | LINK/USD | 7.64897 | 79.18 | +0.37% | 8.80x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD | 1482.51 | 78.11 | -0.04% | 0.84x | WEAK 44/100 | HIGH 68/100 | Watch |
| 8 | XBT/USD | 47577.3 | 77.12 | -0.02% | 1.42x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 9 | SOL/USD ⭐ | 62.11 | 76.13 | +0.26% | 2.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | XDG/USD | 0.05022 | 73.76 | +0.34% | 0.98x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 11 | ADA/USD | 0.131421 | 66.11 | +0.10% | 1.08x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.5944 | 64.04 | +0.13% | 0.99x | MODERATE 52/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.68e-06 | 100.00 | +0.57% | 2.19x | 11781 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD ⭐ | 24.661 | 96.43 | +1.04% | 3.72x | 8633 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.123085 | 79.71 | +0.23% | 1.51x | 10492 | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 62.15 | 73.36 | +0.26% | 2.05x | 50971 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD, PEPE/USD, XLM/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
