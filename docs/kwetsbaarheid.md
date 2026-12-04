# CVE-2026-18963: Keycloak reset-credentials-bypass

## 1. Bronnen

| # | Bron | URL |
|---|------|-----|
| A | Red Hat CVE-pagina | https://access.redhat.com/security/cve/CVE-2026-18963 |
| B | CVE-record (CVE.org/MITRE API) en NVD | https://cveawg.mitre.org/api/cve/CVE-2026-18963 · https://nvd.nist.gov/vuln/detail/CVE-2026-18963 |
| C | Red Hat Bugzilla | https://bugzilla.redhat.com/show_bug.cgi?id=2511595 |
| D | Keycloak-fixcommit (primaire bron) | https://github.com/keycloak/keycloak/commit/dc2d4e524b4dae85aedc87ca28b9e4fa567d56c1 |
| E | GitHub Security Advisory | https://github.com/advisories/GHSA-4gv3-mc9p-5wqc |
| F | Safe Security write-up (aanvullend) | https://safe.security/resources/blog/cve-2026-18963-inside-the-keycloak-reset-credentials-bypass-and-pre-auth-account-takeover/ |

Nog na te lopen: de commit (D) en de overige bronnen moeten nog zelf geopend en gecontroleerd worden.

## 2. Notities per bron

**A. Red Hat CVE-pagina.** Beschrijft de kwetsbaarheid als een fout in de reset-credentials-flow van `keycloak-services`, met CWE-640 als oorzaak. Classificeert de ernst als kritiek (CVSS 9.1). Geeft één tijdelijke mitigatie: de wachtwoordvergeetfunctie uitschakelen per realm. Noemt geen fixversies en verwijst naar de errata.

**B. CVE-record en NVD.** Publicatie op 18 augustus 2026, bron Red Hat. Het record bevat de CVSS-vector en de status per product. De gemelde datum van melding is 31 juli 2026.

**C. Bugzilla.** Samenvatting van de bug: ongeauthenticeerde accountovername via een omzeiling van de reset-credentials-flow. Volgt de Red Hat-errata.

**D. Keycloak-commit.** Commitbericht sluit CVE-2026-18963 af. De titel gaat over de auth-note `AUTHENTICATION_SELECTOR_SCREEN_DISPLAYED`, dus de titel alleen zegt weinig over de beveiligingsimpact. De diff raakt vier bestanden: `AuthenticationProcessor.java`, `DefaultAuthenticationFlow.java`, `ResetCredentialEmail.java` en een nieuwe test in `ResetPasswordTest.java`. De wijzigingen staan in sectie 3.

**E. GHSA.** Geeft de getroffen en gepatchte versies van de Maven-artifact `org.keycloak:keycloak-services`. Getroffen: 26.0.0 t/m 26.4.14, 26.5.0 t/m 26.6.5 en 26.7.0 t/m 26.7.1. Gepatcht: 26.4.15, 26.6.6 en 26.7.2. Verwijst naar dezelfde commit en Red Hat-errata.

**F. Safe Security (aanvullend, alleen samenvatting gelezen).** Beschrijft de normale flow: aanvraag van de reset-pagina, gebruikersnaam invoeren, e-mail met link, token verifiëren, daarna het formulier voor een nieuw wachtwoord. Plaatst het beginpunt van de aanval bij de reset-endpoint en de `tryAnotherWay`-stap. De volledige pagina is nog niet gelezen; daarom wordt er geen uitspraak over de workaround aan ontleend.

## 3. Wat de fix doet (uit de diff van D)

- **`ResetCredentialEmail.action()`:** voorheen riep deze stap altijd `success()` aan. Nu slaagt hij alleen als de gebruiker in de context gelijk is aan de gebruiker uit het action-token, dat in de auth-sessie is opgeslagen. Anders volgt `INVALID_USER`.
- **`DefaultAuthenticationFlow.processFlow()`:** de selector-vlag is geen booleaanse `"true"` meer, maar slaat het id op van de stap die de selector heeft geopend. De vlag wordt alleen gehonoreerd als die id overeenkomt met de laatst uitgevoerde stap. Anders wordt de vlag verwijderd.
- **`AuthenticationProcessor.java`:** alleen de commentaar wijzigt, om het nieuwe gebruik van de vlag te beschrijven.
- **Test:** `resetPasswordTryAnotherWay` controleert dat de selector-flow niet meer een e-mailactie kan starten zonder geldige reset.

## 4. Antwoorden op de drie vragen

### Welke stap vertrouwt op iets wat de gebruiker kan aanpassen, en welke controle ontbreekt?

Twee stappen gaven te veel vertrouwen, en de diff laat dat zien.

De eerste is de `tryAnotherWay`-stap. Die is een formulierveld dat de client zelf meestuurt. De server zet daarop een auth-note op `"true"`. Die note zegt alleen dát de selector is getoond, niet bij welke stap. Bij een volgend verzoek stuurt `processFlow` de gebruiker naar de laatst uitgevoerde stap, zonder te controleren of de note daarbij hoort. Daar ontbreekt een koppeling tussen de vlag en de stap die hem heeft gezet.

De tweede is de actie van de e-mailstap. Die ging ervan uit dat de stap alleen wordt bereikt na een geklikte, geldige link. Er was geen controle of het aanwezige action-token bij deze gebruiker hoort. Met andere woorden: de stap die de e-mail verifieert, bewees niets.

### Wat voegt de fix toe, en waarom is dat genoeg?

De fix voegt twee controles toe, één per stap. De e-mailactie slaagt nu alleen als het token in de sessie bij dezelfde gebruiker hoort. De selector-vlag geldt alleen voor de stap die hem heeft gezet, en wordt anders weggehaald.

Op basis van de diff sluiten die twee controles de keten die de write-up beschrijft: de selector mag de flow niet meer naar de actie sturen zonder geldig token. De tests zijn niet uitgevoerd, en of er geen andere route is, is niet onderzocht. Het is dus een waarschijnlijk voldoende fix, niet een bewezen volledige fix.

### Waarom is "Forgot password uitschakelen" een tijdelijke workaround?

Red Hat noemt het zelf tijdelijk (bron A). De instelling staat in de beheerconsole bij Realm settings, Login, Forgot password, en moet op alle realms worden uitgezet.

Eigen afleiding, niet uit een bron: de instelling verbergt de ingang, maar verandert de kwetsbare code niet. De `tryAnotherWay`-logica en de actie in `ResetCredentialEmail` blijven ongewijzigd. Zolang de reset-endpoint of een andere route nog bereikbaar is, kan een aanvaller dezelfde stappen proberen. Bovendien breekt de workaround legitieme wachtwoordresets. Alleen upgraden naar 26.4.15, 26.6.6 of 26.7.2 (bron E) sluit de code zelf af.

## 5. Concrete actie

1. Controleer de versie. Getroffen zijn Keycloak (upstream) vóór 26.7.2 en RHBK vóór 26.4.15 en 26.6.6.
2. Upgrade naar een gepatchte versie. Dat is de echte fix.
3. Tot die tijd: schakel "Forgot password" uit op alle realms, en controleer logs op verzoeken naar `/login-actions/reset-credentials` en op reset-actiontokens.
