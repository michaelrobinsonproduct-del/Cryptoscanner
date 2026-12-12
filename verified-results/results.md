# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T12:55:31.336932+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48976208709
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5eaf5aed9f708cfa4538a16ee8808713616ef368 (atomic ledger/results publication)
**Ledger generation:** 3901 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 741.63 | 93.242 | 77.015 | +3.44% | +0.74% | 2.25x | 4.2 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1465.1 | 79.571 | 62.841 | +1.13% | +0.35% | 10.06x | 0.1 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XRP/USD | 0.78249 | 79.263 | 62.532 | +1.09% | +0.35% | 2.77x | 0.1 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | SOL/USD | 57.84 | 76.722 | 60.856 | +0.96% | +0.17% | 8.65x | 1.7 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 5 | HYPE/USD | 60.17 | 74.716 | 58.383 | +0.60% | +0.27% | 10.96x | 1.7 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XBT/USD | 47708 | 74.203 | 66.553 | +1.65% | +0.33% | 1.60x | 0.0 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | FLR/USD | 0.004194 | 71.962 | 55.407 | +4.51% | +0.31% | 3.05x | 14.3 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | AVAX/USD | 5.808 | 70.311 | 54.794 | +2.25% | +0.10% | 4.98x | 3.4 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 9 | SUI/USD | 0.583 | 69.287 | 53.256 | +1.00% | +0.21% | 4.83x | 1.7 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 10 | XLM/USD | 0.124174 | 65.598 | 50.502 | +0.65% | +0.02% | 5.05x | 2.5 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LTC/USD | 38.86 | 65.284 | 57.335 | +0.52% | -0.10% | 1.85x | 2.6 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 12 | BNB/USD | 450.41 | 57.449 | 41.236 | +1.10% | +0.24% | 5.24x | 3.3 | 2026-12-12T12:55:22.662716+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 77.015 | 741.63 | +0.74% | 2.25x |
| 2 | XBT/USD | 66.553 | 47708 | +0.33% | 1.60x |
| 3 | ETH/USD | 62.841 | 1465.1 | +0.35% | 10.06x |
| 4 | XRP/USD | 62.532 | 0.78249 | +0.35% | 2.77x |
| 5 | SOL/USD | 60.856 | 57.84 | +0.17% | 8.65x |
| 6 | HYPE/USD | 58.383 | 60.17 | +0.27% | 10.96x |
| 7 | LTC/USD | 57.335 | 38.86 | -0.10% | 1.85x |
| 8 | FLR/USD | 55.407 | 0.004194 | +0.31% | 3.05x |
| 9 | AVAX/USD | 54.794 | 5.808 | +0.10% | 4.98x |
| 10 | SUI/USD | 53.256 | 0.583 | +0.21% | 4.83x |
| 11 | XLM/USD | 50.502 | 0.124174 | +0.02% | 5.05x |
| 12 | BNB/USD | 41.236 | 450.41 | +0.24% | 5.24x |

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

- Persisted scans: 3901; predictions: 37049; observations: 2360786.
- Matured sampled outcomes across 1/6/24/48h: 107314; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 817 (sampled only; not a success-rate estimate).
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

**Writer:** 48976208709 · **Generation:** 3901 · **Legacy run:** 48976208709
**Main quote time:** 2026-12-12T12:55:31.336932+00:00 · **Legacy report time:** 2026-12-12T12:56:18.950269+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 741.63 | 93.24 | +0.74% | 2.25x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1465.1 | 79.57 | +0.35% | 10.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.78249 | 79.26 | +0.35% | 2.77x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | SOL/USD ⭐ | 57.84 | 76.72 | +0.17% | 8.65x | STRONG 93/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD ⭐ | 60.17 | 74.72 | +0.27% | 10.96x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XBT/USD ⭐ | 47708 | 74.20 | +0.33% | 1.60x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 7 | FLR/USD ⭐ | 0.004194 | 71.96 | +0.31% | 3.05x | STRONG 96/100 | VERY_HIGH 73/100 | Watch |
| 8 | AVAX/USD ⭐ | 5.808 | 70.31 | +0.10% | 4.98x | STRONG 90/100 | HIGH 55/100 | Watch |
| 9 | SUI/USD ⭐ | 0.583 | 69.29 | +0.21% | 4.83x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 10 | XLM/USD | 0.124174 | 65.60 | +0.02% | 5.05x | STRONG 78/100 | HIGH 55/100 | Watch |
| 11 | LTC/USD | 38.86 | 65.28 | -0.10% | 1.85x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 12 | BNB/USD | 450.41 | 57.45 | +0.24% | 5.24x | STRONG 84/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 741.22 | 90.18 | +0.74% | 2.25x | 21175 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XBT/USD ⭐ | 47780 | 77.01 | +0.33% | 1.60x | 146574 | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.7835 | 74.44 | +0.35% | 2.77x | 23754 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1466.87 | 70.69 | +0.35% | 10.06x | 33424 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | AVAX/USD ⭐ | 5.815 | 69.97 | +0.10% | 4.98x | 4330 | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | FLR/USD ⭐ | 0.004194 | 69.73 | +0.31% | 3.05x | 1464 | STRONG 95/100 | VERY_HIGH 73/100 | Watch |
| 7 | SOL/USD ⭐ | 57.93 | 67.02 | +0.17% | 8.65x | 33372 | STRONG 89/100 | HIGH 55/100 | Watch |
| 8 | HYPE/USD ⭐ | 60.21 | 62.19 | +0.27% | 10.96x | 10121 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 9 | SUI/USD ⭐ | 0.5829 | 60.86 | +0.21% | 4.83x | 3984 | STRONG 95/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, ETH/USD, XRP/USD, SOL/USD, HYPE/USD, XBT/USD, FLR/USD, AVAX/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
