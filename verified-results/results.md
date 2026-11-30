# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T10:29:45.591608+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46399707958
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** af9b65bb8dfabfdc5df413d61e9a2ebbb476046c (atomic ledger/results publication)
**Ledger generation:** 2432 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0581953 | 80.616 | 64.049 | +1.32% | +0.31% | 3.41x | 0.4 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NEAR/USD | 3.0051 | 71.190 | 65.587 | +1.73% | +0.92% | 1.10x | 3.0 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ETH/USD | 1660.34 | 69.176 | 57.424 | +0.35% | +0.37% | 1.99x | 0.1 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ICNT/USD | 0.3571 | 69.089 | 58.075 | +5.25% | -0.80% | 3.73x | 25.1 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | AVAX/USD | 6.434 | 60.532 | 42.872 | +0.75% | +0.53% | 3.10x | 4.7 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZEC/USD | 759.46 | 59.945 | 61.195 | +1.20% | +1.12% | 0.31x | 4.5 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XLM/USD | 0.123314 | 59.862 | 52.240 | +1.06% | +0.42% | 1.55x | 2.3 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | PEPE/USD | 3.531e-06 | 56.351 | 54.053 | +1.73% | +0.60% | 0.93x | 2.8 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 9 | HYPE/USD | 66.21 | 53.393 | 57.751 | +0.50% | +0.00% | 0.56x | 1.5 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SKY/USD | 0.04861 | 53.239 | 55.735 | +3.76% | +0.29% | 0.61x | 8.2 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | XRP/USD | 0.94028 | 50.666 | 56.835 | +0.27% | +0.35% | 0.21x | 0.1 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BAT/USD | 0.07471 | 49.060 | 39.596 | +1.60% | +0.78% | 1.55x | 5.4 | 2026-11-30T10:29:37.333191+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 65.587 | 3.0051 | +0.92% | 1.10x |
| 2 | XDG/USD | 64.049 | 0.0581953 | +0.31% | 3.41x |
| 3 | ZEC/USD | 61.195 | 759.46 | +1.12% | 0.31x |
| 4 | ICNT/USD | 58.075 | 0.3571 | -0.80% | 3.73x |
| 5 | HYPE/USD | 57.751 | 66.21 | +0.00% | 0.56x |
| 6 | ETH/USD | 57.424 | 1660.34 | +0.37% | 1.99x |
| 7 | XRP/USD | 56.835 | 0.94028 | +0.35% | 0.21x |
| 8 | SKY/USD | 55.735 | 0.04861 | +0.29% | 0.61x |
| 9 | PEPE/USD | 54.053 | 3.531e-06 | +0.60% | 0.93x |
| 10 | XLM/USD | 52.240 | 0.123314 | +0.42% | 1.55x |
| 11 | AVAX/USD | 42.872 | 6.434 | +0.53% | 3.10x |
| 12 | BAT/USD | 39.596 | 0.07471 | +0.78% | 1.55x |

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

- Persisted scans: 2432; predictions: 21530; observations: 1473500.
- Matured sampled outcomes across 1/6/24/48h: 55551; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 186 (sampled only; not a success-rate estimate).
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

**Writer:** 46399707958 · **Generation:** 2432 · **Legacy run:** 46399707958
**Main quote time:** 2026-11-30T10:29:45.591608+00:00 · **Legacy report time:** 2026-11-30T10:30:39.673173+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD ⭐ | 0.0581953 | 80.62 | +0.31% | 3.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 3.0051 | 71.19 | +0.92% | 1.10x | STRONG 81/100 | HIGH 62/100 | Watch |
| 3 | ETH/USD ⭐ | 1660.34 | 69.18 | +0.37% | 1.99x | STRONG 90/100 | HIGH 55/100 | Consider small entry |
| 4 | ICNT/USD | 0.3571 | 69.09 | -0.80% | 3.73x | MODERATE 55/100 | VERY_HIGH 78/100 | Watch |
| 5 | AVAX/USD | 6.434 | 60.53 | +0.53% | 3.10x | STRONG 85/100 | HIGH 55/100 | Watch |
| 6 | ZEC/USD | 759.46 | 59.94 | +1.12% | 0.31x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | XLM/USD | 0.123314 | 59.86 | +0.42% | 1.55x | STRONG 75/100 | HIGH 55/100 | Watch |
| 8 | PEPE/USD | 3.531e-06 | 56.35 | +0.60% | 0.93x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 9 | HYPE/USD | 66.21 | 53.39 | +0.00% | 0.56x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 10 | SKY/USD | 0.04861 | 53.24 | +0.29% | 0.61x | MODERATE 57/100 | VERY_HIGH 75/100 | Watch |
| 11 | XRP/USD ⭐ | 0.94028 | 50.67 | +0.35% | 0.21x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 12 | BAT/USD | 0.07471 | 49.06 | +0.78% | 1.55x | STRONG 70/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.0038 | 72.47 | +0.37% | 2.46x | 12261 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0581775 | 72.39 | +0.21% | 2.08x | 7976 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.9403 | 64.44 | +0.46% | 3.70x | 20419 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 4 | ZEREBRO/USD | 0.02142 | 61.38 | +0.33% | 1.81x | 1063 | STRONG 71/100 | VERY_HIGH 73/100 | Watch |
| 5 | ETH/USD ⭐ | 1660.43 | 60.09 | +0.38% | 1.70x | 42418 | STRONG 85/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XDG/USD, NEAR/USD, ETH/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
