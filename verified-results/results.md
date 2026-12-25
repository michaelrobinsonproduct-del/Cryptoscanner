# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T01:57:01.657973+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51704572626
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 54992351fd0f6c889c01b06ce66be66ca1f702b2 (atomic ledger/results publication)
**Ledger generation:** 5332 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03744 | 77.731 | 67.893 | +3.11% | +1.17% | 1.40x | 5.3 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | BAT/USD | 0.06701 | 76.432 | 63.686 | +6.99% | +1.37% | 1.59x | 26.9 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | XBT/USD | 49500 | 63.831 | 59.502 | +0.64% | +0.18% | 1.34x | 0.0 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5853 | 63.398 | 56.545 | +0.34% | +0.14% | 1.62x | 1.7 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TRAC/USD | 0.2399 | 62.308 | 63.983 | +11.53% | -0.83% | 1.25x | 25.2 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | WEAK 31/100 | EXTREME 92/100 | Do nothing | WATCH |
| 6 | NEAR/USD | 2.2629 | 61.134 | 58.023 | +0.81% | +0.38% | 1.12x | 5.3 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XMR/USD | 385.78 | 60.973 | 56.915 | +0.42% | +0.34% | 1.24x | 2.1 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 8 | XRP/USD | 0.81591 | 56.520 | 59.663 | +0.67% | +0.19% | 0.59x | 0.1 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XLM/USD | 0.120659 | 54.953 | 53.769 | +0.67% | +0.43% | 0.90x | 3.4 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ANTS/USD | 0.5167 | 54.893 | 58.429 | +4.03% | +0.00% | 0.65x | 5.8 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ETH/USD | 1568.65 | 54.693 | 58.665 | +0.53% | +0.22% | 0.49x | 0.1 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SOL/USD | 61.43 | 51.781 | 56.932 | +0.39% | +0.16% | 0.40x | 1.6 | 2026-12-25T01:56:53.437488+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 67.893 | 0.03744 | +1.17% | 1.40x |
| 2 | TRAC/USD | 63.983 | 0.2399 | -0.83% | 1.25x |
| 3 | BAT/USD | 63.686 | 0.06701 | +1.37% | 1.59x |
| 4 | XRP/USD | 59.663 | 0.81591 | +0.19% | 0.59x |
| 5 | XBT/USD | 59.502 | 49500 | +0.18% | 1.34x |
| 6 | ETH/USD | 58.665 | 1568.65 | +0.22% | 0.49x |
| 7 | ANTS/USD | 58.429 | 0.5167 | +0.00% | 0.65x |
| 8 | NEAR/USD | 58.023 | 2.2629 | +0.38% | 1.12x |
| 9 | SOL/USD | 56.932 | 61.43 | +0.16% | 0.40x |
| 10 | XMR/USD | 56.915 | 385.78 | +0.34% | 1.24x |
| 11 | SUI/USD | 56.545 | 0.5853 | +0.14% | 1.62x |
| 12 | XLM/USD | 53.769 | 0.120659 | +0.43% | 0.90x |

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

- Persisted scans: 5332; predictions: 51694; observations: 3220006.
- Matured sampled outcomes across 1/6/24/48h: 153650; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1131 (sampled only; not a success-rate estimate).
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

**Writer:** 51704572626 · **Generation:** 5332 · **Legacy run:** 51704572626
**Main quote time:** 2026-12-25T01:57:01.657973+00:00 · **Legacy report time:** 2026-12-25T01:57:26.951475+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03744 | 77.73 | +1.17% | 1.40x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | BAT/USD ⭐ | 0.06701 | 76.43 | +1.37% | 1.59x | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 3 | XBT/USD ⭐ | 49500 | 63.83 | +0.18% | 1.34x | STRONG 77/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.5853 | 63.40 | +0.14% | 1.62x | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | TRAC/USD | 0.2399 | 62.31 | -0.83% | 1.25x | WEAK 31/100 | EXTREME 92/100 | Do nothing |
| 6 | NEAR/USD ⭐ | 2.2629 | 61.13 | +0.38% | 1.12x | STRONG 76/100 | HIGH 62/100 | Watch |
| 7 | XMR/USD ⭐ | 385.78 | 60.97 | +0.34% | 1.24x | STRONG 75/100 | HIGH 62/100 | Watch |
| 8 | XRP/USD | 0.81591 | 56.52 | +0.19% | 0.59x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | XLM/USD | 0.120659 | 54.95 | +0.43% | 0.90x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 10 | ANTS/USD | 0.5167 | 54.89 | +0.00% | 0.65x | MODERATE 47/100 | VERY_HIGH 75/100 | Watch |
| 11 | ETH/USD | 1568.65 | 54.69 | +0.22% | 0.49x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | SOL/USD | 61.43 | 51.78 | +0.16% | 0.40x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03746 | 86.04 | +1.17% | 1.40x | 19021 | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | BAT/USD ⭐ | 0.06679 | 76.69 | +1.37% | 1.59x | 2513 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 3 | XBT/USD ⭐ | 49518.3 | 62.06 | +0.18% | 1.34x | 166508 | STRONG 76/100 | HIGH 55/100 | Watch |
| 4 | XMR/USD ⭐ | 385.8 | 58.57 | +0.34% | 1.24x | 9505 | STRONG 74/100 | HIGH 62/100 | Watch |
| 5 | NEAR/USD ⭐ | 2.2622 | 52.37 | +0.38% | 1.12x | 10621 | STRONG 71/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD ⭐ | 0.5853 | 52.15 | +0.14% | 1.62x | 7419 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, BAT/USD, XBT/USD, SUI/USD, NEAR/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
