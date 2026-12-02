# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T20:29:17.070626+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46962974930
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 9f6d36ac5635807df43d1199cc36441be9720948 (atomic ledger/results publication)
**Ledger generation:** 2773 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.2854 | 111.168 | 79.740 | +4.36% | +3.29% | 21.29x | 11.6 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | QNT/USD | 146.67 | 71.035 | 54.665 | +2.28% | +0.27% | 2.85x | 5.5 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00904 | 70.070 | 67.436 | +4.87% | +0.33% | 1.10x | 22.1 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | SPACE/USD | 0.006493 | 67.889 | 66.197 | +6.13% | -0.96% | 1.65x | 16.9 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | TAO/USD | 185.3878 | 63.298 | 60.522 | +2.07% | +0.20% | 1.18x | 8.3 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1676.44 | 59.302 | 61.201 | +0.89% | +0.12% | 0.75x | 0.1 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 7 | SOL/USD | 72.71 | 54.605 | 57.212 | +0.41% | +0.17% | 0.66x | 1.4 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | UNI/USD | 4.8904 | 50.481 | 47.700 | +1.64% | +0.20% | 1.18x | 2.0 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SUI/USD | 0.6743 | 49.863 | 56.182 | +1.05% | +0.42% | 0.16x | 3.0 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0589913 | 47.881 | 48.950 | +0.53% | +0.34% | 0.72x | 1.6 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XAUT/USD | 3653.8 | 46.448 | 45.422 | +1.80% | +0.04% | 1.08x | 0.3 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | MODERATE 48/100 | HIGH 67/100 | Watch | WATCH |
| 12 | TRX/USD | 0.291454 | 39.146 | 45.862 | +1.10% | +0.03% | 0.31x | 0.6 | 2026-12-02T20:29:10.839609+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 79.740 | 3.2854 | +3.29% | 21.29x |
| 2 | MON/USD | 67.436 | 0.00904 | +0.33% | 1.10x |
| 3 | SPACE/USD | 66.197 | 0.006493 | -0.96% | 1.65x |
| 4 | ETH/USD | 61.201 | 1676.44 | +0.12% | 0.75x |
| 5 | TAO/USD | 60.522 | 185.3878 | +0.20% | 1.18x |
| 6 | SOL/USD | 57.212 | 72.71 | +0.17% | 0.66x |
| 7 | SUI/USD | 56.182 | 0.6743 | +0.42% | 0.16x |
| 8 | QNT/USD | 54.665 | 146.67 | +0.27% | 2.85x |
| 9 | XDG/USD | 48.950 | 0.0589913 | +0.34% | 0.72x |
| 10 | UNI/USD | 47.700 | 4.8904 | +0.20% | 1.18x |
| 11 | TRX/USD | 45.862 | 0.291454 | +0.03% | 0.31x |
| 12 | XAUT/USD | 45.422 | 3653.8 | +0.04% | 1.08x |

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

- Persisted scans: 2773; predictions: 25342; observations: 1681619.
- Matured sampled outcomes across 1/6/24/48h: 70041; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 342 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46962974930 · **Generation:** 2773 · **Legacy run:** 46962974930
**Main quote time:** 2026-12-02T20:29:17.070626+00:00 · **Legacy report time:** 2026-12-02T20:30:30.865129+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.2854 | 111.17 | +3.29% | 21.29x | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | QNT/USD ⭐ | 146.67 | 71.03 | +0.27% | 2.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | MON/USD ⭐ | 0.00904 | 70.07 | +0.33% | 1.10x | STRONG 70/100 | VERY_HIGH 74/100 | Watch |
| 4 | SPACE/USD | 0.006493 | 67.89 | -0.96% | 1.65x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |
| 5 | TAO/USD ⭐ | 185.3878 | 63.30 | +0.20% | 1.18x | STRONG 77/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD | 1676.44 | 59.30 | +0.12% | 0.75x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 7 | SOL/USD | 72.71 | 54.60 | +0.17% | 0.66x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 8 | UNI/USD | 4.8904 | 50.48 | +0.20% | 1.18x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 9 | SUI/USD | 0.6743 | 49.86 | +0.42% | 0.16x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0589913 | 47.88 | +0.34% | 0.72x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | XAUT/USD | 3653.8 | 46.45 | +0.04% | 1.08x | MODERATE 48/100 | HIGH 67/100 | Watch |
| 12 | TRX/USD | 0.291454 | 39.15 | +0.03% | 0.31x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 3.292 | 100.00 | +4.38% | 32.45x | 13707 | STRONG 100/100 | VERY_HIGH 71/100 | Watch |
| 2 | MON/USD ⭐ | 0.00904 | 83.22 | +1.35% | 1.14x | 14289 | STRONG 77/100 | VERY_HIGH 74/100 | Watch |
| 3 | QNT/USD ⭐ | 146.47 | 65.83 | +0.20% | 4.41x | 6603 | STRONG 88/100 | HIGH 55/100 | Watch |
| 4 | TAO/USD ⭐ | 185.0595 | 65.03 | +0.46% | 2.57x | 5241 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NEAR/USD, QNT/USD, MON/USD, TAO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
