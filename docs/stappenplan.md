# Stappenplan: tactiek voor de keten uit taak 2.2
 
## Tactiek
 
De keten valt onder Initial Access (TA0001), via **T1190 Exploit Public-Facing Application**. De Keycloak-login is van buitenaf bereikbaar, en het defect zit in de logica van die publieke applicatie. Initial Access beschrijft hoe de aanvaller binnenkomt. De keten eindigt bij het wachtwoordscherm, dus er wordt daarna niets op de host uitgevoerd.
 
Execution (TA0002) is daarom niet van toepassing. De reset-flow draait op de Keycloak-server, en de aanvaller voert daar geen eigen code of commando's uit. Hij stuurt gewone HTTP-formulieren naar de login-flow en misbruikt de toestand die de server daarbij bewaart. Een Execution-techniek zoals T1059 (Command and Scripting Interpreter) hoort dus niet bij deze keten.
 
## Vervolg in de keten
 
Zodra het wachtwoord is gewijzigd, gebruikt de aanvaller het account met de nieuwe inloggegevens. Dat valt onder **T1078 Valid Accounts**, documentatie apart van de initiële toegang.
 
## Aantonen in de lab
 
De tactiek wordt aangetoond met detectie, niet met een aanval op de VM:
 
- `--safe-check` op de geïsoleerde lab-realm. Dat meldt of de realm kwetsbaar is, zonder geldige gebruiker en zonder mail.
- De Keycloak-eventlog op de reset-aanvragen, als bewijs van het verzoekpatroon.
- Vergelijking met de gepatchte realm: daar hoort het loginscherm te verschijnen in plaats van het e-mailformulier.
