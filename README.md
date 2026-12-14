<h1 align="left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-animated-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/header-animated-light.svg" />
    <img src="assets/header-animated-light.svg" width="100%" alt="Erick Murakami — Mid-Level Backend Engineer | Java, Spring Boot, Quarkus | Distributed Systems, AI Systems" />
  </picture>
</h1>

**I build the part of the system users never see, and that has to keep working when they all show up at once.**

My ecosystem is the JVM, with **Spring Boot** and **Quarkus** as my main frameworks. At work that means Java and Spring Boot in enterprise applications: REST APIs, third-party integrations, relational databases and multi-tenant architectures. With **Quarkus** I build the projects below, going deep on tenant isolation, concurrency and observability, and I contribute to the Quarkus codebase and its community.

Next step: a Software Engineer role focused on backend, and I'm open to international opportunities.

---

## Focus

- **Architecture and API design:** where responsibilities belong, and how a system stays simple as it grows.
- **Data and persistence:** relational modelling, multitenancy, migrations, consistency under concurrency.
- **Distributed systems and observability:** messaging, caching, rate limiting, tracing.
- **Engineering practice:** tests against real dependencies, containers, cloud-ready delivery.

## Stack

| | |
| --- | --- |
| **Languages** | Java 17 / 21 / 25 · Python |
| **Frameworks** | Spring Boot · Quarkus · Spring AI · LangChain4j · FastAPI |
| **Data** | PostgreSQL · MySQL · SQL Server · MongoDB · Redis |
| **Tooling** | Docker · Podman · Testcontainers · Git |

---

## Selected projects

**[quarkus-schema-per-tenant](https://github.com/ErickMurakami/quarkus-schema-per-tenant)**
*What stops one customer from reading another's data?* Schema-per-tenant multitenancy with Quarkus, Hibernate, PostgreSQL, Flyway and JWT. The tenant comes from the token, and the write-up weighs it against shared-schema tenancy, including the isolation risks each carries. Backed by tenant isolation tests.

**[quarkus-rate-limiter](https://github.com/ErickMurakami/quarkus-rate-limiter)**
*What happens when two requests read the counter at the same time?* Fixed and sliding window rate limiting on Redis, with atomic Lua scripts to close that race and a clear look at precision versus storage cost. Integration tests run against a real Redis, with an OpenTelemetry span per check.

**[Econolyze](https://github.com/ErickMurakami/Econolyze)**
*Where do the service boundaries go in a finance system?* Four Quarkus services (gateway, auth, financial, AI) with reactive and blocking persistence kept deliberately separate, and an assistant that queries financial data through tools.

**[Logistic](https://github.com/ErickMurakami/Logistic)**
*How do you keep an order consistent when many things update it at once?* Spring Boot, PostgreSQL, Redis and RabbitMQ, with state validation, optimistic locking and asynchronous events, tested with Testcontainers.


---

## Open source

- **[quarkusio/quarkus](https://github.com/quarkusio/quarkus/pull/59326)**: documentation pull request clarifying the execution order of `QuarkusTest` callbacks and adding the missing `QuarkusTestAfterAllCallback` (fixes [#52572](https://github.com/quarkusio/quarkus/issues/52572)). Open, under review.
- **[quarkusclub/book-club](https://github.com/quarkusclub/book-club/pulls?q=is%3Apr+author%3AErickMurakami)**: tested code examples and slides for *Effective Java* items 11 and 12 (`hashCode` and `toString`), merged into the Quarkus Club study group.

---

## Education

**Higher Education Diploma in Business Informatics**, Fatec Rio Preto
**Technical Degree in Information Technology**, Etec Philadelpho Gouvêa Netto

---

## Activity

<!-- Cards are refreshed daily by .github/workflows/profile-assets.yml. -->
<p align="center">
  <a href="https://github.com/ErickMurakami?tab=overview"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/streak.svg" /><source media="(prefers-color-scheme: light)" srcset="assets/streak-light.svg" /><img width="48%" src="assets/streak-light.svg" alt="GitHub contribution streak" /></picture></a>
  <a href="https://github.com/ErickMurakami?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/top-languages.svg" /><source media="(prefers-color-scheme: light)" srcset="assets/top-languages-light.svg" /><img width="48%" src="assets/top-languages-light.svg" alt="Most used languages across accessible repositories" /></picture></a>
</p>

---

## Let's talk

If you're building backend systems and want an engineer who cares about the details, get in touch.

| | |
| --- | --- |
| **Currently** | Contributing to Quarkus ([documentation PR](https://github.com/quarkusio/quarkus/pull/59326) in review) and building [Portfolio RAG Advisor](https://github.com/ErickMurakami/quarkus-portfolio-rag-advisor), a Quarkus and pgvector project. |
| **Open to** | Backend and Software Engineer roles, including international opportunities. |
| **Based in** | São José do Rio Preto, Brazil |

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/line-left.svg" /><img src="assets/line-left-light.svg" width="16%" height="44" alt="" /></picture>
  <a href="https://www.linkedin.com/in/erick-murakami"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin.svg" /><img src="assets/btn-linkedin-light.svg" width="168" height="44" alt="LinkedIn" /></picture></a>
  <a href="https://erickmurakami.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio.svg" /><img src="assets/btn-portfolio-light.svg" width="168" height="44" alt="Portfolio" /></picture></a>
  <a href="https://github.com/ErickMurakami?tab=repositories"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-repositories.svg" /><img src="assets/btn-repositories-light.svg" width="168" height="44" alt="Repositories" /></picture></a>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/line-right.svg" /><img src="assets/line-right-light.svg" width="16%" height="44" alt="" /></picture>
</p>

<p align="center"><sub>Thanks for stopping by.</sub></p>
