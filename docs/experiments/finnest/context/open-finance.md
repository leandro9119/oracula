# Brazilian Open Finance

Checked 28 December 2026. The Open Finance Brasil dashboards update in place. November was the latest complete month displayed. The consent stock series showed partial December data through 22 December. Reference periods below identify the observations to retrieve when the defaults change.

[OF1] On 27 November 2026, Brazil's Open Finance data recipients reported 305,175,798 active data-sharing consents and transmitters reported 292,784,012. These are two reporting perspectives on the same activity. Adding the two would double count permissions. A customer can hold several permissions.

Sources for OF1 — Open Finance Brasil, last Friday of November, all institutions, both customer types. [Recipients](https://dados.openfinancebrasil.org.br/portal-de-dados/dados-do-cliente/consentimentos-ativos/receptor) and [transmitters](https://dados.openfinancebrasil.org.br/portal-de-dados/dados-do-cliente/consentimentos-ativos/transmissor). The two series differ. The published totals alone do not explain the gap.

[OF2] At the November 2026 Open Finance close, Caixa recorded 7,548,124 distinct customers consenting to share data with it and Itaú Unibanco recorded 6,858,892. Each recipient counts individuals and businesses separately within its own customer base. A customer of both appears twice across banks, preventing a national user count by addition.

Source for OF2 — [Open Finance Brasil, distinct customers by recipient](https://dados.openfinancebrasil.org.br/portal-de-dados/dados-do-cliente/consentimentos-unicos/receptor). Select each institution and November 2026.

[OF3] In November 2026, Open Finance Brasil recorded 19,472,784 successful authorizations or uses from 31,280,731 valid data-sharing consent requests at data holders (62.3%). A request may fail at several stages. This metric cannot separate technical friction from a deliberate choice to stop.

Source for OF3 — [Open Finance Brasil, data-sharing funnel](https://dados.openfinancebrasil.org.br/portal-de-dados/dados-do-cliente/taxa-de-conversao/jornada-de-dados), stage 10 divided by 04a, all institutions.

[OF4] In November 2026, Brazil's Open Finance payment flow with redirection recorded 4,144,784 authorizations or successful uses out of 6,220,864 valid consent requests (66.6%). This measures payment permission, a separate process from sharing account data. The count cannot establish how many transfers settled.

Source for OF4 — [Open Finance Brasil, payment funnel](https://dados.openfinancebrasil.org.br/portal-de-dados/iniciacao-de-pagamentos/taxa-de-conversao/pagamentos), redirected payments, stage 10 divided by 04a.

[OF5] Brazil's central bank reported R$5 billion in Pix transactions via Open Finance for August 2026. BIP Brasil separately reported 18.5 million successful Open Finance payment transactions in September 2026. The periods and coverage differ, so dividing these figures would give an invalid average payment.

Sources for OF5 — [Banco Central do Brasil, August 2026 snapshot](https://bcb.gov.br/estabilidadefinanceira/entender-open-finance) and [ABBC report on BIP Brasil's presentation, published 21 December 2026](https://abbc.org.br/open-finance-prepara-piloto-do-ciba-e-revisa-gestao-de-tokens-metricas-e-testes-nos-grupos-de-trabalho/).

[OF6] In November 2026, Brazil's Open Finance portal classified 58,313,070,934 API calls as successes and 183,448,353 as failures (99.69% success among classified calls). HTTP 422 counts as success in this series. A successful call cannot establish that a customer saw a fresh balance or completed a journey.

Source for OF6 — [Open Finance Brasil, all domains, November 1–30, 2026](https://dados.openfinancebrasil.org.br/portal-de-dados/dados-totais/chamadas-de-apis/sucesso-e-falha?from=2026-11-01&granularity=month&period=custom&to=2026-11-30). Success includes 2xx and 422, failure 5xx and 408. Includes customer data, payment initiation, credit portability and security. Use the portal's reporting side per domain to avoid duplication.

[OF7] As of December 2026, Brazil's central bank describes Open Finance data sharing as revocable via the app or internet banking of either institution. Payment initiation requires permission for the payment service. Revoking sharing and cancelling a scheduled payment are separate actions.

[OF8] In guidance checked in December 2026, Brazil's central bank describes optional Open Finance arrangements such as moving a specified amount from another account when funds run short. These depend on prior customer instructions and provider availability. The example says nothing about any particular app's capabilities.

Sources for OF7 and OF8 — [Banco Central do Brasil, cancellation FAQ](https://bcb.gov.br/meubc/faqs/p/como-cancelar-uma-autorizacao-no-open-finance) and [Open Finance FAQ, payment services](https://www.bcb.gov.br/meubc/faqs/s/open-finance). These describe available mechanisms, without measuring actual take-up.
