# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T14:17:59.010405+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46665128124
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 198dfbc4e6f4a3170fc940155ac602fa99b7a1ad (atomic ledger/results publication)
**Ledger generation:** 2597 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 69.92 | 92.459 | 73.653 | +2.87% | +0.76% | 11.23x | 2.9 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TRUMP/USD | 0.8223 | 80.330 | 79.537 | +10.27% | +1.04% | 0.56x | 11.0 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.22 | 76.200 | 72.008 | +2.63% | -0.19% | 1.52x | 2.8 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 25.28 | 74.601 | 76.841 | +3.71% | -0.58% | 1.07x | 8.3 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1083 | 73.423 | 75.478 | +4.34% | +0.09% | 0.75x | 9.2 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SUI/USD | 0.674 | 73.096 | 59.279 | +0.72% | -0.24% | 8.68x | 1.5 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1695.08 | 71.812 | 68.268 | +1.90% | -0.35% | 1.53x | 0.1 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 8 | XRP/USD | 0.94855 | 69.227 | 59.791 | +0.71% | -0.14% | 2.01x | 0.3 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | SYRUP/USD | 0.0772 | 69.135 | 64.866 | +10.22% | +0.42% | 1.22x | 24.6 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | SKY/USD | 0.05338 | 67.709 | 78.940 | +7.12% | -1.39% | 0.57x | 7.5 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.149765 | 61.233 | 62.066 | +1.76% | -0.47% | 1.15x | 2.9 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 12 | WLFI/USD | 0.01376 | 60.201 | 63.793 | +5.20% | +0.66% | 0.31x | 14.5 | 2026-12-01T14:17:50.832761+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 79.537 | 0.8223 | +1.04% | 0.56x |
| 2 | SKY/USD | 78.940 | 0.05338 | -1.39% | 0.57x |
| 3 | VVV/USD | 76.841 | 25.28 | -0.58% | 1.07x |
| 4 | ENA/USD | 75.478 | 0.1083 | +0.09% | 0.75x |
| 5 | HYPE/USD | 73.653 | 69.92 | +0.76% | 11.23x |
| 6 | NEAR/USD | 72.008 | 3.22 | -0.19% | 1.52x |
| 7 | ETH/USD | 68.268 | 1695.08 | -0.35% | 1.53x |
| 8 | SYRUP/USD | 64.866 | 0.0772 | +0.42% | 1.22x |
| 9 | WLFI/USD | 63.793 | 0.01376 | +0.66% | 0.31x |
| 10 | ADA/USD | 62.066 | 0.149765 | -0.47% | 1.15x |
| 11 | XRP/USD | 59.791 | 0.94855 | -0.14% | 2.01x |
| 12 | SUI/USD | 59.279 | 0.674 | -0.24% | 8.68x |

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

- Persisted scans: 2597; predictions: 23360; observations: 1574114.
- Matured sampled outcomes across 1/6/24/48h: 61956; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 204 (sampled only; not a success-rate estimate).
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

**Writer:** 46665128124 · **Generation:** 2597 · **Legacy run:** 46665128124
**Main quote time:** 2026-12-01T14:17:59.010405+00:00 · **Legacy report time:** 2026-12-01T14:19:08.309391+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 69.92 | 92.46 | +0.76% | 11.23x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD | 0.8223 | 80.33 | +1.04% | 0.56x | MODERATE 65/100 | VERY_HIGH 76/100 | Watch |
| 3 | NEAR/USD | 3.22 | 76.20 | -0.19% | 1.52x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 25.28 | 74.60 | -0.58% | 1.07x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | ENA/USD | 0.1083 | 73.42 | +0.09% | 0.75x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | SUI/USD | 0.674 | 73.10 | -0.24% | 8.68x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD | 1695.08 | 71.81 | -0.35% | 1.53x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 8 | XRP/USD | 0.94855 | 69.23 | -0.14% | 2.01x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | SYRUP/USD ⭐ | 0.0772 | 69.13 | +0.42% | 1.22x | STRONG 70/100 | VERY_HIGH 79/100 | Watch |
| 10 | SKY/USD | 0.05338 | 67.71 | -1.39% | 0.57x | WEAK 39/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | ADA/USD | 0.149765 | 61.23 | -0.47% | 1.15x | WEAK 41/100 | HIGH 68/100 | Watch |
| 12 | WLFI/USD | 0.01376 | 60.20 | +0.66% | 0.31x | MODERATE 55/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD ⭐ | 70.01 | 92.59 | +0.76% | 11.23x | 23258 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SYRUP/USD ⭐ | 0.0772 | 73.44 | +0.42% | 1.22x | 3506 | MODERATE 67/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** HYPE/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
