// Espace des diagnostiqueurs : connexion par code e-mail, profil et zone, demandes du secteur, déblocage d'un contact (1 unité du solde).
(function () {
  var API = 'https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/dl-pro';
  var box = document.getElementById('pro');
  if (!box) return;
  var S = ''; try { S = localStorage.getItem('dl_s') || ''; } catch (e) {}
  // Code partenaire passé dans le lien (?code=XXX), gardé jusqu'à l'enregistrement du profil.
  var CODE = ''; try { var mc = /[?&]code=([A-Za-z0-9_-]{2,30})/.exec(location.search); if (mc) localStorage.setItem('dl_code', mc[1].toUpperCase()); CODE = localStorage.getItem('dl_code') || ''; } catch (e) {}
  var email = '', charte = false;
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function call(d) { return fetch(API, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(d) }).then(function (r) { return r.json(); }).catch(function () { return { error: 'reseau' }; }); }
  function setS(v) { S = v; try { v ? localStorage.setItem('dl_s', v) : localStorage.removeItem('dl_s'); } catch (e) {} }
  var LIB = { vente: 'Vente', location: 'Location', autre: 'Autre', appartement: 'Appartement', maison: 'Maison', avant1949: 'avant 1949', '1949-1997': '1949 à 1997', apres1997: 'après 1997', nsp: 'année inconnue', urgent: 'le plus vite possible', '15j': 'sous 15 jours', '1mois': 'dans le mois', info: 'se renseigne', tous: 'tous les obligatoires', dpe: 'DPE', audit: 'audit énergétique', amiante: 'amiante', plomb: 'plomb', elec: 'électricité', gaz: 'gaz', termites: 'termites', carrez: 'Carrez ou Boutin' };
  function L(x) { return LIB[x] || x || ''; }

  function connexion(msg) {
    box.innerHTML = '<div class="panel"><h2>Connexion à l’espace diagnostiqueur</h2><p>Pas de mot de passe : entrez votre e-mail, vous recevez un code à 6 chiffres. Le compte est créé à la première connexion, avec <b>3 contacts clients offerts</b>.</p><p class="note">Votre numéro de certification sera vérifié dans l\u2019annuaire officiel des diagnostiqueurs avant l\u2019activation du compte.</p>' +
      '<form id="f1"><label class="f">Votre e-mail professionnel<input type="email" name="email" required autocomplete="email" value="' + esc(email) + '"></label><label class="consent"><input type="checkbox" name="charte" required> <span>J\u2019ai lu et j\u2019accepte la <a href="' + (window.DL_BASE || '') + '/charte-professionnels/" target="_blank">charte des diagnostiqueurs</a> : certification, réponse sous 48 h, devis clairs, et usage des données des clients limité à leur demande, sans revente ni prospection.</span></label><p class="note">En créant un compte, vous acceptez aussi les <a href="' + (window.DL_BASE || '') + '/conditions-professionnels/">conditions des professionnels</a> et la <a href="' + (window.DL_BASE || '') + '/confidentialite/">politique de confidentialité</a>.</p><button class="btn full">Recevoir mon code</button><p class="status">' + esc(msg || '') + '</p></form></div>';
    document.getElementById('f1').onsubmit = function (e) {
      e.preventDefault(); var st = this.querySelector('.status'); if (!this.charte.checked) { st.textContent = 'Acceptez la charte pour continuer.'; return; } charte = true; email = this.email.value.trim(); st.textContent = 'Envoi du code...';
      call({ a: 'code', email: email }).then(function (r) { if (r.ok) code(); else st.textContent = r.error === 'limite' ? 'Trop de codes demandés. Réessayez dans 15 minutes.' : r.error === 'email' ? 'Adresse e-mail invalide.' : 'Envoi impossible. Réessayez.'; });
    };
  }
  function code() {
    box.innerHTML = '<div class="panel"><h2>Entrez votre code</h2><p>Un code à 6 chiffres a été envoyé à <b>' + esc(email) + '</b>. Pensez à regarder dans les courriers indésirables.</p>' +
      '<form id="f2"><label class="f">Code<input name="code" inputmode="numeric" autocomplete="one-time-code" maxlength="6" required style="font-size:24px;letter-spacing:6px"></label><button class="btn full">Me connecter</button><p class="status"></p></form><p><button class="lien" id="autre">Changer d’e-mail</button></p></div>';
    document.getElementById('autre').onclick = function () { connexion(); };
    document.getElementById('f2').onsubmit = function (e) {
      e.preventDefault(); var st = this.querySelector('.status'); st.textContent = 'Vérification...';
      call({ a: 'connexion', email: email, code: this.code.value.trim(), charte: charte }).then(function (r) {
        if (r.ok) { setS(r.s); if (box.getAttribute('data-redirect')) location.href = box.getAttribute('data-redirect'); else charger(); }
        else st.textContent = r.error === 'code' ? 'Code incorrect.' : r.error === 'expire' ? 'Code expiré : demandez-en un nouveau.' : r.error === 'essais' ? 'Trop d’essais : demandez un nouveau code.' : r.error === 'charte' ? 'Acceptez la charte des diagnostiqueurs pour créer votre compte.' : 'Connexion impossible.';
      });
    };
  }
  var PIECES = [['certif', 'Attestation de certification', true], ['assurance', 'Attestation d\u2019assurance responsabilité civile professionnelle', true], ['kbis', 'Kbis ou avis de situation SIRET', false]];
  function piecesHtml(ps, p) {
    var faits = {}; ps.forEach(function (x) { if (!faits[x.type]) faits[x.type] = x; });
    var manque = PIECES.filter(function (x) { return x[2] && !faits[x[0]]; }).length;
    return '<h2 id="pieces">Mes justificatifs</h2><div class="panel pieces">' +
      '<p class="note">' + (manque && p.statut !== 'valide' ? 'Déposez vos justificatifs pour que nous puissions valider votre compte. ' : '') + 'PDF ou photo (JPG, PNG), 6 Mo au maximum.</p>' +
      PIECES.map(function (x) {
        var f = faits[x[0]];
        return '<div class="piece"><div><b>' + x[1] + '</b>' + (x[2] ? '' : ' <span class="note">(facultatif)</span>') + '<br><span class="note">' + (f ? '\u2713 Reçu le ' + new Date(f.recu).toLocaleDateString('fr-FR') + ' : ' + esc(f.nom || 'fichier') : 'Pas encore déposé') + '</span></div>' +
          '<label class="btn ' + (f ? 'sec' : '') + '">' + (f ? 'Remplacer' : 'Déposer') + '<input type="file" hidden data-type="' + x[0] + '" accept="application/pdf,image/jpeg,image/png,image/webp,image/*"></label></div>';
      }).join('') + '<p class="status"></p></div>';
  }
  function lierPieces() {
    var box = document.querySelector('.pieces'); if (!box) return;
    box.querySelectorAll('input[type=file]').forEach(function (inp) {
      inp.onchange = function () {
        var fi = inp.files && inp.files[0], st = box.querySelector('.status'); if (!fi) return;
        var types = { 'application/pdf': 1, 'image/jpeg': 1, 'image/png': 1, 'image/webp': 1 };
        if (!types[fi.type]) { st.textContent = 'Format non accepté : envoyez un PDF, un JPG ou un PNG.'; return; }
        if (fi.size > 6 * 1024 * 1024) { st.textContent = 'Fichier trop lourd (6 Mo au maximum).'; return; }
        st.textContent = 'Envoi en cours...';
        var rd = new FileReader();
        rd.onload = function () {
          call({ a: 'piece', s: S, type: inp.dataset.type, nom: fi.name, mime: fi.type, data: String(rd.result).split(',')[1] }).then(function (r) {
            if (r.ok) charger(); else st.textContent = r.error === 'taille' ? 'Fichier trop lourd (6 Mo au maximum).' : r.error === 'format' ? 'Format non accepté : envoyez un PDF, un JPG ou un PNG.' : 'Envoi impossible pour le moment, réessayez.';
          });
        };
        rd.readAsDataURL(fi);
      };
    });
  }
  function charger() {
    box.innerHTML = '<p class="note">Chargement...</p>';
    call({ a: 'moi', s: S }).then(function (r) { if (r.ok) espace(r); else { setS(''); connexion(r.error === 'session' ? '' : 'Erreur, reconnectez-vous.'); } });
  }
  function espace(r) {
    var p = r.pro;
    var titre = box.parentNode && box.parentNode.querySelector('h2'); if (titre && /Créer mon compte/.test(titre.textContent)) titre.textContent = 'Mon espace pro';
    var SUIVI = [['a_appeler', 'À appeler', '#5B6770'], ['appele', 'Appelé', '#245D8F'], ['attente', 'En attente de réponse', '#B4531B'], ['relance', 'Relancé par e-mail', '#3A45A8'], ['devis', 'Devis envoyé', '#7A4E9E'], ['gagne', 'Gagné', '#0B6B4F'], ['perdu', 'Perdu', '#8A1C14'], ['sans_reponse', 'Sans réponse', '#56686D'], ['non_valable', 'Contact non valable', '#8A1C14']];
    function libS(k) { for (var i = 0; i < SUIVI.length; i++) if (SUIVI[i][0] === k) return SUIVI[i]; return SUIVI[0]; }
    function tete(d) {
      var dt = new Date(d.cree).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short' });
      return '<b>' + esc(L(d.type)) + ' ' + esc(d.surface) + ' m² à ' + esc(d.ville) + ' (' + esc(d.cp) + ')</b>' + (d.dist != null ? ' <span class="dist">à ' + d.dist + ' km</span>' : '') + '<br><span class="note">' + dt + ' · ' + esc(L(d.op)) + ' · construit ' + esc(L(d.annee)) + ' · ' + esc(L(d.delai)) + '</span><br>Diagnostics : ' + esc((d.diags || []).map(L).join(', ') || 'non précisé');
    }
    var tous = r.demandes.filter(function (d) { return d.debloquee; });
    var mes = tous.filter(function (d) { return !d.archive; }), arch = tous.filter(function (d) { return d.archive; });
    var autres = r.demandes.filter(function (d) { return !d.debloquee; });
    var compte = {}; mes.forEach(function (d) { compte[d.suivi] = (compte[d.suivi] || 0) + 1; });
    var resume = SUIVI.filter(function (x) { return compte[x[0]]; }).map(function (x) { return '<span class="s-pas" style="--c:' + x[2] + '">' + compte[x[0]] + ' ' + esc(x[1].toLowerCase()) + '</span>'; }).join('');
    function fiche(d) {
      var st = libS(d.suivi);
      return '<div class="demande client" data-c="' + d.id + '"><div class="s-ligne">' + (d.annulee ? '<span class="s-pas" style="--c:#8A1C14">Annulée par le client</span>' : '') + '<span class="s-pas" style="--c:' + st[2] + '">' + esc(st[1]) + '</span>' + (d.suivi_le ? '<span class="note">mis à jour le ' + new Date(d.suivi_le).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short' }) + '</span>' : '') + '</div>' + tete(d) +
        '<div class="ok-box" style="margin-top:8px"><b>' + esc(d.nom) + '</b><br><a href="tel:' + esc(d.tel) + '">' + esc(d.tel) + '</a> · <a href="mailto:' + esc(d.email) + '">' + esc(d.email) + '</a>' + (d.message ? '<br>' + esc(d.message) : '') + '</div>' +
        '<div class="suivi"><span class="f-lab">Où en êtes-vous avec ce client ?</span><div class="s-choix">' + SUIVI.map(function (x) { return '<button type="button" class="s-b' + (x[0] === d.suivi ? ' on' : '') + '" data-s="' + x[0] + '" style="--c:' + x[2] + '">' + esc(x[1]) + '</button>'; }).join('') + '</div>' +
        '<label class="f">Note pour vous (privée)<textarea rows="2" maxlength="1000" placeholder="Exemple : rappeler mardi, devis 290 € envoyé">' + esc(d.note || '') + '</textarea></label><p class="status note"></p>' +
        '<button type="button" class="lien s-arch" data-a="' + (d.archive ? '0' : '1') + '">' + (d.archive ? 'Remettre dans mes clients' : 'Archiver ce client') + '</button></div></div>';
    }
    var clients = mes.map(fiche).join('');
    var archives = arch.length ? '<details class="s-archives"><summary>Clients archivés (' + arch.length + ')</summary>' + arch.map(fiche).join('') + '</details>' : '';
    var dem = autres.map(function (d) {
      var bas = d.complet ? '<p class="note">Déjà prise par 3 diagnostiqueurs.</p>'
        : '<button class="btn" data-id="' + d.id + '" style="margin-top:8px">Débloquer ce contact</button> <span class="note">' + d.pris + ' sur 3 déjà pris</span>';
      return '<div class="demande">' + tete(d) + bas + '</div>';
    }).join('') || '<p>' + (p.deps.length || p.insee ? (mes.length ? 'Aucune nouvelle demande dans votre zone pour l’instant.' : 'Aucune demande dans votre zone pour l’instant.') + ' Vous recevez un e-mail dès qu’une demande arrive.' : 'Indiquez votre ville et votre rayon ci-dessous pour voir les demandes de votre secteur.') + '</p>';
    window.DL_PACK = r.pack || ''; window.DL_UN = r.un || '';
    var merci = /achat=ok/.test(location.search) ? '<div class="ok-box" style="margin-bottom:14px"><b>Merci pour votre achat.</b> Vos contacts sont ajoutés à votre solde automatiquement en moins d\u2019une minute : rechargez la page s\u2019ils n\u2019apparaissent pas encore.</div>' : '';
    box.innerHTML = merci + '<div class="pro-tete"><p>Connecté : <b>' + esc(p.email) + '</b></p><p class="credits"><b>' + p.credits + '</b> contact' + (p.credits > 1 ? 's' : '') + ' disponible' + (p.credits > 1 ? 's' : '') + '</p></div>' +
      (p.statut === 'valide' ? '' : p.statut === 'attente' ? '<div class="panel" style="border-left:6px solid var(--E)"><b>Vérification en cours.</b> Nous vérifions votre numéro de certification dans l\u2019annuaire officiel des diagnostiqueurs, en général sous 24 heures. Votre compte reste en attente tant que nous ne l\u2019avons pas validé. Pour aller plus vite, déposez vos justificatifs plus bas (attestation de certification et attestation d\u2019assurance responsabilité civile professionnelle). Vous recevrez un e-mail dès que votre compte sera activé : vous pourrez alors voir les contacts et recevoir les alertes.</div>'
        : p.statut === 'refuse' ? '<div class="panel" style="border-left:6px solid var(--warn)"><b>Numéro de certification non vérifié.</b> Corrigez-le dans votre profil ci-dessous : une nouvelle vérification sera lancée.</div>'
        : '<div class="panel" style="border-left:6px solid var(--E)"><b>Dernière étape : complétez votre profil</b> (nom, numéro de certification, ville et rayon d\u2019intervention). Nous vérifions ensuite votre numéro dans l\u2019annuaire officiel des diagnostiqueurs avant d\u2019activer votre compte.</div>') +
      (tous.length ? '<h2>Mes clients</h2><div class="s-resume">' + resume + '</div>' + (clients || '<p class="note">Aucun client en cours : tous sont archivés.</p>') + archives : '') +
      '<h2>Demandes de votre secteur</h2><div id="dem">' + dem + '</div>' +
      (r.pack || r.un || r.dix ? '<div class="pack"><div><b>Acheter des contacts</b><span>1 contact = les coordonnées complètes d\u2019un client de votre secteur (nom, téléphone, e-mail, détails du bien). Sans abonnement, ajoutés tout de suite à votre solde, facture disponible.</span></div><div class="pack-btns">' + (r.un ? '<a class="btn btn-2" href="' + esc(r.un) + '" rel="noopener">1 contact : 12 € HT</a>' : '') + (r.pack ? '<a class="btn btn-2" href="' + esc(r.pack) + '" rel="noopener">5 contacts : 49 € HT <small>(9,80 € l\u2019unité)</small></a>' : '') + (r.dix ? '<a class="btn" href="' + esc(r.dix) + '" rel="noopener">10 contacts : 89 € HT <small>(8,90 € l\u2019unité)</small></a>' : '') + '</div></div>' : '<p class="note">Vos 3 premiers contacts sont offerts.</p>') +
      '<h2>Mon profil</h2><form class="panel" id="f3"><div class="grid2">' +
      '<label class="f">Nom et prénom<input name="nom" required value="' + esc(p.nom) + '"></label><label class="f">Entreprise<input name="entreprise" value="' + esc(p.entreprise) + '"></label>' +
      '<label class="f">Téléphone<input name="tel" type="tel" value="' + esc(p.tel) + '"></label><label class="f">Numéro de certification<input name="certif" required value="' + esc(p.certif) + '"><small class="note">Vérifié par nos soins dans l\u2019annuaire officiel.</small></label>' +
      (p.code_partenaire ? '' : '<label class="f">Code partenaire (facultatif)<input name="code" autocomplete="off" placeholder="Donné par votre centre de formation" value="' + esc(CODE) + '"><small class="note">Des contacts offerts en plus, une seule fois.</small></label>') +
      '<label class="f">Numéro SIRET<input name="siret" inputmode="numeric" placeholder="14 chiffres" value="' + esc(p.siret || '') + '"></label>' +
      '</div><div class="commune f"><span>Ville où vous êtes basé</span><div class="c-ligne"><input class="c-saisie" value="' + esc(p.ville ? p.ville : '') + '" placeholder="Code postal ou nom de la ville" autocomplete="off"><button type="button" class="c-loc">Me localiser</button></div><ul class="c-liste" hidden></ul><input type="hidden" name="insee" value="' + esc(p.insee) + '"><input type="hidden" name="cp"><input type="hidden" name="ville" value="' + esc(p.ville) + '"></div>' +
      '<div class="grid2"><label class="f">Rayon d\u2019intervention<select name="rayon">' + [10, 20, 30, 50, 80, 120].map(function (k) { return '<option value="' + k + '"' + (k === p.rayon ? ' selected' : '') + '>' + k + ' km</option>'; }).join('') + '</select></label>' +
      '<label class="f">Départements entiers en plus (facultatif)<input name="deps" placeholder="Exemple : 38, 69" value="' + esc(p.deps.join(', ')) + '"></label></div>' +
      '<label class="consent"><input type="checkbox" name="visible"' + (p.visible ? ' checked' : '') + '> <span>Apparaître sur la page de ma ville (nom de l\u2019entreprise, ville et diagnostics, jamais votre e-mail ni votre téléphone). Vous pouvez décocher à tout moment.</span></label>' +
      (p.charte ? '' : '<label class="consent"><input type="checkbox" name="charte"> <span>J\u2019accepte la <a href="' + (window.DL_BASE || '') + '/charte-professionnels/" target="_blank">charte des diagnostiqueurs</a>.</span></label>') + '<button class="btn full">Enregistrer</button><p class="status"></p></form>' +
      piecesHtml(r.pieces || [], p) +
      '<p class="note" style="margin-top:18px"><b>Vos données :</b> elles servent uniquement à vérifier votre certification, à gérer votre compte et à vous envoyer les demandes de votre secteur. Vos justificatifs sont stockés dans un espace privé, dans l\u2019Union européenne : seul l\u2019éditeur du site peut les consulter, ils ne sont jamais montrés aux clients ni revendus, et ils sont effacés avec votre compte. <a href="' + (window.DL_BASE || '') + '/confidentialite/#pros">En savoir plus</a></p>' +
      '<p style="margin-top:24px"><button class="lien" id="deco">Me déconnecter</button> · <button class="lien" id="sup" style="color:var(--warn)">Supprimer mon compte</button></p>';
    if (window.dlCommune) window.dlCommune(box.querySelector('#f3 .commune'));
    document.getElementById('f3').onsubmit = function (e) {
      e.preventDefault(); var f = this, st = f.querySelector('.status'); st.textContent = 'Enregistrement...';
      if (!f.insee.value) { st.textContent = 'Choisissez votre ville dans la liste.'; return; } if (f.charte && !f.charte.checked) { st.textContent = 'Acceptez la charte pour continuer.'; return; }
      call({ a: 'profil', s: S, nom: f.nom.value, entreprise: f.entreprise.value, tel: f.tel.value, certif: f.certif.value, insee: f.insee.value, rayon: f.rayon.value, deps: f.deps.value, siret: f.siret.value, code: f.code ? f.code.value : '', visible: !!f.visible.checked, diags: p.diags, charte: !!(f.charte ? f.charte.checked : p.charte) }).then(function (r) {
        if (r.ok && r.code === 'invalide') { st.textContent = 'Profil enregistré, mais ce code partenaire n\u2019existe pas. Vérifiez-le.'; return; }
        if (r.ok) { if (r.code === 'ok') { CODE = ''; try { localStorage.removeItem('dl_code'); } catch (e) {} } charger(); } else st.textContent = 'Enregistrement impossible.';
      });
    };
    Array.prototype.forEach.call(box.querySelectorAll('.client'), function (c) {
      var id = c.getAttribute('data-c'), ta = c.querySelector('textarea'), st = c.querySelector('.status'), tm;
      function save(statut) {
        var on = c.querySelector('.s-b.on'), cur = statut || (on ? on.getAttribute('data-s') : 'a_appeler');
        if (cur === 'non_valable' && statut && !confirm('Signaler ce contact comme non valable ? Nous vérifions, puis nous vous recréditons le contact si c\u2019est justifié (dans les 7 jours suivant le déblocage).')) return;
        st.textContent = 'Enregistrement...';
        call({ a: 'suivi', s: S, id: id, suivi: cur, note: ta.value }).then(function (r) {
          if (!r.ok) { st.textContent = 'Enregistrement impossible.'; return; }
          st.textContent = 'Enregistré.';
          if (statut) charger();
        });
      }
      Array.prototype.forEach.call(c.querySelectorAll('.s-b'), function (b) { b.onclick = function () { save(b.getAttribute('data-s')); }; });
      ta.oninput = function () { clearTimeout(tm); st.textContent = ''; tm = setTimeout(function () { save(); }, 900); };
      c.querySelector('.s-arch').onclick = function () {
        st.textContent = 'Enregistrement...';
        call({ a: 'archiver', s: S, id: id, archive: this.getAttribute('data-a') === '1' }).then(function (r) { if (r.ok) charger(); else st.textContent = 'Action impossible.'; });
      };
    });
    Array.prototype.forEach.call(box.querySelectorAll('button[data-id]'), function (b) {
      b.onclick = function () {
        b.disabled = true;
        call({ a: 'debloquer', s: S, id: b.getAttribute('data-id') }).then(function (r) {
          if (r.ok) charger();
          else { b.disabled = false; b.insertAdjacentHTML('afterend', '<p class="note" style="color:var(--warn)">' + (r.error === 'credits' ? (window.DL_PACK || window.DL_UN ? 'Vous n\u2019avez plus de contact disponible. ' + (window.DL_UN ? '<a href="' + esc(window.DL_UN) + '">Acheter ce contact (12 € HT)</a>' : '') + (window.DL_UN && window.DL_PACK ? ' ou ' : '') + (window.DL_PACK ? '<a href="' + esc(window.DL_PACK) + '">5 contacts (49 € HT)</a>' : '') : 'Vous n\u2019avez plus de contact disponible.') : r.error === 'attente' ? 'Votre compte est en cours de vérification.' : r.error === 'charte' ? 'Acceptez d\u2019abord la charte dans votre profil.' : r.error === 'profil' ? 'Complétez d’abord votre profil.' : r.error === 'complet' ? 'Déjà prise par 3 diagnostiqueurs.' : 'Impossible pour le moment.') + '</p>'); }
        });
      };
    });
    lierPieces();
    document.getElementById('deco').onclick = function () { call({ a: 'deconnexion', s: S }); setS(''); connexion(); };
    document.getElementById('sup').onclick = function () {
      var b = this; if (b.getAttribute('data-ok')) { call({ a: 'supprimer', s: S }).then(function () { setS(''); box.innerHTML = '<div class="ok-box">Votre compte et vos données ont été supprimés.</div>'; }); }
      else { b.setAttribute('data-ok', '1'); b.textContent = 'Confirmer la suppression définitive'; }
    };
  }
  if (S) charger(); else connexion();
})();
