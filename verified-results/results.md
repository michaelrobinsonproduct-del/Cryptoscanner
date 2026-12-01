# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T13:27:32.272616+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46656002890
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 656dfe7c767f1737d49ed9a5088e51782ed0537d (atomic ledger/results publication)
**Ledger generation:** 2592 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8241 | 92.657 | 74.358 | +10.51% | +0.93% | 2.36x | 20.6 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | STRONG 91/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ENA/USD | 0.1097 | 90.814 | 80.796 | +5.68% | -0.46% | 2.23x | 18.3 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 3 | SKY/USD | 0.05499 | 88.380 | 80.281 | +10.36% | +0.60% | 1.51x | 5.5 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | NEAR/USD | 3.2435 | 85.934 | 76.492 | +3.38% | -0.64% | 2.26x | 4.3 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | VVV/USD | 25.188 | 82.152 | 75.369 | +3.34% | -1.64% | 2.70x | 6.0 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | STRONG 71/100 | HIGH 65/100 | Do nothing | WATCH |
| 6 | HYPE/USD | 69.69 | 81.647 | 71.278 | +2.53% | -0.93% | 2.76x | 2.9 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 7 | STX/USD | 0.2783 | 78.407 | 67.323 | +5.86% | +0.07% | 2.07x | 10.8 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002955 | 74.338 | 85.744 | +5.42% | -1.11% | 0.41x | 10.2 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | WEAK 37/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | WLFI/USD | 0.01387 | 74.027 | 69.999 | +6.04% | -0.43% | 1.62x | 14.5 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 10 | SYRUP/USD | 0.07632 | 73.187 | 67.408 | +8.97% | -0.01% | 1.58x | 19.7 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | XBT/USD | 60837.4 | 72.183 | 70.269 | +2.18% | -0.50% | 1.44x | 0.0 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 12 | SUI/USD | 0.6788 | 70.597 | 64.305 | +1.43% | -0.69% | 1.97x | 1.5 | 2026-12-01T13:27:26.451051+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PUMP/USD | 85.744 | 0.002955 | -1.11% | 0.41x |
| 2 | ENA/USD | 80.796 | 0.1097 | -0.46% | 2.23x |
| 3 | SKY/USD | 80.281 | 0.05499 | +0.60% | 1.51x |
| 4 | NEAR/USD | 76.492 | 3.2435 | -0.64% | 2.26x |
| 5 | VVV/USD | 75.369 | 25.188 | -1.64% | 2.70x |
| 6 | TRUMP/USD | 74.358 | 0.8241 | +0.93% | 2.36x |
| 7 | HYPE/USD | 71.278 | 69.69 | -0.93% | 2.76x |
| 8 | XBT/USD | 70.269 | 60837.4 | -0.50% | 1.44x |
| 9 | WLFI/USD | 69.999 | 0.01387 | -0.43% | 1.62x |
| 10 | SYRUP/USD | 67.408 | 0.07632 | -0.01% | 1.58x |
| 11 | STX/USD | 67.323 | 0.2783 | +0.07% | 2.07x |
| 12 | SUI/USD | 64.305 | 0.6788 | -0.69% | 1.97x |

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

- Persisted scans: 2592; predictions: 23300; observations: 1571064.
- Matured sampled outcomes across 1/6/24/48h: 61720; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 203 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46656002890 · **Generation:** 2592 · **Legacy run:** 46656002890
**Main quote time:** 2026-12-01T13:27:32.272616+00:00 · **Legacy report time:** 2026-12-01T13:28:40.551053+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8241 | 92.66 | +0.93% | 2.36x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | ENA/USD | 0.1097 | 90.81 | -0.46% | 2.23x | STRONG 70/100 | HIGH 67/100 | Watch |
| 3 | SKY/USD ⭐ | 0.05499 | 88.38 | +0.60% | 1.51x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 4 | NEAR/USD | 3.2435 | 85.93 | -0.64% | 2.26x | STRONG 73/100 | HIGH 61/100 | Watch |
| 5 | VVV/USD | 25.188 | 82.15 | -1.64% | 2.70x | STRONG 71/100 | HIGH 65/100 | Do nothing |
| 6 | HYPE/USD | 69.69 | 81.65 | -0.93% | 2.76x | STRONG 71/100 | HIGH 61/100 | Watch |
| 7 | STX/USD | 0.2783 | 78.41 | +0.07% | 2.07x | STRONG 79/100 | HIGH 66/100 | Watch |
| 8 | PUMP/USD | 0.002955 | 74.34 | -1.11% | 0.41x | WEAK 37/100 | EXTREME 86/100 | Do nothing |
| 9 | WLFI/USD | 0.01387 | 74.03 | -0.43% | 1.62x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 10 | SYRUP/USD | 0.07632 | 73.19 | -0.01% | 1.58x | MODERATE 52/100 | VERY_HIGH 72/100 | Watch |
| 11 | XBT/USD | 60837.4 | 72.18 | -0.50% | 1.44x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 12 | SUI/USD | 0.6788 | 70.60 | -0.69% | 1.97x | MODERATE 55/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD ⭐ | 0.8237 | 84.50 | +0.93% | 2.36x | 7696 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SKY/USD ⭐ | 0.05489 | 78.64 | +0.60% | 1.51x | 7425 | STRONG 94/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
