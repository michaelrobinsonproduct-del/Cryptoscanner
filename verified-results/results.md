# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T10:19:17.953981+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46398137945
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** cc3fa36835e8dc35ae98ded61b7cb44849521b0c (atomic ledger/results publication)
**Ledger generation:** 2431 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0582785 | 81.347 | 63.055 | +1.46% | +0.66% | 27.08x | 4.4 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 66.54 | 76.638 | 61.261 | +1.00% | +0.08% | 5.16x | 1.5 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 71.65 | 65.552 | 57.541 | +0.46% | +0.41% | 1.60x | 1.4 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NEAR/USD | 3.0126 | 62.761 | 65.872 | +1.98% | +0.31% | 0.53x | 6.0 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | AVAX/USD | 6.439 | 61.737 | 44.990 | +0.83% | +0.53% | 2.41x | 1.6 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6584 | 60.886 | 56.469 | +0.43% | +0.54% | 1.17x | 3.0 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1660.52 | 56.762 | 57.259 | +0.36% | +0.39% | 0.75x | 0.5 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.54e-06 | 55.622 | 55.884 | +1.99% | +0.40% | 0.77x | 2.8 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ADA/USD | 0.144913 | 53.032 | 46.814 | +0.54% | +0.51% | 1.36x | 5.8 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ZEC/USD | 759.62 | 52.957 | 58.709 | +1.23% | +0.35% | 0.25x | 9.7 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XLM/USD | 0.123182 | 50.682 | 50.471 | +0.96% | +0.52% | 0.76x | 5.0 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XRP/USD | 0.94019 | 49.214 | 56.129 | +0.26% | +0.29% | 0.16x | 1.4 | 2026-11-30T10:19:09.907705+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 65.872 | 3.0126 | +0.31% | 0.53x |
| 2 | XDG/USD | 63.055 | 0.0582785 | +0.66% | 27.08x |
| 3 | HYPE/USD | 61.261 | 66.54 | +0.08% | 5.16x |
| 4 | ZEC/USD | 58.709 | 759.62 | +0.35% | 0.25x |
| 5 | SOL/USD | 57.541 | 71.65 | +0.41% | 1.60x |
| 6 | ETH/USD | 57.259 | 1660.52 | +0.39% | 0.75x |
| 7 | SUI/USD | 56.469 | 0.6584 | +0.54% | 1.17x |
| 8 | XRP/USD | 56.129 | 0.94019 | +0.29% | 0.16x |
| 9 | PEPE/USD | 55.884 | 3.54e-06 | +0.40% | 0.77x |
| 10 | XLM/USD | 50.471 | 0.123182 | +0.52% | 0.76x |
| 11 | ADA/USD | 46.814 | 0.144913 | +0.51% | 1.36x |
| 12 | AVAX/USD | 44.990 | 6.439 | +0.53% | 2.41x |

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

- Persisted scans: 2431; predictions: 21518; observations: 1472891.
- Matured sampled outcomes across 1/6/24/48h: 55520; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46398137945 · **Generation:** 2431 · **Legacy run:** 46398137945
**Main quote time:** 2026-11-30T10:19:17.953981+00:00 · **Legacy report time:** 2026-11-30T10:20:06.462936+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0582785 | 81.35 | +0.66% | 27.08x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | HYPE/USD | 66.54 | 76.64 | +0.08% | 5.16x | STRONG 83/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD | 71.65 | 65.55 | +0.41% | 1.60x | STRONG 78/100 | HIGH 55/100 | Watch |
| 4 | NEAR/USD | 3.0126 | 62.76 | +0.31% | 0.53x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 5 | AVAX/USD | 6.439 | 61.74 | +0.53% | 2.41x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD | 0.6584 | 60.89 | +0.54% | 1.17x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1660.52 | 56.76 | +0.39% | 0.75x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 8 | PEPE/USD | 3.54e-06 | 55.62 | +0.40% | 0.77x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 9 | ADA/USD | 0.144913 | 53.03 | +0.51% | 1.36x | STRONG 72/100 | HIGH 55/100 | Watch |
| 10 | ZEC/USD | 759.62 | 52.96 | +0.35% | 0.25x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | XLM/USD | 0.123182 | 50.68 | +0.52% | 0.76x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 12 | XRP/USD | 0.94019 | 49.21 | +0.29% | 0.16x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0582278 | 73.41 | +0.83% | 13.04x | 7949 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEREBRO/USD | 0.02144 | 65.27 | +1.28% | 2.00x | 1067 | STRONG 78/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
