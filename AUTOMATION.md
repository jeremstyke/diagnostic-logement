# Publication automatique d'un guide (Diagnostic Logement)

Rythme : 1 guide par jour, du lundi au vendredi (règle de Jeremy, 5 déc 2026). Rien le samedi ni le dimanche.
Vouvoiement. Jamais de tiret long ni de demi-cadratin, nulle part.

1. Vérifier dans `git log` qu'aucun guide n'a déjà été publié aujourd'hui (une page par jour au maximum).
2. Prendre le premier « - [ ] » de `src/guides-sujets.md`, en alternant (depuis le 6 déc 2026) : si le dernier guide publié était pour les particuliers, prendre le premier sujet de la section « Pages pour les diagnostiqueurs » (et ajouter `"public": "pro"`), sinon le premier sujet pour les particuliers. Liste vide : ne rien publier et le dire.
3. Vérifier les règles du sujet LE JOUR MÊME sur des sources officielles (service-public.gouv.fr, legifrance.gouv.fr, economie.gouv.fr, ecologie.gouv.fr, ADEME, georisques.gouv.fr). Ne jamais inventer un chiffre, une date ou une règle. En cas de doute, ne pas l'écrire.
4. Ajouter un guide à la FIN de la liste `GUIDES` de `src/guides.py`, avec les mêmes champs que les autres : slug, date (AAAA-MM-JJ du jour), titre (balise title, 50 à 65 caractères), h1, desc (140 à 160 caractères), chapo, corps (HTML : h2, p, ul), faq (3 questions et réponses courtes), sources (textes, sans lien).
   - 800 à 1 200 mots, phrases simples, utiles et concrètes ; un plan propre au sujet (pas toujours le même).
   - Le chapo répond directement à la question principale en 2 ou 3 phrases (c'est ce que reprennent Google et les assistants IA). La FAQ reprend les questions notées entre crochets dans `guides-sujets.md`, et si possible une question de la section « Questions posées aux assistants IA ».
   - Liens internes avec `{BASE}` : outils (`{BASE}/`, `{BASE}/prix-dpe/`, `{BASE}/dpe-location/`, `{BASE}/validite-diagnostics/`), devis (`{BASE}/devis/`) et 1 ou 2 autres guides (`{BASE}/guides/<slug>/`).
   - Rappeler que les diagnostiqueurs du site sont certifiés et vérifiés quand c'est naturel, sans en faire trop.
5. Générer : `pip install --break-system-packages playwright && python3 -m playwright install chromium` si besoin (image de partage et bandeau illustré, dessin choisi automatiquement selon le slug dans `src/illus.py`), puis `python3 src/build.py`. Supprimer `src/og/_tmp.html` s'il existe. Si Playwright ne s'installe pas, publier quand même et le signaler.
6. Cocher le sujet (« - [x] AAAA-MM-JJ »), commit (avec les lignes d'attribution), push sur main.
7. Attendre environ 60 secondes, puis vérifier que `https://diagnostic-logement.fr/guides/<slug>/` répond 200 (le shell n'a pas accès au web : passer par Supabase, `select (extensions.http_get('<url>')).status`, projet txvrlvcxfnylnrpdrxtt).
8. Soumettre la nouvelle page à IndexNow (Bing, Yandex) : POST JSON sur https://api.indexnow.org/indexnow avec host diagnostic-logement.fr, key et keyLocation lues dans `docs/` (fichier `<clé>.txt`), urlList [l'URL du guide, https://diagnostic-logement.fr/guides/, https://diagnostic-logement.fr/sitemap.xml], via Supabase `extensions.http`.
